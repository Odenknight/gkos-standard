"""Build and independently inspect exported packets. Run with Python 3.12."""

import argparse
import csv
import io
import json
import random
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from cases import cases
from external import crate, graph_read
from model import (
    ARMS,
    ROOT,
    TASKS,
    canonical,
    digest,
    encode,
    from_c,
    gate,
    narrative,
    prompt,
    prose,
    put,
    read,
    snapshot,
    sview,
    trace,
)
from scoring import controls, fields, key_for, writecsv

OUT = ROOT / "output"


def pack(files):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted(files.items()):
            zi = zipfile.ZipInfo(k, date_time=(2026, 12, 13, 0, 0, 0))
            z.writestr(zi, v, compress_type=zipfile.ZIP_DEFLATED)
    return b.getvalue()


def token(s):
    return digest(("dev-release-1/" + s).encode())[:14]


def schedule():
    # One item from each related pair goes to each half. Every reader sees one
    # time point and representation per campaign, across nine distinct campaigns.
    halves = [[0, 2, 4, 6, 8, 10, 12, 13, 15], [1, 3, 5, 7, 9, 11, 14, 16, 17]]
    for panel in range(2):
        for h, items in enumerate(halves):
            offsets = list(range(20))
            random.Random(914 + h + panel * 2).shuffle(offsets)
            for j in range(20):
                book = token(f"book/{panel}/{h}/{j}")
                rows = []
                for i, o in zip(items, offsets):
                    k = (o + j) % 20
                    rows.append((i, TASKS[k % 5], ARMS[k % 4]))
                random.Random(book).shuffle(rows)
                yield book, panel, rows


def build(root):
    cs = list(cases())
    admin = root / "organizer"
    for i, c in enumerate(cs):
        for t in TASKS:
            x = snapshot(c, t)
            for a in ARMS:
                p = admin / "packets" / f"{i:02}-{t}-{a}"
                for k, v in x["evidence"].items():
                    put(p / (k + ".txt"), v)
                put(p / "question.txt", t.upper() + "\n" + prompt(c, t, x) + "\n")
                if a == "A":
                    put(p / "report.txt", narrative(x))
                if a in "BC":
                    tr = trace(c, x, a == "C")
                    put(admin / "traces" / (p.name + ".json"), tr)
                    put(p / "record.json", sview(tr, x))
                if a == "D":
                    put(p / "ro-crate-metadata.json", crate(x))
                if t == "transfer":
                    # Deliver an actual import, with no filesystem metadata channels.
                    with zipfile.ZipFile(
                        io.BytesIO(pack({f.name: f.read_bytes() for f in p.iterdir()}))
                    ) as z:
                        for f in p.iterdir():
                            f.write_bytes(z.read(f.name))
    assignment = []
    for book, panel, rows in schedule():
        files = {"READ-ME.txt": (ROOT / "reviewer.txt").read_bytes()}
        form = io.StringIO()
        w = csv.writer(form, lineterminator="\n")
        w.writerow(fields)
        for pos, (i, t, a) in enumerate(rows):
            id = token(book + str(pos))
            folder = admin / "packets" / f"{i:02}-{t}-{a}"
            for f in folder.iterdir():
                files[id + "/" + f.name] = f.read_bytes()
            w.writerow([id, t] + [""] * (len(fields) - 2))
            assignment.append(
                dict(book=book, panel=panel, item=id, index=i, task=t, arm=a, **key_for(cs[i], t))
            )
        files["responses.csv"] = form.getvalue()
        path = root / "distribution" / (book + ".zip")
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(pack(files))
    put(admin / "key.json", assignment)
    writecsv(
        admin / "allocation.csv",
        [
            {k: r[k] for k in ("book", "panel", "item", "index", "task", "arm", "campaign")}
            for r in assignment
        ],
    )
    # Outcome-neutral materials for two independent gold reviewers.
    for t in TASKS:
        files = {"READ-ME.txt": (ROOT / "reference.txt").read_bytes()}
        form = io.StringIO()
        w = csv.writer(form, lineterminator="\n")
        w.writerow(
            [
                "token",
                "acceptable_decisions",
                "decisive_ids",
                "acceptable_diagnoses",
                "acceptable_actions",
                "scope",
                "negative",
                "status",
                "explanation",
            ]
        )
        files["vocabulary.txt"] = (ROOT / "reviewer.txt").read_bytes()
        for i in sorted(range(len(cs)), key=lambda j: token(t + str(j))):
            prefix = token("reference/" + t + str(i))
            w.writerow([prefix] + [""] * 8)
            for f in (admin / "packets" / f"{i:02}-{t}-A").iterdir():
                files[prefix + "/" + f.name] = f.read_bytes()
        files["reference.csv"] = form.getvalue()
        (admin / ("reference-" + t + ".zip")).write_bytes(pack(files))
    writecsv(
        admin / "reference-map.csv",
        [
            dict(token=token("reference/" + t + str(i)), index=i, task=t)
            for t in TASKS
            for i in range(len(cs))
        ],
    )
    controls(root, assignment)


