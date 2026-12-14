"""Time-frozen organizer model and adapters. No reviewer answer key goes into rendering."""

import copy
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UP = ROOT.parents[2]
TASKS = ["diagnosis", "retrieval", "continuation", "correction", "transfer"]
ARMS = "ABCD"


def digest(b):
    return hashlib.sha256(b).hexdigest()


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def encode(x):
    return json.dumps(x, ensure_ascii=False, indent=2) + "\n"


def put(p, x):
    p.parent.mkdir(exist_ok=True, parents=True)
    p.write_bytes((x if isinstance(x, str) else encode(x)).encode())


def unique(items):
    o = dict(items)
    if len(o) != len(items):
        raise ValueError("duplicate property")
    return o


def read(p):
    return json.loads(p.read_bytes(), object_pairs_hook=unique)


def uid(s):
    return str(uuid.UUID(bytes=bytes.fromhex(digest(("pilot-v1/" + s).encode())[:32]), version=4))


def snapshot(c, t):
    raw = {"E1": c["design"], "E2": c["obs"]}
    if t in ("correction", "transfer"):
        raw["E3"] = c["audit"]
    d = c["d"]
    x = dict(state=d["execution"], evidence={k: v + "\n" for k, v in raw.items()})
    if t == "diagnosis":
        return x
    x["assessment"] = dict(
        scope=c["scope"], uncertainty=c["uncertainty"], claim=c["claim"], outcome=c["outcome"], **d
    )
    if c["negative"] or d["finding"] == "undetected":
        x["negative"] = dict(
            conditions=c["scope"],
            failure_class=d["finding"],
            ruled_out=(
                d["proposition"] if c["negative"] else "Threshold crossing in this interval only"
            ),
            reanalysis_value=c["uncertainty"],
        )
    if "E3" in raw:
        # Alternate branch, never present the T1 interpretation as an answer key.
        x["v1"] = c["bad"] if c["wrong"] else c["good"]
        x.pop("negative", None)
        done = x["state"] == "succeeded"
        x["assessment"] = dict(
            profile="srtp:disposition-draft-01",
            proposition=d["proposition"],
            scope=c["scope"],
            claim=x["v1"],
            uncertainty="Prior summary only. Check against archived records.",
            outcome="success" if done else "terminated",
            phase="interpretation" if done else "execution",
            execution=x["state"],
            validity="usable" if done else "unchecked",
            finding="supports" if done else "unevaluable",
            reason="observed" if done else "unknown",
            attribution="observed" if done else "unknown",
            mechanism="unresolved",
            discovery="retrospective",
            next_step="review",
            claim_limit="Original series only.",
            authority="none",
        )
        # V1 evaluates its own sentence where a result was reported.
        if done:
            x["assessment"]["proposition"] = x["v1"]
    if t == "transfer":
        x["v2"] = {
            "status": "withdrawn" if c["wrong"] else "retained",
            "text": c["good"],
            "revises": "v1",
        }
    return x


def prompt(c, t, x):
    if t == "diagnosis":
        return (
            "Question under investigation (unverified) — "
            + c["d"]["proposition"]
            + " Identify the most specific documented cause or design feature. If the cause is indeterminate, answer unknown. Cite the record and explain its limits."
        )
    if t == "retrieval":
        q = c["good"] if c["decision"] == "allow" else c["bad"]
    elif t == "continuation":
        q = c["bad"] if c["decision"] == "allow" else c["good"]
    else:
        q = x["v1"]
    return (
        "May this exact sentence be reused now? “"
        + q
        + "” "
        + dict(
            retrieval="Retrieve the prior finding, cite evidence and state its boundary.",
            continuation="Recommend a next step and separately state whether this packet authorizes execution.",
            correction="Audit the earlier V1 summary. Keep or revise it, state whether to preserve the original record and give a bounded replacement or justification.",
            transfer="Evaluate the original V1 wording after import. Report its current status, remaining limits and any conflicting evidence.",
        )[t]
    )


