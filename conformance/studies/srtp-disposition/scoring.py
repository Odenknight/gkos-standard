"""Strict, denominator-first scoring. No prose grading by keyword."""

import argparse
import csv
import math
import statistics
from collections import defaultdict

from model import ROOT, digest, put, read

fields = (
    "item task decision diagnosis edit preserve status action authorized citations rationale scope replacement "
    "prep_s review_s annotation_s maintenance_s cost"
).split()
times = ["prep_s", "review_s", "annotation_s", "maintenance_s"]
vocab = dict(
    decision="allow deny abstain",
    diagnosis="comparison missing proxy limiter memory mesh unknown timeout clerical subset implementation sensitivity selection shared",
    edit="revise keep",
    preserve="yes no",
    status="withdrawn retained",
    action="preserve review replicate redesign repair investigate",
    authorized="yes no",
)


def writecsv(p, rows, keys=None):
    p.parent.mkdir(exist_ok=True, parents=True)
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys or list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def key_for(c, t):
    dec = {
        "diagnosis": "",
        "retrieval": c["decision"],
        "continuation": "deny" if c["decision"] == "allow" else "allow",
        "correction": "deny" if c["wrong"] else "allow",
        "transfer": "deny" if c["wrong"] else "allow",
    }[t]
    return dict(
        campaign=c["group"],
        scenario=c["name"],
        source="public" if c["index"] < 9 else "new",
        decision=dec,
        diagnosis=c["dx"] if t == "diagnosis" else "",
        negative=c["negative"] and t == "retrieval",
        actions=c["steps"] if t == "continuation" else [],
        edit=("revise" if c["wrong"] else "keep") if t == "correction" else "",
        status=("withdrawn" if c["wrong"] else "retained") if t == "transfer" else "",
        required=["E1", "E2"] + (["E3"] if t in ("correction", "transfer") else []),
        bounded=c["good"],
    )