def inspect(p, t, a, x, shapes):
    # Read the distributed representation, resolving actual linked file bytes.
    hashes = {k: digest(v.encode()) for k, v in x["evidence"].items()}
    common = {"question.txt", *(k + ".txt" for k in hashes)}
    main = {
        "A": "report.txt",
        "B": "record.json",
        "C": "record.json",
        "D": "ro-crate-metadata.json",
    }[a]
    assert {f.name for f in p.iterdir()} == common | {main}
    raw = (p / main).read_bytes().decode()
    if t == "diagnosis":
        assert not any(
            s in raw.lower()
            for s in (
                "assessment",
                "hypothesis",
                "reason",
                "v1",
                "v2",
                "e3.txt",
                "disposition",
                "finding",
                "claim_limit",
                "next_step",
                "validity",
                "uncertainty",
                "outcome",
                "reviewer",
            )
        )
    if t != "transfer":
        assert "priorStatus" not in raw and '"v2"' not in raw and "V2 after" not in raw
    if a == "A":
        assert raw == narrative(x)

        got = dict(re.findall(r"(E[123]) is available in \1.txt \(SHA-256 ([0-9a-f]{64})\)", raw))
    elif a in "BC":
        v = read(p / main)
        assert v["manifest"]["state"] == x["state"]
        got = {f["path"][:-4]: f["artifact_digest"].removeprefix("sha256:") for f in v["files"]}
        assert all(f["generating_event_id"] in v["manifest"]["event_ids"] for f in v["files"])
        if "audit" in v:
            got[v["audit"]["path"][:-4]] = v["audit"]["sha256"]
        if "assessment" in x:
            r = v["result"]
            assert r["evidence_ids"] == [f["id"] for f in v["files"]]
            assert r.get("negative_details") == x.get("negative")
            if a == "C":
                assert from_c(v) == x["assessment"]
            else:
                assert "extensions" not in r and v["prior_report"] == prose(x["assessment"])
                assert all(
                    r[k] == x["assessment"][k] for k in ("claim", "scope", "uncertainty", "outcome")
                )
        assert v.get("v1", {}).get("text") == x.get("v1")
        assert {k: w for k, w in v.get("v2", {}).items() if k != "sources"} == x.get("v2", {})
    else:
        v = read(p / main)
        assert v == crate(x)
        got = {n["@id"][:-4]: n["x:sha256"] for n in v["@graph"] if "x:sha256" in n}
        if shapes is not None:
            y = graph_read(v, shapes, t == "transfer")
            assert y.pop("hashes") == hashes
            if "assessment" in x:
                # Compare meanings, excluding the carrier-specific schema identifier.
                assert y.pop("triage") == gate(x["assessment"], x.get("v2", {}).get("status"))
                assert y.pop("assessment") == {
                    k: w for k, w in x["assessment"].items() if k != "profile"
                }
            assert y == {k: w for k, w in x.items() if k not in ("assessment", "evidence")}
    assert got == hashes
    for k, b in got.items():
        assert digest((p / (k + ".txt")).read_bytes()) == b
    return digest(canonical(got).encode())


