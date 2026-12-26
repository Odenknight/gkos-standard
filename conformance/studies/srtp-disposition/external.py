"""Process Run Crate-inspired JSON-LD. Inline terms keep RDF processing offline."""

from model import digest, encode

P = "http://www.w3.org/ns/prov#"
S = "http://schema.org/"
X = "https://example.org/pilot/"
CTX = {"@vocab": S, "prov": P, "x": X, "File": S + "MediaObject"}


def ref(i):
    return {"@id": i}


def refs(*ids):
    return [ref(i) for i in ids]


def node(i, typ, **data):
    return {"@id": i, "@type": typ, **data}


def crate(x):
    files = [k + ".txt" for k in x["evidence"]]
    done = x["state"] == "succeeded"
    g = [
        node("ro-crate-metadata.json", "CreativeWork", about=ref("./")),
        node(
            "./",
            "Dataset",
            name="Synthetic process snapshot",
            description="Development example. No execution permission.",
            hasPart=refs(*files),
            mentions=ref("#run"),
        ),
        node("#tool", "SoftwareApplication", name="Synthetic processor", softwareVersion="1"),
        node("#operator", ["Organization", "prov:Agent"], name="Synthetic operator"),
        node(
            "#plan",
            ["CreativeWork", "prov:Entity"],
            name="Synthetic protocol",
            text=x["evidence"]["E1"].strip(),
        ),
        node(
            "#run",
            ["CreateAction", "prov:Activity"],
            instrument=ref("#tool"),
            agent=ref("#operator"),
            object=ref("#plan"),
            result=refs(*files[:2]),
            actionStatus=ref(S + ("Completed" if done else "Failed") + "ActionStatus"),
            **{
                "prov:used": ref("#plan"),
                "prov:wasAssociatedWith": ref("#operator"),
                "x:execution": x["state"],
            },
        ),
    ]
    if not done:
        g[-1]["error"] = "Process did not complete. See E2."
    for k, v in x["evidence"].items():
        g.append(
            node(
                k + ".txt",
                ["File", "prov:Entity"],
                name=k,
                encodingFormat="text/plain",
                **{
                    "x:sha256": digest(v.encode()),
                    "prov:wasGeneratedBy": ref("#audit" if k == "E3" else "#run"),
                },
            )
        )
    if "assessment" in x:
        a = x["assessment"]
        g.extend(
            [
                node("#reader", ["Person", "prov:Agent"], name="Synthetic assessor"),
                node("#question", ["prov:Entity", "x:Proposition"], text=a["proposition"]),
                node(
                    "#assessment",
                    ["prov:Entity", "x:Assessment"],
                    **{
                        "x:about": ref("#question"),
                        "prov:wasAttributedTo": ref("#reader"),
                        "prov:wasDerivedFrom": refs(*files[:2]),
                        "x:run": ref("#run"),
                        **{
                            "x:" + k: v for k, v in a.items() if k not in ("proposition", "profile")
                        },
                    },
                ),
            ]
        )
        if a["mechanism"] != "unresolved":
            g[-1]["x:control"] = ref("E2.txt")
        if a["finding"] == "undetected":
            g[-1]["x:sensitivity"] = ref("E2.txt")
        if "negative" in x:
            g[-1]["x:negative"] = ref("#details")
            g.append(
                node(
                    "#details",
                    "x:NegativeDetails",
                    **{"x:" + k: v for k, v in x["negative"].items()},
                )
            )
    if "v1" in x:
        g.extend(
            [
                node(
                    "#v1",
                    ["prov:Entity", "x:Summary"],
                    text=x["v1"],
                    **{"prov:wasDerivedFrom": refs(*files[:2])},
                ),
                node("#audit", "prov:Activity", **{"prov:used": refs(*files[:2])}),
            ]
        )
    if "v2" in x:
        g.append(
            node(
                "#v2",
                ["prov:Entity", "x:Revision"],
                text=x["v2"]["text"],
                **{
                    "prov:wasRevisionOf": ref("#v1"),
                    "prov:wasDerivedFrom": refs(*files),
                    "x:priorStatus": x["v2"]["status"],
                },
            )
        )
    return {"@context": CTX, "@graph": g}


