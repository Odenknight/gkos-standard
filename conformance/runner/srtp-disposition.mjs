// Informative prototype. No permission or scientific verdict is issued here.
import { isDeepStrictEqual } from "node:util";

const schemaId = "https://github.com/Odenknight/gkos-standard/schemas/provisional/science/disposition.draft.schema.json";

export function localDiagnostics(record, ajv) {
  if (!ajv.getSchema(schemaId)(record)) return ["shape"];
  const d = record.extensions.science_disposition;
  const issues = [];
  const evaluated = d.finding !== "unevaluable";
  if (record.id !== record.uid) issues.push("identity");
  if (d.phase === "preflight" || d.execution === "blocked") issues.push("request-only");
  if (d.execution !== "succeeded" && evaluated) issues.push("incomplete-run");
  if (["invalid", "unchecked"].includes(d.validity) && evaluated) issues.push("validity");
  if (["invalid_control", "missing_protocol", "missing_premise", "observable_mismatch"].includes(d.reason)
      && evaluated) issues.push("premise");
  if (d.reason === "counterevidence" && d.finding !== "contradicts") issues.push("direction");
  if (d.finding === "undetected" && !record.evidence_ids.includes(d.sensitivity_evidence_id))
    issues.push("detection-limit");
  if (d.mechanism !== "unresolved" && (d.attribution !== "independently_reviewed"
      || d.validity !== "usable" || !["supports", "contradicts"].includes(d.finding)
      || !record.evidence_ids.includes(d.mechanism_evidence_id))) issues.push("cause");
  if (d.execution === "succeeded" && ["initialization", "resources"].includes(d.reason)
      && ["initialization", "execution"].includes(d.phase)) issues.push("incompatible-stop");
  if (d.reason === "unknown" && d.attribution !== "unknown") issues.push("unsupported-cause");
  return issues;
}

// Additional checks after a complete SRTP trace passes its own graph checks.
// The caller supplies a separately trusted comparison copy, never a field on the candidate.
// Restrict this demonstration to direct artifact evidence from the same execution.
export function bindingDiagnostics(record, trace, reference) {
  const issues = [];
  const d = record.extensions.science_disposition;
  const manifest = trace.execution_manifests.find(m => m.id === record.run_id);
  if (!manifest || manifest.state !== d.execution) issues.push("manifest");
  if (!trace.research_objects?.some(h => h.id === d.hypothesis_id && h.srtp_type === "srtp:Hypothesis"))
    issues.push("hypothesis");
  for (const id of record.evidence_ids) {
    const artifact = trace.artifacts.find(a => a.id === id);
    const event = artifact && trace.execution_events.find(e => e.id === artifact.generating_event_id);
    if (!event || !manifest || event.manifest_id !== manifest.id || !manifest.event_ids.includes(event.id))
      issues.push("evidence");
  }
  if (!reference || !isDeepStrictEqual(record, reference)) issues.push("review-required");
  return issues;
}