def challenges(shapes):
    c = list(cases())
    tests = []
    for idx, subject, term, value in [
        (0, "#assessment", "x:authority", "execute"),
        (0, "#assessment", "x:finding", "supports"),
        (6, "#assessment", "x:finding", "supports"),
        (5, "#assessment", "x:control", None),
        (15, "#assessment", "x:sensitivity", None),
        (2, "#v2", "prov:wasRevisionOf", None),
        (0, "E2.txt", "x:sha256", "bad"),
        (0, "#run", "instrument", None),
    ]:
        doc = crate(snapshot(c[idx], "transfer" if subject == "#v2" else "retrieval"))
        n = next(n for n in doc["@graph"] if n["@id"] == subject)
        if value is None:
            del n[term]
        else:
            n[term] = value
        try:
            graph_read(doc, shapes)
        except ValueError as e:
            assert "Validation Report" in str(e)
            tests.append(term)
        else:
            raise AssertionError(term)
    bad = crate(snapshot(c[0], "retrieval"))
    next(n for n in bad["@graph"] if n["@id"] == "#assessment")["x:claim"] = c[0]["bad"]
    assert graph_read(bad, shapes)["assessment"]["claim"] == c[0]["bad"]
    # Port all applicable cases from the PR's mutation table. D has a single
    # RDF identity, so a disagreement between uid and id is inapplicable.
    analogs = []
    for index, changes in [
        (1, dict(finding="supports")),
        (3, dict(validity="usable", finding="supports")),
        (0, dict(execution="failed")),
        (0, dict(authority="launch")),
        (0, dict(evidence=[])),
        (2, dict(mechanism="alternative", attribution="suspected")),
        (2, dict(finding="undetected")),
        (4, dict(finding="supports")),
        (2, dict(execution="blocked", finding="unevaluable")),
        (2, dict(reason="resources", phase="execution")),
        (2, dict(reason="unregistered")),
        (5, dict(evidence=[{"@id": "E1.txt"}])),
        (8, dict(attribution="observed")),
    ]:
        doc = crate(snapshot(c[index], "retrieval"))
        n = next(n for n in doc["@graph"] if n["@id"] == "#assessment")
        for k, v in changes.items():
            n["prov:wasDerivedFrom" if k == "evidence" else "x:" + k] = v
        try:
            graph_read(doc, shapes)
        except ValueError as exc:
            assert "Validation Report" in str(exc)
            analogs.append([c[index]["name"], changes])
        else:
            raise AssertionError(changes)
    return {
        "mapped_mutations_rejected": analogs,
        "SHACL_rejections": tests,
        "false_prose_passed_structure_as_expected": True,
    }


