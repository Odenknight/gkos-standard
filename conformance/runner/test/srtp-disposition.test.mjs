import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { evaluateGraph, materialize, schemaProgram } from "../srtp-graph.mjs";
import { bindingDiagnostics, localDiagnostics } from "../srtp-disposition.mjs";

const read = path => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const load = name => read("../../../fixtures/provisional/science-disposition/" + name + ".json");
const compatibility = read("../../provisional-requirements/version-compatibility.matrix.json");
const ajv = schemaProgram();
const schema = file => ajv.getSchema("https://github.com/Odenknight/gkos-standard/schemas/" + file);
const gkx = schema("gkx-frontmatter-2.0.schema.json");
const result = schema("provisional/science/result.draft.schema.json");
const traceSchema = schema("provisional/science/scientific-trace-manifest.draft.schema.json");
const disposition = r => r.extensions.science_disposition;

for (const name of ["bulk", "power", "peak", "curvature", "calibration", "alternative", "memory", "initialization", "unknown"]) {
  test("draft disposition accepts " + name, () => {
    assert.deepEqual(localDiagnostics(load(name), ajv), []);
  });
}

for (const [name, fields, annotations, expected] of [
  ["power", {}, { finding: "supports" }, "validity"],
  ["curvature", {}, { validity: "usable", finding: "supports" }, "premise"],
  ["bulk", {}, { execution: "failed" }, "incomplete-run"],
  ["bulk", {}, { authority: "launch" }, "shape"],
  ["bulk", { evidence_ids: [] }, {}, "shape"],
  ["bulk", { uid: load("power").id }, {}, "identity"],
  ["peak", {}, { mechanism: "alternative", attribution: "suspected" }, "cause"],
  ["peak", {}, { finding: "undetected" }, "detection-limit"],
  ["calibration", {}, { finding: "supports" }, "direction"],
  ["peak", {}, { execution: "blocked", finding: "unevaluable" }, "request-only"],
  ["peak", {}, { reason: "resources", phase: "execution" }, "incompatible-stop"],
  ["peak", {}, { reason: "unregistered" }, "shape"],
  ["alternative", { evidence_ids: ["demo:plateau/output"] }, {}, "cause"],
  ["unknown", {}, { attribution: "observed" }, "unsupported-cause"]
]) {
  test("draft disposition rejects " + name + " / " + expected, () => {
    const r = Object.assign(load(name), fields);
    Object.assign(disposition(r), annotations);
    assert.ok(gkx(r) && result(r)); // extension semantics go beyond base shapes
    assert.ok(localDiagnostics(r, ajv).includes(expected));
  });
}

// Bind the example to synthetic graph identities without borrowing real lab evidence.
function example() {
  const t = materialize("srtp-p01-complete.json");
  const original = t.results[0];
  const r = load("bulk");
  Object.assign(r, { id: original.id, uid: original.id, run_id: original.run_id,
    sensitivity: original.sensitivity, evidence_ids: original.evidence_ids });
  const hypothesis = { id: load("power").id, srtp_type: "srtp:Hypothesis",
    created_at: original.created_at, sensitivity: original.sensitivity, origin: "proposed",
    lineage: original.lineage, proposition: disposition(r).proposition };
  disposition(r).hypothesis_id = hypothesis.id;
  t.research_objects.push(hypothesis);
  t.results[0] = r;
  return { t, r, reference: structuredClone(r) };
}

test("draft disposition binds a synthetic result to its manifest, artifact and reference", () => {
  const { t, r, reference } = example();
  assert.ok(traceSchema(t), JSON.stringify(traceSchema.errors));
  assert.deepEqual(evaluateGraph(t, compatibility), []);
  assert.deepEqual(localDiagnostics(r, ajv), []);
  assert.deepEqual(bindingDiagnostics(r, t, reference), []);
  assert.deepEqual(bindingDiagnostics(r, t, undefined), ["review-required"]);
});

for (const [name, edit, expected] of [
  ["overclaim", r => { r.claim = "This proves every possible engine consumes more fuel."; }, "review-required"],
  ["missing report", r => { r.evidence_ids = ["ldd:missing/report"]; }, "evidence"],
  ["wrong run", r => { r.run_id = "ldd:other"; }, "manifest"],
  ["unresolved hypothesis", r => { disposition(r).hypothesis_id = "ldd:unknown"; }, "hypothesis"]
]) {
  test("shape alone misses " + name + ", separate binding flags it", () => {
    const { t, r, reference } = example();
    edit(r);
    assert.deepEqual(localDiagnostics(r, ajv), []);
    assert.ok(bindingDiagnostics(r, t, reference).includes(expected));
  });
}

test("same experiment can answer a bulk question while leaving power unevaluable", () => {
  const bulk = load("bulk"), power = load("power");
  assert.equal(bulk.run_id, power.run_id);
  assert.notEqual(disposition(bulk).hypothesis_id, disposition(power).hypothesis_id);
  assert.equal(disposition(bulk).finding, "contradicts");
  assert.equal(disposition(power).finding, "unevaluable");
});

test("an unrelated generating event cannot support the result even with an unchanged reference", () => {
  const { t, r, reference } = example();
  t.execution_events.find(e => e.id === t.artifacts[0].generating_event_id).manifest_id = "ldd:other";
  assert.ok(bindingDiagnostics(r, t, reference).includes("evidence"));
});

test("a matching but erroneous reference cannot establish scientific truth", () => {
  const { t, r } = example();
  r.claim = "This proves every possible engine consumes more fuel.";
  // Deliberately simulate a bad upstream review. A match only establishes sameness.
  assert.deepEqual(bindingDiagnostics(r, t, structuredClone(r)), []);
});