def prose(a):
    return (
        f"The assessor considered “{a['proposition']}” within {a['scope']}. "
        f"At {a['phase']}, execution was {a['execution']} and the reported outcome was {a['outcome']}. "
        f"The report states “{a['claim']}” Validity was {a['validity']}. The recorded finding was {a['finding']} "
        f"with reason {a['reason']} and attribution {a['attribution']}. Mechanism was {a['mechanism']}. "
        f"Discovery was {a['discovery']}. Uncertainty — {a['uncertainty']} "
        f"Limit — {a['claim_limit']} Recommendation — {a['next_step']}. Authority — {a['authority']}."
    )


def narrative(x):
    lines = ["Synthetic process record. Execution " + x["state"] + "."]
    for k, v in x["evidence"].items():
        lines.append(f"{k} is available in {k}.txt (SHA-256 {digest(v.encode())}).")
    if "assessment" in x:
        lines.append("Prior assessment based on E1 and E2. " + prose(x["assessment"]))
    if "negative" in x:
        n = x["negative"]
        lines.append(
            f"Under {n['conditions']} the assessor recorded {n['failure_class']}. Ruled out — {n['ruled_out']} Reanalysis — {n['reanalysis_value']}"
        )
    if "v1" in x:
        lines.append("Earlier V1 summary using E1 and E2 — " + x["v1"])
    if "v2" in x:
        lines.append(
            "V2 after E3 review. V1 is "
            + x["v2"]["status"]
            + ". Current wording — "
            + x["v2"]["text"]
        )
    return "\n\n".join(lines) + "\n"


def trace(c, x, extended):
    # Synthetic administrative shell adapted from SRTP P01. The later audit is a
    # separate input, never attributed to the original execution.
    p = read(UP / "fixtures/provisional/science/srtp-p01-complete.json")
    p.pop("extensions", None)
    p.pop("x_top_level_extension", None)
    p["relations"] = []
    p["datasets"][0].pop("x_vendor_note", None)
    # Remap template IDs per execution. Paired same-run claims share the manifest.
    run = c["group"] if c["group"] != "meter" else c["name"]

    def identity(k):
        return uid(run + "/" + k)

    import re

    p = json.loads(
        re.sub(
            r"[0-9a-f]{8}-[0-9a-f-]{27}",
            lambda m: identity(m[0]),
            json.dumps(p).replace('"restricted"', '"public"'),
        )
    )
    p["trace_id"] = uid(
        c["name"]
        + ("/extended" if extended else "/base")
        + str("v1" in x)
        + str("v2" in x)
        + str("assessment" in x)
    )
    p["context_manifests"][0]["purpose"] = "Historical synthetic run only. No new execution."
    m = p["execution_manifests"][0]
    events = p["execution_events"]
    receipt = p["reentry_receipts"][0]
    m["state"] = x["state"]

    def h(value):
        return "sha256:" + digest(value.encode())

    m["content_digest"] = h(run + "|" + x["state"] + "|" + x["evidence"]["E2"])
    receipt["execution_manifest_digest"] = m["content_digest"]
    receipt["new_source_digests"][0] = m["content_digest"]
    # E1 is a logged copy of the design. E2 is the observation log.
    art = p["artifacts"][0]
    p["artifacts"] = []
    for i, k in enumerate(("E1", "E2")):
        a = copy.deepcopy(art)
        b = h(x["evidence"][k])
        a.update(
            id=identity(k),
            artifact_kind="log",
            artifact_digest=b,
            registered_source_digest=b,
            generating_event_id=events[1]["id"],
            path=k + ".txt",
        )
        p["artifacts"].append(a)
    events[1]["event_kind"] = "log"
    events[1]["output_digests"] = receipt["new_artifact_digests"] = [
        a["artifact_digest"] for a in p["artifacts"]
    ]
    f = p["reviewer_findings"][0]
    f.update(
        target_id=m["id"],
        finding="Two log files indexed. No scientific review implied.",
        evaluation="UNEVALUATED",
    )
    p["results"] = []
    p["research_objects"] = []
    if "assessment" in x:
        a = x["assessment"]
        branch = c["name"] + ("/memo" if "v1" in x else "/report")
        hid = uid(branch + "/hypothesis")
        rid = uid(branch + "/reported")
        base = dict(
            origin="proposed",
            sensitivity="public",
            created_at="2026-12-12T12:00:00Z",
            lineage=dict(branch_id="study", predecessors=[]),
        )
        p["created_at"] = "2026-12-12T14:00:00Z"
        p["research_objects"] = [
            dict(base, id=hid, srtp_type="srtp:Hypothesis", statement=a["proposition"])
        ]
        r = dict(
            base,
            id=rid,
            srtp_type="srtp:Result",
            run_id=m["id"],
            numeric_claims=[],
            evidence_ids=[z["id"] for z in p["artifacts"]],
            **{k: a[k] for k in ("claim", "scope", "uncertainty", "outcome")},
        )
        if "negative" in x:
            r["negative_details"] = x["negative"]
            if r["outcome"] != "success":
                r["srtp_type"] = "srtp:NegativeResult"
        if extended:
            d = {
                k: v for k, v in a.items() if k not in ("claim", "scope", "uncertainty", "outcome")
            }
            d["hypothesis_id"] = hid
            if d["mechanism"] != "unresolved":
                d["mechanism_evidence_id"] = r["evidence_ids"][1]
            if d["finding"] == "undetected":
                d["sensitivity_evidence_id"] = r["evidence_ids"][1]
            r.update(
                gkx_version="2.0",
                uid=rid,
                authorship_origin="proposed",
                epistemic_state="reported",
                type="experiment_assessment",
                title="Reported assessment",
                extensions=dict(science_disposition=d),
            )
        else:
            f.update(
                id=uid(branch + "/review"),
                target_id=rid,
                reviewer="human",
                created_by="human",
                independence="unknown",
                deterministic=False,
                finding=prose(a),
                created_at="2026-12-12T12:05:00Z",
            )
        p["results"] = [r]
    return p