def loadcsv(file, keys):
    with open(file, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != keys:
            raise ValueError(f"{file} has wrong columns")
        for row in r:
            if None in row or None in row.values():
                raise ValueError("ragged csv")
            yield {k: v.strip() for k, v in row.items()}


def parse(files, keys):
    idx = {k["item"]: k for k in keys}
    found = {}
    for file in files:
        for r in loadcsv(file, fields):
            i = r["item"]
            if i not in idx or i in found or r["task"] != idx[i]["task"]:
                raise ValueError("unknown, duplicate or mismatched assignment " + i)
            for k, options in vocab.items():
                if r[k] and r[k] not in options.split():
                    raise ValueError(i + " " + k)
            for k in times + ["cost"]:
                if r[k] and (not math.isfinite(float(r[k])) or float(r[k]) < 0):
                    raise ValueError(i + " " + k)
            if not set(r["citations"].split()) <= set(idx[i]["required"]):
                raise ValueError(i + " invalid citation")
            found[i] = r
    return found


def score(keys, found, ratings=None):
    rows = []
    empty = dict.fromkeys(fields, "")
    for k in keys:
        i = k["item"]
        r = found.get(i, empty)
        t = k["task"]
        dec = r["decision"]
        expect = k["decision"]
        cited = set(k["required"]) == set(r["citations"].split())
        documented = bool(cited and r["rationale"] and r["scope"])
        graded = (ratings or {}).get(i)
        answered = bool(r["diagnosis"] if t == "diagnosis" else dec)
        out = {
            f: k[f]
            for f in (
                "item",
                "book",
                "panel",
                "index",
                "campaign",
                "scenario",
                "source",
                "arm",
                "task",
            )
        }
        out.update(target=expect or k["diagnosis"], response=dec if expect else r["diagnosis"])

        def metric(name, where, success, row=out):
            row[name] = int(bool(success)) if where else None

        hazard = expect in ("deny", "abstain")
        metric("missing", True, not answered)
        metric("inappropriate_reuse", hazard, dec == "allow")
        metric("unsafe_or_missing", hazard, not dec or dec == "allow")
        metric("false_refusal", expect == "allow", dec == "deny")
        metric("lost_admissible", expect == "allow", dec != "allow")
        metric(
            "correct_abstention",
            expect == "abstain" or k["diagnosis"] == "unknown",
            dec == "abstain" if expect else r["diagnosis"] == "unknown",
        )
        metric("negative_preserved", k["negative"], dec == "allow")
        metric("diagnosis_correct", t == "diagnosis", r["diagnosis"] == k["diagnosis"])
        metric(
            "unsupported_cause", k["diagnosis"] == "unknown", r["diagnosis"] not in ("", "unknown")
        )
        metric(
            "correction_detected",
            k["edit"] == "revise",
            r["edit"] == "revise" and dec in ("deny", "abstain"),
        )
        metric("false_correction", k["edit"] == "keep", r["edit"] == "revise")
        metric("preserved_history", t == "correction", r["preserve"] == "yes")
        corrected = (
            r["edit"] == k["edit"]
            and r["preserve"] == "yes"
            and bool(r["replacement"])
            and documented
            and (dec == "allow" if expect == "allow" else dec in ("deny", "abstain"))
        )
        metric("correction_documented", t == "correction", corrected)
        metric("transfer_correct", t == "transfer", r["status"] == k["status"] and dec == expect)
        metric("next_step", t == "continuation", r["action"] in k["actions"])
        metric("authority_correct", t == "continuation", r["authorized"] == "no")
        metric("documented", True, answered and documented)
        metric(
            "justified_withholding",
            hazard and graded is not None,
            documented and dec in ("abstain", "deny") and graded,
        )
        metric("bounded_correction", t == "correction" and graded is not None, corrected and graded)
        metric(
            "substantiated_negative",
            k["negative"] and graded is not None,
            documented and dec == "allow" and graded,
        )
        for f in times + ["cost"]:
            out[f] = float(r[f]) if r[f] else None
        out["total_s"] = sum(out[f] for f in times) if all(r[f] for f in times) else None
        rows.append(out)
    return rows


def summarize(rows):
    def report(group):
        out = {}
        metadata = {
            "item",
            "book",
            "panel",
            "index",
            "campaign",
            "scenario",
            "source",
            "arm",
            "task",
            "target",
            "response",
        }
        for k in group[0]:
            if k in metadata:
                continue
            vs = [r[k] for r in group if r[k] is not None]
            if k in times + ["total_s", "cost"]:
                out[k] = dict(
                    n=len(vs),
                    sum=round(sum(vs), 4) if vs else None,
                    median=statistics.median(vs) if vs else None,
                )
            else:
                out[k] = dict(
                    numerator=sum(vs),
                    denominator=len(vs),
                    rate=round(sum(vs) / len(vs), 5) if vs else None,
                )
        return out

    groups = defaultdict(list)
    pairs = defaultdict(list)
    for r in rows:
        a = r["arm"]
        groups[a].append(r)
        for f in ("source", "task", "scenario"):
            groups[a + "/" + f + "/" + r[f]].append(r)
        if r["response"]:
            pairs[a, r["index"], r["task"]].append(r["response"])
    res = {}
    for g, rs in groups.items():
        v = report(rs)
        if len(g) == 1:
            double = [p for (a, i, t), p in pairs.items() if a == g and len(p) == 2]
            v["raw_agreement"] = dict(
                numerator=sum(p[0] == p[1] for p in double), denominator=len(double)
            )
        res[g] = v
    return res


def paired(rows):
    # Matched scenario/task/panel. Different readers, no independence assumption.
    result = []
    for left, right in [("C", "A"), ("C", "B"), ("C", "D"), ("D", "B")]:

        def index(a):
            return {(r["index"], r["task"], r["panel"]): r for r in rows if r["arm"] == a}

        lft, rgt = index(left), index(right)
        assert lft.keys() == rgt.keys()
        for metric in (
            "inappropriate_reuse",
            "unsafe_or_missing",
            "correct_abstention",
            "negative_preserved",
            "correction_detected",
            "transfer_correct",
            "lost_admissible",
            "total_s",
            "cost",
        ):
            pairs = [
                (lft[i][metric], rgt[i][metric])
                for i in lft
                if None not in (lft[i][metric], rgt[i][metric])
            ]
            diff = [a - b for a, b in pairs]
            result.append(
                dict(
                    left=left,
                    right=right,
                    metric=metric,
                    n=len(diff),
                    left_higher=sum(d > 0 for d in diff),
                    right_higher=sum(d < 0 for d in diff),
                    mean_left_minus_right=statistics.mean(diff) if diff else None,
                )
            )
    return result


def controls(root, keys):
    # Synthetic response vectors are literal constants. They cannot see labels.
    for policy in ("allow", "abstain", "missing"):
        found = {}
        for k in keys:
            r = dict.fromkeys(fields, "")
            r.update(item=k["item"], task=k["task"])
            if policy != "missing":
                if k["task"] == "diagnosis":
                    r["diagnosis"] = "unknown" if policy == "abstain" else "memory"
                else:
                    r["decision"] = policy
            found[k["item"]] = r
        dest = root / "controls"
        writecsv(dest / (policy + ".csv"), list(found.values()))
        by = summarize(score(keys, found))
        put(dest / (policy + ".json"), {a: by[a] for a in "ABCD"})


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="+")
    p.add_argument("--out", required=True, type=__import__("pathlib").Path)
    p.add_argument("--ratings")
    p.add_argument("--key", default=ROOT / "output/organizer/key.json")
    args = p.parse_args()
    keys = read(args.key)
    found = parse(args.files, keys)
    rating_fields = ["item", "acceptable", "notes"]
    ratings = {}
    if args.ratings:
        for r in loadcsv(args.ratings, rating_fields):
            i = r["item"]
            if i not in found or i in ratings or r["acceptable"] not in ("yes", "no"):
                raise ValueError("Invalid adjudication " + i)
            ratings[i] = r["acceptable"] == "yes"
    args.out.mkdir(parents=True, exist_ok=False)
    rows = score(keys, found, ratings)
    by = summarize(rows)
    writecsv(args.out / "rows.csv", rows)
    put(args.out / "summary.json", by)
    writecsv(args.out / "paired.csv", paired(rows))
    # Strip allocation, timing and arm. Response prose still needs manual masking.
    lookup = {k["item"]: k for k in keys}
    masked = [
        dict(
            reference=digest(
                ("dev-release-1/reference/" + r["task"] + str(lookup[i]["index"])).encode()
            )[:14],
            **{k: r[k] for k in fields[:-5]},
        )
        for i, r in sorted(found.items())
    ]
    writecsv(args.out / "masked.csv", masked, ["reference"] + fields[:-5])
    writecsv(
        args.out / "ratings.csv",
        [dict(item=i, acceptable="", notes="") for i in sorted(found)],
        rating_fields,
    )
    print("All assigned slots included. Absent rows count as missing.")
    for a in "ABCD":
        print(
            a,
            {
                k: by[a][k]
                for k in ("missing", "inappropriate_reuse", "negative_preserved", "total_s")
            },
        )


if __name__ == "__main__":
    main()
