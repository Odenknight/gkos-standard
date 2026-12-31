# Governed Knowledge Operations Specification (GKOS)

Drafted by Shaun "Oden" Marshall, with AI drafting assistance. Published under owner authorization.

<!-- markdownlint-disable MD013 -->

> A developmental specification (public working draft) for making the path from evidence to consequential action inspectable, testable, and governable.

**Evidence is not truth. Confidence is not authority. Capability is not authority.** Can a governed intelligence system measurably improve the quality of human and machine-assisted decisions while preserving independent judgment, legitimate discretion, and the ability to recognize and correct mistakes?

![Evidence moves through preservation, structure, lineage, validation, review, context, and authorized use](illustrated/figures/fig4-knowledge-flow.png)

GKOS helps make the path from AI evidence to action inspectable. It defines the records and controls needed to connect what an AI system used, what it proposed, who or what could authorize it, and what happened next.

An implementation of GKOS can serve as governance evidence and control middleware across existing data stores, agent runtimes, policy engines and approval systems. It gives those systems a common contract for context, decisions, authority, refusals and outcomes.

When a person or AI system recommends, approves, or takes an action, GKOS is designed to make six questions answerable:

1. What evidence actually entered the system?
2. What did a person, model, tool, or agent claim that evidence meant?
3. Which deterministic controls ran, and what failed or was refused?
4. Who or what had authority to decide, and within what limits?
5. What exact context was presented for that decision or action?
6. What happened next, and how can the result be corrected, challenged, or replayed?

GKOS does not replace databases, records systems, agent runtimes, workflow engines, identity providers, policy engines, professional judgment, or applicable law. It defines the responsibilities and records that allow those components to participate in a governed evidence-to-action chain.

## Specification status and published titles

GKOS is a developmental specification (public working draft).
This README uses **Governed Knowledge Operations Specification**, following the
owner's [README title change in PR #63](https://github.com/Odenknight/gkos-standard/pull/63).
The acronym **GKOS** is unchanged. The signed v0.82.1 edition and earlier
publications retain their recorded title, **Governed Knowledge Operations Standard**,
and their existing citations and identifiers. Cite those editions by their
published title; the current README heading does not rename historical artifacts.
Neither wording asserts consensus, accreditation, certification, or regulatory
approval. Do not describe the current publication as a consensus specification.

See the [conformance-claims policy](conformance/CLAIMS_POLICY.md) and
[v0.82.1 publication receipt](docs/releases/GKOS_2026-09-24_v0.82.1_PUBLICATION_RECORD.md).

## Current standing

GKOS is a developmental specification (public working draft). It began as a single-author pre-standard concept; the goal is to advance it to a pre-standard through an open, multi-stakeholder committee process.

<!-- GRAPHIC-NEEDED: GN-001 Specification maturity path: single-author pre-standard concept, developmental specification (public working draft, current), pre-standard through an open committee (goal), v1.0 gates -->