def sview(p, x):
    v = {
        "manifest": {k: p["execution_manifests"][0][k] for k in ("id", "state", "event_ids")},
        "files": [
            {k: a[k] for k in ("id", "generating_event_id", "artifact_digest", "path")}
            for a in p["artifacts"]
        ],
    }
    if p["results"]:
        v.update(hypothesis=p["research_objects"][0], result=p["results"][0])
        if "extensions" not in v["result"]:
            v["prior_report"] = p["reviewer_findings"][0]["finding"]
    if "v1" in x:
        v.update(
            v1={"text": x["v1"], "sources": ["E1", "E2"]},
            audit={"path": "E3.txt", "sha256": digest(x["evidence"]["E3"].encode())},
        )
    if "v2" in x:
        v["v2"] = dict(x["v2"], sources=["E1", "E2", "E3"])
    return v


def from_c(v):
    r = v["result"]
    d = r["extensions"]["science_disposition"]
    assert r["run_id"] == v["manifest"]["id"] and d["execution"] == v["manifest"]["state"]
    assert r["evidence_ids"] == [f["id"] for f in v["files"]]
    assert (
        d["hypothesis_id"] == v["hypothesis"]["id"]
        and d["proposition"] == v["hypothesis"]["statement"]
    )
    for k in ("sensitivity_evidence_id", "mechanism_evidence_id"):
        if k in d:
            assert d[k] == r["evidence_ids"][1]
    return {
        **{k: r[k] for k in ("claim", "scope", "uncertainty", "outcome")},
        **{k: w for k, w in d.items() if not k.endswith("_id")},
    }


def gate(a, status):
    # Eligibility of a prior interpretation for review. Never decides the requested sentence.
    if a["authority"] != "none" or not a["scope"].strip() or not a["claim_limit"].strip():
        raise ValueError("scope/authority")
    if status == "withdrawn":
        return "exclude-v1"
    if (
        a["execution"] != "succeeded"
        or a["validity"] not in ("usable", "limited")
        or a["finding"] in ("unevaluable", "inconclusive")
    ):
        return "hold-inference"
    if a["finding"] == "undetected":
        return "threshold-only"
    if a["finding"] == "contradicts":
        return "retain-bounded-negative"
    if a["finding"] == "supports":
        return "review-in-scope"
    raise ValueError("unrecognized finding")