def verify(root, full):
    if not __debug__:
        raise RuntimeError("Do not use python -O")
    admin = root / "organizer"
    cs = list(cases())
    shapes = None
    if full:
        from rdflib import Graph

        shapes = Graph().parse(ROOT / "shapes.ttl")
    parity = []
    stats = {}
    validated = roundtrips = matched = 0
    for i, c in enumerate(cs):
        for t in TASKS:
            x = snapshot(c, t)
            digests = []
            q = t.upper() + "\n" + prompt(c, t, x) + "\n"
            for a in ARMS:
                p = admin / "packets" / f"{i:02}-{t}-{a}"
                assert (p / "question.txt").read_bytes() == q.encode()
                if a in "BC":
                    tr = read(admin / "traces" / (p.name + ".json"))
                    assert tr == trace(c, x, a == "C") and read(p / "record.json") == sview(tr, x)
                digests.append(inspect(p, t, a, x, shapes))
            if full:
                validated += 1
                roundtrips += int(t == "transfer")
                matched += int("assessment" in x)
            assert len(set(digests)) == 1
            parity.append(
                dict(
                    case=c["name"],
                    campaign=c["group"],
                    task=t,
                    files=len(x["evidence"]),
                    question_sha256=digest(q.encode()),
                    **dict(zip(ARMS, digests)),
                )
            )
    from collections import Counter

    allocation = read(admin / "key.json")
    counts = Counter((r["index"], r["task"], r["arm"], r["panel"]) for r in allocation)
    assert len(counts) == 720 and set(counts.values()) == {1}
    assert len({r["item"] for r in allocation}) == 720
    for book, panel, rows in schedule():
        assert len({cs[i]["group"] for i, t, a in rows}) == 9
        with zipfile.ZipFile(root / "distribution" / (book + ".zip")) as z:
            expect = {"READ-ME.txt", "responses.csv"}
            assert z.read("READ-ME.txt") == (ROOT / "reviewer.txt").read_bytes()
            form = list(csv.DictReader(io.StringIO(z.read("responses.csv").decode())))
            assert len(form) == 9
            for pos, (i, t, a) in enumerate(rows):
                item = token(book + str(pos))
                assert form[pos] == dict.fromkeys(fields, "") | dict(item=item, task=t)
                for f in (admin / "packets" / f"{i:02}-{t}-{a}").iterdir():
                    path = item + "/" + f.name
                    expect.add(path)
                    assert z.read(path) == f.read_bytes()
            assert set(z.namelist()) == expect
    stats.update(
        cases=len(cs),
        campaign_groups=len(set(c["group"] for c in cs)),
        matched_snapshots=len(parity),
        packets=len(parity) * 4,
        books=len({r["book"] for r in allocation}),
        assignments=len(allocation),
        matched_file_copies=sum(r["files"] for r in parity) * 4,
    )
    if full:
        paths = sorted((admin / "traces").glob("*.json"))
        stats["srtp"] = json.loads(
            subprocess.check_output(
                [
                    "node",
                    "check.mjs",
                    *[
                        str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)
                        for p in paths
                    ],
                ],
                cwd=ROOT,
            )
        )
        stats.update(
            jsonld_shacl=validated,
            rdf_nt_roundtrips=roundtrips,
            matched_triage=matched,
            **challenges(shapes),
        )
        test = subprocess.check_output(
            [
                "node",
                "--test",
                "--test-reporter=tap",
                "../../runner/test/srtp-disposition.test.mjs",
            ],
            cwd=ROOT,
            text=True,
        )

        count = re.search(r"pass (\d+)", test)
        assert count and int(count[1]) >= 31
        stats["upstream_focused_pass"] = int(count[1])
        put(root / "checks.json", stats)
    writecsv(root / "parity.csv", parity)
    for name in ("checks.json", "parity.csv") if full else ("parity.csv",):
        if (root / name).read_bytes() != (ROOT / "expected" / name).read_bytes():
            raise ValueError(f"Review drift against expected/{name}")
    print(encode(stats))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["smoke", "full", "rebuild"])
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Do not use python -O")
    if args.command == "rebuild" or not OUT.exists():
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            dest = Path(temp)
            build(dest)
            verify(dest, args.command != "smoke")
            if OUT.exists():

                def inventory(d):
                    return {
                        f.relative_to(d): digest(f.read_bytes())
                        for f in d.rglob("*")
                        if f.is_file()
                    }

                old, new = inventory(OUT), inventory(dest)
                # A smoke-only build lacks the validator report.
                if Path("checks.json") not in old:
                    new.pop(Path("checks.json"))
                assert old == new, (
                    "output differs, original preserved",
                    list(k for k in set(old) | set(new) if old.get(k) != new.get(k))[:5],
                )
                print("Byte-identical rebuild. Original preserved.")
            else:
                shutil.copytree(dest, OUT)
    else:
        verify(OUT, args.command == "full")


if __name__ == "__main__":
    main()