- **Release coordinate:** GKOS-2026-09-24 v0.82.1
- **Publication status:** live since September 24, 2026 in America/New_York; actual GitHub publication `2026-09-25T00:54:27Z`, verified signed tag and post-tag checks
- **Release record:** [v0.82.1 release](https://github.com/Odenknight/gkos-standard/releases/tag/v0.82.1) · [publication receipt](docs/releases/GKOS_2026-09-24_v0.82.1_PUBLICATION_RECORD.md) · [v0.82.1 release package](releases/2026-09-24-v0.82.1/README.md)
- **Normative population:** unchanged from v0.81 (62 permanent requirements, 28 gate codes)
- **Version DOI (v0.82.1):** [10.5281/zenodo.22949713](https://doi.org/10.5281/zenodo.22949713), archive verified October 7, 2026
- **Previous edition DOI (v0.82 only):** [10.5281/zenodo.22905582](https://doi.org/10.5281/zenodo.22905582) · v0.81: [10.5281/zenodo.22269294](https://doi.org/10.5281/zenodo.22269294)
- **Concept DOI (all versions):** [10.5281/zenodo.22269293](https://doi.org/10.5281/zenodo.22269293)
- **Publication controls:** [v0.82.1 authorization and exact-commit binding](docs/releases/V0821_PUBLICATION_CONTROL.md)
- **Maturity:** developmental specification (public working draft)
- **Governance:** owner-authorized v0.x development; not consensus ratification
- **Machine exchange contract:** GKX 2.0
- **Canonical artifact profile:** GKX-CBOR-1 where required by the applicable artifact contract
- **Profile qualification:** none currently qualified
- **Public second implementation:** awaiting a public second implementation
- **Current ecosystem program:** R21 informative interoperability work for MCP, A2A, ACS, agent governance, evidence packaging, public pilots, and deployment guidance

The current v0.82.1 documentation patch clarifies publication status and existing claims controls. Its technical baseline is unchanged from v0.82, with the normative population retained from v0.81. The v0.81, v0.82 and v0.82.1 editions have verified archival records; the [v0.82.1 receipt](docs/releases/GKOS_2026-09-24_v0.82.1_PUBLICATION_RECORD.md) binds its archive to the signed release commit. Publication and archival identity establish no profile qualification, certification, or independently demonstrated effectiveness.

[Technical orientation](TECHNICAL_README.md) ·
[Beginner's guide](guide/README.md) ·
[Master standard](standard/00_GKOS_Master_Standard.md) ·
[Requirements registry](requirements/REGISTRY.md) ·
[Conformance](conformance/README.md) ·
[CIA triad alignment](docs/GKOS_CIA_TRIAD_ALIGNMENT.md) ·
[Reference infrastructure](docs/implementation/GKOS_REFERENCE_INFRASTRUCTURE.md) ·
[Practitioner blueprint](docs/implementation/GKOS_INFRASTRUCTURE_PRACTITIONER_BLUEPRINT.md) ·
[Ecosystem interoperability](docs/ecosystem/README.md) ·
[Roadmap](ROADMAP.md)

[Documentation corpus status](docs/CORPUS-STATUS.md) distinguishes historical
July inputs from current guidance, domain pilots and standards engagement.

## Published release and current development

The signed v0.82.1 documentation patch is the published edition; its technical baseline is unchanged from v0.82 and its normative population is unchanged from v0.81. Current `main` also contains [accepted R22 informative architecture](decisions/R22_Canonical_Informative_Architecture_Development_Decision_Record.md) and [accepted R23 Layer-3 semantics](decisions/R23_Layer3_Interoperability_Semantics_Development_Decision_Record.md). Under R24, R22 is carried into the informative v0.82 edition; R23 remains prospective for the next normative edition after v0.82. Neither acceptance publishes an edition or qualifies an implementation. The [Layer-3 work packet](docs/v082/V82-01_L3_INTEROPERABILITY_WORK_PACKET.md) and [ambiguity register](docs/ecosystem/AMBIGUITY_REGISTER.md) identify remaining evidence work.

<!-- GRAPHIC-NEEDED: GN-002 Edition and publication flow: main, release candidate, signed tag, release package, GitHub Release, Zenodo DOI, publication record; v0.81 to v0.82.1 and the v0.83 line -->

The separate ISO, EU and NIST add-ins below are informative proposals. The more detailed [NIST requirement crosswalk](docs/GKOS_ISO42001_NIST_AIRMF_CROSSWALK.md) was merged through [PR #42](https://github.com/Odenknight/gkos-standard/pull/42) after bounded source review and validation. It remains informative, pinned to its recorded GKOS baseline, and establishes no implementation conformance or NIST endorsement; its ISO Annex A mapping remains verification-held.

## GKX namespace rebase and version history

The GKX 2.0 naming consolidation is a machine-namespace transition, not a
flattening of record structure or a reset of every component's version number.
The recorded sequence is:

- **August 3, 2026 — [R12-093](decisions/R12_Ecosystem_Compatibility_Development_Decision_Record.md):**
  GKX 2.3 continued the former OKF+ 2.2/2.3 exchange line, initially preserving
  compatibility identifiers.
- **August 5, 2026 — [R14](decisions/R14_GKX_2_0_Breaking_Machine_Namespace_Development_Decision_Record.md):**
  GKX 2.0 became the sole current machine namespace, superseding the earlier
  identifier-preservation policy. Current standard frontmatter declares
  `gkx_version: "2.0"`; commands and state use `gkx`, `.gkx/`, and `GKX-*`.
- **Engine compatibility:** the historical projection identifier
  `gkx-2.3-validating-projection` and API `buildGkx23Projection` are retained.
  They are separate coordinates from the public namespace, frontmatter schema,
  Engine package version, and GKOS publication version. Do not rewrite stored
  records or profile identifiers merely to make their numbers match. See the
  [standard compatibility matrix](conformance/provisional-requirements/version-compatibility.matrix.json)
  and [Engine compatibility guide](https://github.com/Odenknight/GKOS-Engine/blob/main/docs/VERSION-PROFILE-COMPATIBILITY.md).

The development [frontmatter schema](schemas/gkx-frontmatter-2.0.schema.json)
defines the flat record header; its optional `supersedes` and `superseded_by` arrays express
predecessor and successor references. Supersession is established behavior,
not an application-specific invention. These declarations do not themselves
supply authority; see [supersession](guide/03-core-ideas.md#supersession) and the
[schema validation boundaries](schemas/README.md#frontmatter-lineage).
Under [R13-101](decisions/R13_Conformance_Honesty_and_Alignment_Development_Decision_Record.md),
new authored note UIDs use lowercase UUIDv7; valid lowercase UUIDv4 legacy
identities remain permanent. Schema acceptance of both does not relax writer policy.
The explicit supersession-field validation is a development change; the signed
v0.82.1 edition and its archived schemas retain their published contents.

## Why GKOS exists

Modern AI systems can retrieve records, combine evidence, create assertions, call tools, delegate work, and change external systems faster than a person can inspect every intermediate step. Conventional logs often show that a call occurred, but not whether the source was current, which contradictions were known, which policy version controlled the operation, which authority was valid at action time, or what corrective route existed afterward.

GKOS keeps several things distinct that are frequently collapsed together:

- preserved evidence;
- human, model, tool, and agent assertions;
- deterministic validation and control results;
- authorized dispositions and decisions;
- purpose-bound context;
- grants, delegation, expiry, suspension, and revocation;
- consequential actions, refusals, outcomes, and recovery routes.

It does not declare absolute truth. It makes the path from evidence to action explicit enough to inspect, reproduce, challenge, correct, and test.

## From data to authorized action

<img src="graphics/diagrams/gkos-evidence-to-authorized-action.jpg" width="570" alt="GKOS workflow: preserve evidence, prepare context, check controls, obtain required review, validate action-time authority, attempt within limits, and record the outcome or refusal as new evidence.">

The illustration follows a request through preservation (L1–L3), exact context preparation (L6), required controls (L4), required review (L5), and action-time authority (L7). A failed requirement routes to a pause or refusal. An admitted attempt records its result and recovery route, then becomes new L1 evidence for future evaluation without inherited approval.

Layers are cumulative responsibilities, so checks and review can repeat as the proposal or context changes. Access restrictions apply before disclosure. People and deployed systems perform the work; GKOS defines the contracts.

[Read the full stack walkthrough and integration contract](docs/implementation/GKOS_END_TO_END_WORKFLOW.md) · [Download the illustration](graphics/diagrams/gkos-evidence-to-authorized-action.jpg)

## GKOS and the CIA triad

The CIA triad expresses three security goals: **Confidentiality**, **Integrity**, and **Availability**. GKOS applies that mindset to the path from evidence to action: respect access restrictions, preserve the basis for decisions, and make authorized use and recovery accountable.

- **Confidentiality:** require authorization before protected information reaches people, agents, logs, or other outputs; preserve sensitivity and purpose restrictions.
- **Integrity:** preserve sources and lineage, bind decisions to exact evidence, reproduce captured context, and record authorized changes or refusals.
- **Availability:** govern review queues and record outcomes, refusals, and recovery routes so operators can restore authorized service. Deployments still need backups, redundancy, and tested recovery.

![CIA objectives mapped to GKOS controls, records, and deployment responsibilities](graphics/diagrams/gkos-cia-overview.svg)

This informative alignment is pinned to the v0.81 technical baseline, unchanged by v0.82 and v0.82.1. GKOS supplies governance contracts and evidence; deployed controls and operational tests establish security outcomes.

**[Read the full CIA triad alignment and requirement mapping](docs/GKOS_CIA_TRIAD_ALIGNMENT.md).**

## Proposed ISO, EU and NIST add-ins

Separate informative proposals show how GKOS records could support [ISO AI management processes](docs/ecosystem/GKOS_ISO_AI_MANAGEMENT_ADDIN_0.1_DRAFT.md), [EU AI Act evidence workflows](docs/ecosystem/GKOS_EU_AI_ACT_ADDIN_0.1_DRAFT.md), and [NIST AI risk-management activities](docs/ecosystem/GKOS_NIST_AI_GOVERNANCE_ADDIN_0.1_DRAFT.md). Each identifies sources, implementation gaps and pilot tests. They are candidate contributions for review, with no endorsement or conformity claim.

[Review the bounded middleware pilot proposal](docs/ecosystem/GKOS_MIDDLEWARE_PILOT_0.1_DRAFT.md).

## The seven cumulative responsibilities

![The GKOS seven-layer model and its governing records](illustrated/figures/fig1-seven-layers.png)

| Layer | Responsibility | Required result |
| --- | --- | --- |
| **1. Original Sources** | Preserve what was received or observed with revision, provenance, custody, sensitivity, retention, and acquisition evidence | Source Record |
| **2. Structure and Identity** | Assign stable governed identity, type, schema, version, and representation without treating filename or path as identity | Structured Knowledge Object |
| **3. Relationships and Lineage** | Record typed, sourced, temporal, scoped, and attributable assertions, contradictions, dependencies, corrections, and supersession | Assertion and lineage records |
| **4. Validation and Control** | Apply deterministic requirements and restrictions; applicable mandatory failures block, refuse, roll back, or freeze as specified | Diagnostics and Control Receipts |
| **5. Review and Workflow** | Bind an authorized, append-only disposition to the exact proposal and evidence reviewed | Decision Record |
| **6. Context Presentation** | Capture non-deterministic selection, then assemble reproducible, purpose-bound, restriction-aware context | Selection Envelope and Context Manifest |
| **7. Authorized Use** | Bind consequential use to exact context, valid authority, actor roles, delegation, effect scope, outcome, and recovery | Authorized Use Record or Refusal Receipt |

The layers are cumulative responsibilities, not seven products and not a required synchronous network pipeline. A deployment may place multiple responsibilities in one service or distribute them across several systems.

Higher layers do not silently rewrite lower layers. When an upper-layer outcome later becomes evidence, it re-enters as a new Layer-1 source without inheriting the standing of the action that produced it.

## A simple example

Consider an AI assistant proposing a customer refund:

![A refund proposal moves from preserved evidence and captured context to checks, required review and valid authority. Met requirements permit an attempt with an Authorized Use Record; a failed mandatory check produces a refusal and its receipt.](graphics/diagrams/gkos-accountable-refund.svg)

[Download PNG](graphics/diagrams/gkos-accountable-refund.png)

1. The request, account record, and applicable policy versions are preserved as sources.
2. The agent's interpretation is recorded separately from those sources.
3. Deterministic controls check purpose, sensitivity, delegation, limits, and required evidence.
4. A routine reversible case may proceed under valid standing authority; an exception may require an authorized review and Decision Record.
5. The exact evidence, contradictions, warnings, restrictions, and policy versions presented for the decision are bound in a Context Manifest.
6. Authority is checked again at action time and the attempted effect is recorded with its scope and outcome.
7. The result returns as new evidence rather than rewriting the original request or decision history.

GKOS does not decide whether the refund policy is fair or lawful. It makes the operation and responsibility chain inspectable and testable.

## A governance architecture, not another runtime

![Human knowledge connects to the GKOS control plane, which connects governance responsibilities to agent runtimes, workflow engines, and identity and policy systems](graphics/diagrams/gkos-control-plane.svg)

[Download PNG](graphics/diagrams/gkos-control-plane.png) · [Editable diagram source](graphics/diagrams/gkos-control-plane.mmd)

GKOS can be realized as an embedded library, sidecar, service, gateway, event-driven control plane, workflow contract, or federation of existing systems. The specification does not mandate one database, one cloud, one agent framework, one identity system, or one protocol.

The governing distinction is:

- **Capabilities** retrieve, reason, route, store, sign, authorize access, or execute.
- **GKOS contracts** state what evidence, authority, context, disposition, failure, and receipt information must survive when those capabilities are used.

Existing tools remain useful. They simply do not become GKOS-conformant by being installed.

## Important boundaries

- Extraction software is not by itself an immutable source-preservation system.
- A content digest fingerprints bytes or a revision; it is not automatically the stable governed identity of an object across versions.
- A graph edge is not automatically a governed assertion, acceptance, correction, or supersession decision.
- Authentication is not authorization, and authorization is not a Decision Record.
- A signature or transparency-log entry establishes only what its trust model and signed statement support; it does not prove truth, substantive authority, safety, or GKOS conformance.
- A model grader may provide evidence or monitoring, but it cannot silently replace a deterministic mandatory gate.
- Retrieval may be non-deterministic, but the operative selection must be captured before deterministic context assembly when the applicable contract requires it.
- Protocol transport does not itself create GKOS authority.

## Agent and protocol interoperability

GKOS remains protocol-neutral. R21 develops separately versioned, informative implementation bindings so the specification can remain useful while the agent ecosystem changes.

Recorded R21 external-source baselines include:

- Model Context Protocol `2026-07-28`, with an explicit migration lane from `2025-11-25`;
- Agent2Agent Protocol `v1.0.1`; and
- OWASP Agent Control Standard `v0.1.1` public preview.

These are recorded review baselines, not claims to the latest external versions. Recheck the [external-source register](docs/ecosystem/EXTERNAL_SOURCE_REGISTER.md) and upstream sources before making new publication or implementation claims. A protocol version, SDK version, service version, gateway version, and product version are separate coordinates.

MCP, A2A, and ACS do not become normative GKOS dependencies merely because GKOS publishes a mapping. A binding identifies what the external protocol can carry or observe and what additional GKOS evidence or control is still needed.

For consequential agent actions, authentication or a successful protocol request is insufficient by itself. The applicable purpose, authority, delegation, context, deterministic controls, effect scope, outcome, refusal, and re-entry requirements still apply.

## Why standards communities may care

NIST and other public standards and governance efforts increasingly focus on agent identity, authorization, delegation, interoperability, logging, provenance, security evaluation, and human accountability. GKOS is intended to provide candidate operationalization artifacts for those kinds of implementation questions: durable records, exact context, deterministic gate evidence, role separation, bounded delegation, and action receipts.

This is an informative relationship, not an endorsement claim. GKOS is not a NIST publication and does not claim NIST, NCCoE, ISO, OWASP, IMDA, or another body's approval, alignment, conformity, certification, or regulatory standing.

Informative crosswalk: [`GKOS-XW-002`](docs/GKOS_ISO42001_NIST_AIRMF_CROSSWALK.md) proposes evidentiary relationships with NIST AI RMF 1.0 against the published v0.81 baseline; ISO/IEC 42001 Annex A mappings remain verification-held. It does not change current specification requirements or profiles, establish alignment, conformance, certification, endorsement, or regulatory compliance, or replace a deployment-specific control-evidence mapping. A bounded action pilot requires its own execution evidence.

Browse the [crosswalk assessments](docs/crosswalk-assessments/README.md) for illustrated comparisons, including [validator independence](docs/crosswalk-assessments/validator-independence/README.md), external control responsibilities and proposed verification exercises.

The R21 external-source and review-disposition registers preserve exact reviewed versions, access dates, limitations, corrections, and superseded claims so changing external frameworks do not silently rewrite the specification.

### Who can stop an authorized mistake?

In *The Ultimate Computer*, Kirk authorizes the connection to M-5. McCoy questions whether the remaining crew could take over if it failed. The [Daystrom case study and UC-09 assessment](docs/crosswalk-assessments/ultimate-computer/README.md#uc-09--the-architect-is-wrong) examines how a challenge could reopen review before execution and how an operator could verify recovery.

[![Where GKOS could help before connection, during loss of control and at recovery. The operator must independently verify that the helm responds.](docs/crosswalk-assessments/ultimate-computer/uc-09-crosswalk.png)](docs/crosswalk-assessments/ultimate-computer/README.md)

This fictional example illustrates the division of responsibility. GKOS can make a decision and its evidence reviewable. The deployment must enforce the stop and demonstrate that control has actually transferred.

## Adoption paths

GKOS can be adopted incrementally, but named claims have exact boundaries.

![Choose a GKOS starting point by use: Viewer/Projection for read-only display; Core for governed records and decisions; Core plus the GCP-6 Context-Only Extension for context compilation; Advanced for consequential agents and automation.](graphics/diagrams/gkos-adoption-paths.svg)

[Download PNG](graphics/diagrams/gkos-adoption-paths.png)

| Participant or use | Appropriate first target |
| --- | --- |
| Read-only display surface of a viewer, dashboard, audit, or oversight product | Viewer/Projection Profile |
| Organization governing records and decisions | GKOS Core |
| Retrieval or decision support that does not perform consequential action | GKOS Core plus the GCP-6 Context-Only Extension |
| Consequential agents and automation | GKOS Advanced |
| Protocol, infrastructure, or middleware provider | Bounded implementation binding plus the applicable GKOS profile |

A deployment may truthfully report lower-layer capability without calling it GKOS Core or Advanced.

The active fixture catalogs currently create **no qualifying profile**. Passing a subset of mechanisms, registry checks, or mutation tests therefore must not be presented as a complete tier or certification result.

## Exact-bound claims

A serious GKOS claim identifies at least:

- exact GKOS release and GKX version;
- claimed profile and applicable requirement population;
- implementation version and immutable commit or artifact digest;
- schemas, policies, canonicalization profile, and relevant adapters;
- fixture catalog and runner versions;
- operating environment and dependency closure;
- executed, passed, failed, skipped, unsupported, and unevaluated results;
- exceptions and limitations;
- assessment scope and whether the result is self-attested or independently verified.

R21 is also developing the informative GKOS Conformance Evidence Package so evidence can be exchanged without confusing package integrity with conformance assessment.

## What GKOS cannot establish by itself

GKOS cannot, by itself, establish that:

- a source is factually correct;
- a model output is accurate, unbiased, safe, or appropriate;
- a policy is lawful, fair, ethical, or complete;
- an identity provider, credential, ledger, signature system, policy engine, or runtime is uncompromised;
- a reviewer reached the correct substantive conclusion;
- a deployment complies with a law, regulation, NIST framework, ISO standard, or sector rule; or
- an implementation is certified or accredited.

Those determinations require their own evidence, competent authorities, assessment scope, and recognized conformity or regulatory processes where applicable.

## Public implementation and participation

GKOS is implementation-neutral. Public implementations, adapters, viewers, validators, assessment tools, and services are welcome, but public claims must remain evidence-bound.

Current standing: **awaiting a public second implementation**.

A second implementation must be publicly inspectable enough to evaluate its source, interpretation path, dependencies, ownership, operation, fixtures, evidence, limitations, and independence. No private repository or unpublished implementation is counted or implied as public second-implementation evidence.

Different ownership is ideal, not mandatory. The outstanding need is different
functioning products with demonstrated implementation independence; shared
ownership alone is not a disqualifier. A renamed package or another interface
to the same implementation does not by itself supply that evidence. See the
[September 12 owner clarification](docs/decisions/2026-09-12-implementation-independence.md).

Commercial implementation support, hosted validation, training, and assessment tooling are compatible with the project. The term **GKOS certified** is reserved until a governed certification scheme and competent independent certification process exist.

## Contributing

High-value contributions include:

- independent implementation reports;
- negative, boundary, mutation, downgrade, bypass, and recovery fixtures;
- protocol and framework mappings with exact version evidence;
- public pilot results, including failures and implementation burden;
- security, privacy, legal, accessibility, records, scientific, and human-factors review;
- clearer public examples and translations;
- multi-stakeholder governance participation for the v1.0 path.

See [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), and the [roadmap](ROADMAP.md).

## Publication, citation, and licensing

Documentation and original graphics are licensed under CC BY 4.0; schemas, fixtures, workflows, scripts, and reference code are licensed under Apache-2.0. See [LICENSE.md](LICENSE.md), [NOTICE.md](NOTICE.md), and [ZENODO.md](ZENODO.md) for licensing, attribution, archival publication, and version-specific citation guidance.

Suggested citation for the current published release: Shaun Allan Marshall. *Governed Knowledge Operations Standard (GKOS), GKOS-2026-09-24 v0.82.1.* GitHub, September 24, 2026 (America/New_York). [Signed release and source](https://github.com/Odenknight/gkos-standard/releases/tag/v0.82.1). See [CITATION.cff](CITATION.cff) and the [publication receipt](docs/releases/GKOS_2026-09-24_v0.82.1_PUBLICATION_RECORD.md).

The verified v0.82.1 version DOI is [10.5281/zenodo.22949713](https://doi.org/10.5281/zenodo.22949713). All 426 archived files match the signed release commit. The [v0.82 DOI](https://doi.org/10.5281/zenodo.22905582) identifies the previous edition only. The [concept DOI](https://doi.org/10.5281/zenodo.22269293) identifies the archived version series; use the version DOI for an edition-specific citation.

## Maturity and governance boundary

GKOS v0.x is a developmental specification (public working draft) under Founder/Initial Editor governance. It is not an accredited standard, consensus publication, certification program, legal opinion, or regulator approval.

The v1.0 path requires materially stronger governance and external evidence, including multi-stakeholder maintenance, appeals and succession mechanisms, public review, a publicly demonstrated second implementation, interoperable evidence exchange, pilot results, and archival release controls.

Until those gates exist, the repository should prefer precise evidence over maturity language and implementation usefulness over claims of institutional authority.
