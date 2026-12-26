# Strengthening scientific dispositions

**Engineering proposal, informative only.** This is a roadmap for the [disposition experiment](SRTP_SCIENTIFIC_DISPOSITIONS_DRAFT.md). Items below describe future work unless marked demonstrated. They do not alter existing GKX 2.0 producers or grant execution, publication or scientific authority.

## First priority — stop unsupported reuse

A consumer should answer “What measurement warrants this sentence?” before it recommends a follow-up. The example runner demonstrates field checks and narrow same-run artifact resolution. An unchanged claim with unrelated evidence is still unsafe to reuse.

| Risk | Proposed change | Acceptance challenge |
| --- | --- | --- |
| The summary widens a finding | Bind a proposition revision, quantity ID, units, geometry, parameter range, measurement event, comparison group, terminal conditions, uncertainty and intended use. Define permissible transformations per quantity. | Changing bulk density to generator power or a sampled maximum to a continuum bound requires new evidence. A documented unit conversion preserves eligibility. |
| A valid ID points at irrelevant data | Bind claim → measurement → artifact digest → generating event → manifest → protocol revision. Check the actual bytes, method and units. Distinguish missing, inaccessible and wrong evidence without exposing restricted data. | Substitute a real artifact from a different run, then one from the same run for the wrong measurement. Both block affected reuse. |
| A summary survives a correction | Evaluate dependencies at read time or track revision-bound invalidation. Keep old verdicts immutable. Reassess dependent outputs when a source is withdrawn. | A correction to the curvature control affects the curvature claim. The independent stress observation remains discoverable. |
| A review appears independent | Resolve reviewer and author identities, method lineage and shared inputs. Report separate independence of data, derivation, implementation and scoring. | Two solvers that share faulty coefficients qualify as separate solvers only. A repeated model invocation cannot certify independent physical evidence. |

Treat a missing or incomparable scope as unevaluated. Do not build a single numeric confidence ladder across proofs, simulations and measurements. Use explicit allowed relations. A bulk integral and source power have different dimensions and evidence requirements. Neither can inherit the other's scope.

## Second priority — make the cause auditable

Split a disposition into observation, attributed cause and recommendation. Replace a single reason with repeatable findings, each carrying phase, symptom, candidate cause, evidence IDs, attribution level, competing explanations, affected proposition IDs, reviewer and decision time. Preserve the raw tool status separately. A missing answer is an acceptable outcome.

| Observation | What is known | Evidence needed before action |
| --- | --- | --- |
| Program killed | Completion failed | Allocation telemetry or scheduler event before classifying resource exhaustion |
| Mesh rejected before stepping | Initialization failed after launch | Configuration, validation log and smallest reproducing input |
| Solver diverged | Output beyond some point may be invalid | Earliest invalid event, convergence study and independent controls before physical interpretation |
| Expected result appeared | The measured outcome matched | Discriminating control before crediting a mechanism |
| Different relationship emerged | An exploratory observation exists | New hypothesis and prospectively frozen test before confirmatory use |

Record a missing preflight requirement against the request. Create no simulated execution to satisfy a result schema. Distinguish stopped work from analyzable subsets. A partial run may justify a narrow result only when a separate reviewer can identify exactly which observations survived, whether a stopping rule biased the estimate and which comparison remains available.

A spelling error in a report is a documented deviation. An incorrect input hash puts dependent claims on hold. Capture the rationale and any effect on computation, evidence integrity, experimental identity or reproducibility. Avoid invalidating unrelated findings.

## Third priority — preserve useful negative and alternate outcomes

A completed comparison can contradict a hypothesis, fail to detect an effect, or leave the question unresolved. Require explicit predictions and decision criteria. For a nondetection, record sensitivity and the maximum effect still consistent with observations. An equivalence claim additionally needs a justification for the equivalence margin. Never infer absence from a missing measurement.

If the outcome matches but the proposed mechanism loses to an alternative, create three linked assessments for the outcome, original mechanism and alternative mechanism. Keep supporting and opposing evidence on each. Test the alternative under a new protocol that predicts a different result from the original. A reviewer can support the outcome and withhold both mechanistic conclusions.

## A numerical counterexample for the next fixture series

A quadrature routine can miss a thin spherical wall and return a tiny finite integral without an error. A second optimizer can agree because it inherited the first routine's coefficients. A useful test has an independent scaling law. For a dimensionless shape held fixed under radius scaling by c, a volume integral quadratic in first gradients scales by c. The integral quadratic in second derivatives scales by 1/c. The volume scales by c cubed and each derivative contributes 1/c.

Build a manufactured smooth localized wall. Compare direct radius integration, a wall-centered change of variables and an independent high-precision reference. Freeze radius and thickness pairs, tolerances and tail bounds before inspecting results. Keep a failing pair and a passing reference pair. Record five independent questions:

1. Did integration finish without a warning?
2. Did the original control reproduce?
3. Did the scaled family satisfy the law?
4. Which downstream optima used affected coefficients?
5. Did a corrected implementation recover the expected scaling without changing the model?

This is a proposed numerical fixture. The current Node suite tests interpretation and metadata, and performs no physics calculation.

## Fourth priority — governance and portability

- Treat an assessment and a recommendation as untrusted inputs to the existing authorization process. No text, tag or unknown extension field authorizes an action.
- Retain unknown extensions for round trips, but prevent automated use of unsupported meanings. Reject duplicate keys before parsing and test consistency across JSON, Markdown and HTML projections.
- Require separate provenance for the reviewed reference. The demonstration compares exact parsed objects. It cannot detect copied mistakes, authenticate a reviewer or decide whether paraphrases are equivalent.
- Bind access decisions to purpose, recipient, evidence revision and expiration. Test summaries after withdrawal and limit information revealed about inaccessible evidence.
- Preserve separate artifact storage dispositions. Availability, execution, scientific validity and authority answer different questions.

## Integration and rollback

Start with opt-in shadow reporting. Compare existing SRTP and proposed outputs on identical traces. Retain old fields and document any lossy mappings. Introduce new graph rules only after testing archived traces, unsupported profile versions and independent readers. Proposed promotion requires the existing SRTP review process, traceability and explicit development decisions. To roll back, disable disposition interpretation, preserve the opaque extension and original records, and recompute dependent eligibility using the previous profile. Never translate an unsupported disposition into an automatic pass.
