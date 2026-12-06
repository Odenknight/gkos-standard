# Fifty AI risks and control responsibilities

[Poster and assessment](README.md) · Informative revision for v0.82.1

Adapted from the 4 November 2026 Claude-assisted assessment prepared for Shaun “Oden” Marshall against v0.81. Risk names and codes follow Dr. Drijesh Patel’s taxonomy as recorded there. This revision retains the individual risks and revises the mapping language. The draft mixed overlapping classifications and inconsistent totals. No aggregate coverage score or proposed requirement is carried forward.

Read each middle column as a possible deployment use subject to applicable profiles and supplied evidence. For provenance consult identity, lineage and re-entry requirements. For selection and sharing consult context and disclosure. For decisions and effects consult review, authorized use and effect scope in the [registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). The final column identifies work that remains even with those controls.

## Data

| Risk | Governance contribution | External responsibility |
| --- | --- | --- |
| DP · Data Poisoning (training data tampered) | Preserve dataset origin | Training pipeline integrity |
| LK · Data Leakage | Check protected recipients | Egress filtering and memorization tests |
| PV · Provenance Gap | Trace source and transformations | Verify pre-ingestion history |
| CR · Consent Risk | Bind purpose and authority | Establish consent validity and withdrawal |
| DQ · Data Quality | Carry required conflicts | Validate domain accuracy |
| DD · Data Drift | Record reassessment and supersession | Detect distribution change |
| MC · Model Collapse | Identify reintroduced synthetic material | Monitor training diversity |
| PI · PII Exposure | Apply disclosure rules to classified data | Detect and minimize personal information |
| ES · Embedded Secrets | Restrict protected content | Scan and rotate secrets |
| RP · RAG Poisoning | Preserve selected evidence and lineage | Secure indexes and test retrieval |

## Models

| Risk | Governance contribution | External responsibility |
| --- | --- | --- |
| HL · Hallucination | Review claims against evidence | Independently check facts |
| SY · Sycophancy | Separate proposer and reviewer | Test agreement bias |
| BS · Bias | Retain inputs for examination | Measure disparate outcomes |
| EX · Explainability | Reconstruct reviewed context | Assess model interpretability |
| MD · Model Drift | Link review to version evidence | Monitor drift |
| EG · Eval Gaps | Preserve evaluation scope and omissions | Design valid benchmarks |
| RT · Red Team Gap | Record findings and disposition | Conduct adversarial exercises |
| SR · Silent Regression (vendor updates) | Compare pinned contexts | Detect provider changes and rerun tests |
| RH · Reward Hacking | Record what the grader accepted | Test intended outcomes independently |
| MS · Model Supply Chain | Bind review to identified artifacts | Verify dependencies and weights |

## Agents

| Risk | Governance contribution | External responsibility |
| --- | --- | --- |
| EA · Excessive Agency | Check delegation and requested effects | Enforce least privilege |
| GH · Goal Hijacking | Bind purpose and effect scope | Detect changed intent |
| TP · Tool Poisoning | Check permission for use | Verify tool integrity externally |
| TM · Tool Misuse | Record actors and bounds | Enforce actual arguments |
| MP · Memory Poisoning | Admit reintroduced material without inherited approval | Restrict writes and inspect sources |
| PE · Permission Escalation | Check current grants | Authenticate and distribute revocations |
| CF · Cascading Failure | Preserve delegation and outcome chains | Operate circuit breakers |
| ID · Identity Sprawl | Distinguish action roles | Inventory and retire accounts |
| RG · Rollback Gap | Bind outcome and recovery route | Test compensation and irreversible effects |
| RL · Runaway Loops | Check individual effects | Enforce cumulative budgets and stop rules externally |

## Security and operations

| Risk | Governance contribution | External responsibility |
| --- | --- | --- |
| II · Indirect Injection | Trace retrieved instruction sources | Isolate untrusted content |
| PJ · Prompt Injection | Check proposed effects | Test prompt defenses |
| JB · Jailbreak | Retain applicable action gates | Evaluate model safeguards |
| DF · Deepfake Fraud (executive impersonation) | Require valid authority | Authenticate principals independently |
| CA · AI Cyberattacks | Govern response decisions | Operate detection and response |
| TT · Token Theft | Check current authority | Protect and revoke credentials |
| DE · Data Exfiltration | Authorize protected disclosure | Monitor alternate channels |
| SH · Shadow AI | Document declared scope | Discover unmanaged systems |
| CO · Cost Overrun | Record bounded actions | Meter cumulative spend externally |
| VD · Vendor Dependency | Support record exchange | Test migration and service continuity |

## Governance

| Risk | Governance contribution | External responsibility |
| --- | --- | --- |
| OG · Ownership Gap | Identify decision roles | Assign accountable owners |
| HO · Human Oversight (rubber-stamp) | Bind review to evidence | Test competence and meaningful intervention |
| TR · Traceability | Connect evidence to use | Check capture completeness |
| AG · Audit Gap | Preserve dispositions and refusals | Independently audit controls |
| IV · Inventory Gap | Identify governed actors and artifacts | Maintain enterprise inventory |
| EU · EU AI Act | Supply scoped decision evidence | Determine applicable obligations |
| GT · GPAI Transparency | Retain supplied documentation | Obtain provider disclosures |
| IP · IP and Copyright | Trace asserted origin and restrictions | Verify rights and licenses |
| ET · Ethics Risk | Preserve reasons and dissent | Conduct stakeholder impact review |
| ST · Standards Gap (ISO 42001, NIST AI RMF) | Map relevant evidence | Assess each applicable external requirement |
