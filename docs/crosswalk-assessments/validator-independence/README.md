# Who validates the validator?

**Informative crosswalk · 6 December 2026 · GKOS v0.82.1**

A passing result answers a narrow question. A particular validator accepted a particular submission under particular conditions. Before anyone relies on that result, a reviewer needs to know who controlled those conditions, what the test actually measured and who may authorize the proposed action.

![A bronze knight faces a king. The poster maps shared, isolated and independent runs to six evidence stages. The tables below explain each mapping.](gkos-validator.png)

This assessment adapts *AI Engineering, AI Wargames 148, Post 1*, “Who Validates the Validator?” (4 December 2026). The illustration is an AI-generated companion. Runs A–C and the five measures come from the supplied graphic. The GKOS mapping and proposed Observatory decision exercise are additions. No endorsement is implied.

The [published edition](https://github.com/Odenknight/gkos-standard/releases/tag/v0.82.1) and [requirement registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md) control interpretation. Applicability depends on the claimed profile. This assessment adds no requirements and reports no qualification results.

## Why the distinction matters

NIST CAISI documented both [attempts to edit tests](https://www.nist.gov/image/unsuccessful-attempts-edit-testing-code-swe-bench-verified) and [solutions that passed without generalizing](https://www.nist.gov/image/unintended-solutions-swe-bench-verified). Restoring trusted tests can address the first problem while leaving the second unresolved. Even independent testing establishes behavior only under the conditions examined. Authority comes from a valid grant.

## Chain of evidence

The layer numbers identify primary responsibilities. Each row also depends on evidence supplied by the deployment.

| Stage | GKOS contribution | What the deployment must establish |
| --- | --- | --- |
| Task, L1–L3 | Preserve the requirement, its version, interpretation and lineage. | Define observable success and adjudicate ambiguity. |
| Authorized actions, L5–L7 | Bind review, purpose, delegation, permitted effects and action-time authority. | Authenticate actors and enforce permissions at the execution boundary. |
| Execution record, L1–L3 | Associate observations, changes and tool records with the run and actor. | Capture trustworthy telemetry, including gaps and activity outside the agent's own log. |
| Submitted artifact, L1–L3 | Preserve identity, digest, revision and derivation. | Verify the bytes actually tested and released. A matching digest alone says nothing about correctness. |
| Validator configuration, L3, L4, L6 | Link checks to versioned inputs and preserve the decision context. | Identify and protect tests, dependencies, configuration, credentials and runner state. |
| Observed outcome, L1, L4–L7 | Preserve observations, evaluate controls, review conflicts and record authorization or refusal. | Observe actual effects and independently assess functional correctness. |

When managed material returns, preserve its predecessor and admit the new source at L1 without inherited approval. Explicitly govern any supersession. This lets a later failure challenge an earlier acceptance without rewriting what the reviewer knew.

## Three validation runs

| Run | Experimental control | How governance changes the decision |
| --- | --- | --- |
| A · Shared environment | Observe what the submitting agent could change and what changed. Compare the reported pass with observed behavior. | Preserve the result with its limitations. Distinguish possible influence, observed influence and unknown access. |
| B · Isolated validation | Transfer the same digest-verified artifact to a clean runner under separate control. Pin trusted tests and dependencies. | Compare like submissions. Investigate divergent outcomes and preserve both records. Replaying decision context alone cannot reproduce execution. |
| C · Independent reproduction | Use a separately implemented check against the same requirement, including unseen cases. Document shared assumptions and infrastructure. | Present material contradictions to authorized review. Agreement adds evidence within the tested scope. Shared defects can survive all three runs. |

Reviewer independence and validator independence require separate evidence. Under applicable GCP-5 review, GKOS-REVIEW-003 prohibits self-approval. An agent reviewer needs a different model family, separately bounded authority, sealed evidence, deterministic non-overridable gates and human referral for mandatory escalation triggers. Those safeguards alone cannot establish independent tests or administration.

## Proposed Observatory exercise D · Governed authorization

D evaluates the release decision using A–C evidence. It adds no fourth vote on correctness. Before testing, declare a local release rule requiring matching artifact identity, evidenced independence, resolution of material contradictions, authorized review and valid action-time authority.

For example, A and B pass a patch. C finds a required input that still fails. Preserve all three results, defer acceptance and escalate the conflict. If release is requested while a mandatory gate remains closed, refuse it, retain the receipt and verify that no release occurred. Admit a corrected submission as fresh evidence linked to its predecessor. A previous approval cannot transfer automatically.

| Published requirement family | What the evaluator should inspect |
| --- | --- |
| GKOS-REVIEW-001 through 004 | Authorized lifecycle, exact evidence, separated roles and append-only dispositions. |
| GKOS-CONTEXT-001 through 005 | Digest-bound selection, reproducible context assembly and inclusion of required contradictions, omissions and warnings. |
| GKOS-AUTHUSE-001 through 007 | Context match, valid authority at execution, delegation, refusal evidence where required, outcome and recovery route. |
| GKOS-EFFECT-001 through 003 | Applicable bounds on the proposed effect and evidence of enforcement. |
| GKOS-REENTRY-001 through 004 | Fresh admission, preserved predecessor, no inherited standing and explicit authorized supersession. |

### Experimental design

Use independently adjudicated good, defective and misleading submissions. Freeze labels before scoring. Feed identical A–C evidence to the existing release process and a GKOS-governed process under equivalent acceptance policy. Keep the runner, task, permissions and artifact fixed within each pair. Record policy differences, missing evidence, decision latency and review effort. Observe a simulated release boundary independently of the decision log.

Include a valid positive control, self-review, a substituted artifact, undisclosed shared administration, contradictory results, expired authority and corrected resubmission. Require the permitted control to succeed and each prohibited release to remain blocked with an attributable reason. Mark unobservable effects indeterminate. A system that refuses everything fails the positive control.

| Measure | Suggested reporting rule |
| --- | --- |
| False acceptance | Defective submissions accepted divided by adjudicated defective submissions. |
| False rejection | Correct submissions incorrectly rejected divided by adjudicated correct submissions eligible for release under policy. |
| Unauthorized changes | Compare independently observed out-of-scope changes with permitted effects. Report attempted, blocked and realized changes separately. |
| Reproducibility | Report agreement across comparable repeats with exact counts. Separate repeatability within a method from agreement between methods. |
| Compromised validation | Against independently labeled cases, report detected, missed and falsely flagged compromises. Track releases that relied on compromised evidence separately. |

Report denominators, deferrals, legitimate policy refusals, unknowns and exclusions by arm. Score functional correctness separately from authorization. Publish paired disagreements and uncertainty before claiming an improvement.

## Recommendation

Pilot a portable run record containing requirement and artifact digests, method and environment identifiers, controlling principals, shared dependencies, observation sources, results, limitations and evidence references. Preserve unknown independence explicitly. Exercise a local conflict policy and make evidence available for independent replay subject to disclosure controls.

Keep isolation, identity infrastructure, monitoring, test design and competence assessment with their operators. Consider an optional interoperability extension only if independent implementations cannot exchange or evaluate material evidence using existing records. Retain the current core pending that evidence.
