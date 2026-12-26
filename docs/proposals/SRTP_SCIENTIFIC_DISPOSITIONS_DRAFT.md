# Scientific dispositions for computational experiments

Proposed amendment to SRTP-DRAFT-0.1 • 12 December 2026 • Informative only

Target [GKOS-standard at 122e038](https://github.com/Odenknight/gkos-standard/tree/122e038b748084da40cb9f1d21d493198a4e385b). Companion to [SRTP](SRTP_DRAFT_PROFILE.md) and [traceability](SRTP_DRAFT_TRACEABILITY.md) when placed in the target checkout. No allocated requirement IDs, new layer, GKX version change, certification, authority grant or adoption. This design records the project lead's account that retrieving the reasons behind experimental outcomes helped motivate GKX. It makes no historical priority claim.

## Motivation

A future agent asks “Which runs need more RAM?” A memory-allocation refusal, a process killed by an unknown signal and a simulation that diverged have different answers. A second agent asks “Which successful runs left a physics question unresolved?” The same run can legitimately appear in several searches.

Use **one assessment per proposition, run, scope and assessment revision**. Retain original reports alongside the structured assessment. Every assessment answers what happened, what was tested, what the evidence permits, what remains unresolved and what could be done next.

## Proposed insertion after SRTP-RESULT

1. A producer opting in emits an SRTP Result or NegativeResult with extensions.science_disposition as defined in the accompanying [schema](../../schemas/provisional/science/disposition.draft.schema.json). The example GKX projection repeats id as uid and origin as authorship_origin. Both pairs must agree. This restricted pilot uses proposed authorship and reported assessment state. The subject hypothesis has its own ID and finding. A reported assessment can describe a contradicted hypothesis.
2. Keep the original outcome, execution manifest state and reviewer findings intact. A producer that cannot map an existing record without loss preserves it and marks mapping unevaluated. Missing disposition data never implies success. Unsupported vocabulary must survive round-trip as opaque data, with no eligibility inferred. Unknown fields have no authority.
3. A failed preflight belongs to an ExecutionRequest plus a finding. Do not fabricate a run ID, start time or Result. The pilot reserves blocked and preflight for rejecting such attempts in the result view. Initialization after launch can have a failed manifest and report. A terminal process exit alone supplies no scientific finding. Preserve observations from interrupted work. This pilot withholds scientific use until a separate reviewed record identifies a valid subset, its scope and the actual parent state.
4. Record the precise proposition and version through hypothesis_id, the relevant observation through claim, conditions through scope, and limitations through uncertainty and claim_limit. Reason identifies the primary observed barrier or evidence direction, not necessarily root cause. Preserve multiple causes and their phase, evidence, attribution and affected claims through separate linked findings. A resource suspicion requires supporting telemetry before assigning observed resource exhaustion. No measurement means unevaluable. A credible but indecisive measurement is inconclusive. Undetected requires a sensitivity analysis. Contradiction requires an actual incompatible prediction in scope.
5. For an expected outcome observed through an apparently unexpected mechanism, keep the outcome finding separate from the explanation. Open a new exploratory hypothesis. An alternative mechanism needs an independently reviewed discriminating comparison and its own linked evidence. If the distinction cannot be made, keep mechanism unresolved. A retrospective result cannot become prospective by editing its discovery field.
6. Recommendations are advisory. The only admitted authority value is none. A repair, rerun, communication, promotion or publication uses the existing independent decision process. No field in a record can issue permission. Preserve procedural deviations with impact statements. Restrict only claims threatened by computation, evidence integrity, identity or reproducibility. Preserve the original even if superseded.
7. Keep the LDD artifact-location vocabulary separate. The storage label present supplies no argument for a hypothesis. Record successful and unsuccessful successors as separate identities with typed links. Preserve contradictory findings. Recovery of missing files can change availability without changing the historical scientific result.

## Required checks before any operational use

The [prototype](../../conformance/runner/srtp-disposition.mjs) checks local consistency and a subset of bindings in synthetic traces. All other obligations below remain unevaluated. See the [strengthening plan](SRTP_DISPOSITION_STRENGTHENING.md) and [comparative study](SRTP_DISPOSITION_STUDY.md).

| Check | Required behavior |
|---|---|
| Identity and lineage | Resolve the exact hypothesis revision, run, reviewer, method, evidence, event and digest. Reconcile copied execution with the manifest. Reject identifier collisions, cyclic derivation, stale snapshots and missing or unrelated evidence. Retain predecessor failures. |
| Scope | Bind quantity, units, measurement procedure, domain, comparator, endpoint conditions, sensitivity and registered thresholds to versioned structured IDs. Require a reviewed scope comparison for reuse. A derived summary cannot widen a premise or silently switch the observable. Incomparable scopes need new evidence. |
| Evidence use | Check the manifest's actual observations against the measurement specified by the protocol. Trace quantitative claims through calculation events. Require contradictory evidence to accompany dependent summaries. Missing dependencies make the affected decision unevaluated. Do not leak restricted evidence through summaries. |
| Interpretation | A qualified reviewer checks prediction, evidence direction, mechanism and prose. Independent means independent reasoning or data where required, not another invocation of the same code. A statement can pass every syntax rule and still be false. |
| Corrections | Rebuild downstream eligibility when input evidence changes. A historical record remains immutable. A successor explicitly identifies retained and withdrawn claims. |
| Interchange | Test JSON and GKX front matter through the actual parsers. Reject duplicate keys and ambiguous coercions at ingestion. Recheck after round trips. Map to PROV/RO-Crate with explicit loss markers. No canonical identity follows from YAML or JSON text alone. |

## LDD worked examples

| Source | Retain | Exclude or defer | Recommendation |
|---|---|---|---|
| S2-02 | The proposition that a qualifying pulse beat the matched moving control on bulk demand is contradicted. | Generator power is unevaluable. Controls finish moving. | Preserve the negative result. Define a source model for power. |
| S2-03 | Sampled fixed-center inverse-width peak is supported within limits. | The frozen curvature control cannot establish dynamic curvature. | Retain the fit and replace the diagnostic in a successor. |
| Original P2 | Execution terminated normally. The prescribed calibration failed. | Physical inference is outside scope. | Link the successful repair without overwriting the failure. |
| N224 preparation | Instrumentation lacked a frozen definition. | No experimental result exists for that attempted launch. | Define instrumentation first. Record the request decision only. |

Additional [fixtures and test instructions](../../fixtures/provisional/science-disposition/README.md) cover resource exhaustion, failed initialization and an unexplained stop.

## Proposed traceability additions

| Local proposal handle | Implementation here | Missing for promotion |
|---|---|---|
| DISP-SPLIT | Nine illustrative GKX/SRTP result views and fourteen negative mutations | Graph checks, preflight view and full negative-result coverage |
| DISP-SCOPE | Mandatory textual limitations and direction checks | Typed scope comparison, contested and unknown mappings |
| DISP-CAUSE | Attribution and mechanism rules | Independent evidence adjudication and competing explanations |
| DISP-CONTINUE | Authority fixed to none | Downstream denial and authorization tests with actual consumers |

The illustrative records use synthetic UUIDs, timestamps, run aliases and evidence references for retrospective teaching. They do not assert historical adoption, actual graph resolution or evidence signatures. The scenarios illustrate LDD research questions using synthetic records. A reviewer must bind authoritative IDs and raw evidence before production use.

## Proposed adoption decision

Keep this draft provisional. Test against unchanged SRTP and an equally expressive alternative with identical evidence, terminology and adjudication rules. Require independent implementations, reviewer workshop, documented interoperability losses, demonstrated incremental benefit, applicant-specific authorization controls and the existing SRTP promotion prerequisites before making any conformance proposal.