def graph_read(doc, shapes, roundtrip=False):
    from pyshacl import validate
    from rdflib import RDF, Graph, Namespace, URIRef

    assert doc["@context"] == CTX
    base = "https://example.org/snapshot/"
    g = Graph().parse(data=encode(doc), format="json-ld", publicID=base)
    if roundtrip:
        imported = Graph().parse(data=g.serialize(format="nt"), format="nt")
        assert set(imported) == set(g)
        g = imported
    ok, _, msg = validate(g, shacl_graph=shapes, inference="none", advanced=False)
    if not ok:
        raise ValueError(msg[:750])
    p, s, z = map(Namespace, (P, S, X))

    def u(k):
        return URIRef(base + k)

    def one(n, key):
        values = list(g.objects(n, key))
        assert len(values) == 1, (n, key, values)
        return values[0]

    run = u("#run")
    a = u("#assessment")
    status = one(run, s.actionStatus)
    state = str(one(run, z.execution))
    assert status == s[("Completed" if state == "succeeded" else "Failed") + "ActionStatus"]
    pair = {u("E1.txt"), u("E2.txt")}
    assert set(g.objects(run, s.result)) == pair
    files = set(g.objects(u(""), s.hasPart))
    assert files in (pair, pair | {u("E3.txt")})
    x = {"state": state, "hashes": {}}
    for f in files:
        assert one(f, p.wasGeneratedBy) == (run if f in pair else u("#audit"))
        x["hashes"][str(f).split("/")[-1][:2]] = str(one(f, z.sha256))

    def props(n):
        return {
            str(k)[len(X) :]: str(one(n, k))
            for k in set(g.predicates(n))
            if str(k).startswith(X) and not isinstance(one(n, k), URIRef)
        }

    if (a, RDF.type, z.Assessment) in g:
        assert one(a, z.run) == run and set(g.objects(a, p.wasDerivedFrom)) == pair
        r = props(a)
        r["proposition"] = str(one(one(a, z.about), s.text))
        assert r["execution"] == state
        x["assessment"] = r
        if r["finding"] == "undetected":
            assert one(a, z.sensitivity) == u("E2.txt")
        if r["mechanism"] != "unresolved":
            assert (
                one(a, z.control) == u("E2.txt")
                and r["attribution"] == "independently_reviewed"
                and r["validity"] == "usable"
            )
        if (a, z.negative, None) in g:
            x["negative"] = props(one(a, z.negative))
        # Separate graph-side implementation of the C/D triage rules.
        if (u("#v2"), z.priorStatus, None) in g and str(
            one(u("#v2"), z.priorStatus)
        ) == "withdrawn":
            q = "exclude-v1"
        elif status != s.CompletedActionStatus or r["validity"] in ("invalid", "unchecked"):
            q = "hold-inference"
        else:
            q = {
                "contradicts": "retain-bounded-negative",
                "undetected": "threshold-only",
                "supports": "review-in-scope",
                "unevaluable": "hold-inference",
                "inconclusive": "hold-inference",
            }[r["finding"]]
        x["triage"] = q
    if (u("#v1"), RDF.type, z.Summary) in g:
        assert set(g.objects(u("#v1"), p.wasDerivedFrom)) == pair
        x["v1"] = str(one(u("#v1"), s.text))
    if (u("#v2"), RDF.type, z.Revision) in g:
        v = u("#v2")
        assert one(v, p.wasRevisionOf) == u("#v1") and set(g.objects(v, p.wasDerivedFrom)) == files
        x["v2"] = dict(text=str(one(v, s.text)), status=str(one(v, z.priorStatus)), revises="v1")
    return x
