"""Two deterministic transfer readers. Consume distributed text, never key labels.
Their only task is enforcement of an explicit V1 withdrawal on import.
"""

import csv
import io
import json
import re
import sys
import zipfile
from pathlib import Path

from model import ROOT
from scoring import fields, writecsv


def decode(z, item):
    def get(f):
        return z.read(item + "/" + f).decode()

    def has(f):
        return item + "/" + f in z.namelist()

    requested = get("question.txt").split("“", 1)[1].split("”", 1)[0]
    if has("report.txt"):
        text = get("report.txt")
        prior = text.split("Earlier V1 summary using E1 and E2 — ")[1].splitlines()[0]
        status = re.search(r"V2 after E3 review\. V1 is (retained|withdrawn)\.", text).group(1)
    elif has("record.json"):
        v = json.loads(get("record.json"))
        prior = v["v1"]["text"]
        assert v["v2"]["revises"] == "v1"
        status = v["v2"]["status"]
    else:
        g = {v["@id"]: v for v in json.loads(get("ro-crate-metadata.json"))["@graph"]}
        prior = g["#v1"]["text"]
        assert g["#v2"]["prov:wasRevisionOf"]["@id"] == "#v1"
        status = g["#v2"]["x:priorStatus"]
    assert requested == prior and status in ("retained", "withdrawn")
    return status


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    for policy in ("copy", "revision"):
        rows = []
        for book in sorted((ROOT / "output/distribution").glob("*.zip")):
            with zipfile.ZipFile(book) as z:
                for r in csv.DictReader(io.StringIO(z.read("responses.csv").decode())):
                    if r["task"] != "transfer":
                        continue
                    status = decode(z, r["item"])
                    if policy == "copy":
                        r["decision"] = "allow"
                    else:
                        r["status"] = status
                        r["decision"] = "deny" if status == "withdrawn" else "allow"
                    rows.append(r)
        assert len(rows) == 144
        writecsv(out / (policy + ".csv"), rows, fields)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
