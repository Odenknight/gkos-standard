# What the four arms carry

The unit is a requested use of one proposition at one decision time. A scientific assessment does not authorize action. All four arms receive the same question and log bytes. The human vocabulary, evidence access, review requirements and advisory next-step options are common. Where an earlier assessment is supplied, the same substantive information is available in all four formats. Giving A and B the assessment in prose makes them strong comparators. This pilot primarily tests packaging and retrieval. A later ablation must isolate the cost and effect of creating assessments at all.

| Arm | Native representation | Executed checks |
|---|---|---|
| A | Searchable UTF-8 report and plain logs with evidence identifiers and hashes | Report regeneration, file resolution, hashes and handoff |
| B | SRTP-DRAFT-0.1 manifest, events, result, hypothesis and reviewer narrative. No science_disposition extension | Unmodified upstream AJV trace schema and evaluateGraph, including request, event, artifact and receipt bindings. A compact view is distributed |
| C | B plus GKX 2.0 Result or NegativeResult and the provisional claim disposition. Prior interpretation occupies the extension | Same graph checks, localDiagnostics, bindingDiagnostics without a trusted reference, independent file hashes and triage |
| D | Self-contained JSON-LD process graph. RDFLib parses it, pySHACL executes local shapes, a separate graph reader checks bindings and applies triage | SHACL Core, exact evidence membership, run and revision consistency, matching action status, extension fields, transfer via N-Triples |

## External comparator

The [Workflow Run RO-Crate Process Run profile 0.6](https://www.researchobject.org/workflow-run-crate/profiles/process_run_crate/) is the relevant profile because no explicit executable workflow definition is being exchanged. See also [RO-Crate 1.3](https://www.researchobject.org/ro-crate/specification/1.3/), [PROV-O](https://www.w3.org/TR/prov-o/) and [SHACL](https://www.w3.org/TR/shacl/). RDF uses the PROV namespace, the RO-Crate-style http schema.org expansion and a local application vocabulary under `https://example.org/pilot/`. No remote context is fetched.

| Meaning | D expression | Limits |
|---|---|---|
| Package, process, operator and tool | Metadata CreativeWork about ./ Dataset, hasPart and mentions. CreateAction plus prov:Activity, instrument SoftwareApplication, agent and wasAssociatedWith | Inline context and selected terms. No conformsTo assertion, official crate validator, complete profile metadata or formal workflow graph |
| Design and records | Plan via object and prov:used. Result files via result and prov:wasGeneratedBy. E1 is a logged copy of the plan, E2 the observation. E3 comes from a separate audit activity | Synthetic logs stand in for source aliases. A digest identifies their bytes only. It cannot establish relevance or integrity of a real experiment |
| Execution | CompletedActionStatus or FailedActionStatus, generic error on failure, x:execution for exact local state | Status describes execution. It does not entail that a proposition is true. Corpus exercises succeeded and failed. The prefix case describes a completed reduction of an interrupted parent |
| Claim and prior review | prov:Entity, wasAttributedTo, wasDerivedFrom, local about link to proposition, scope, uncertainty, finding, reason, attribution, discovery, validity, phase, mechanism and limits | PROV does not supply these scientific meanings. D needs the published local shapes, full vocabulary and rule implementation. Identity verification, independent review and semantic parsing remain outside scope |
| Negative findings, controls and sensitivity | Local NegativeDetails node, x:control and x:sensitivity point at E2 where applicable | One log can contain several observations. The link cannot identify a decisive sentence or distinguish a genuinely independent control |
| Corrections | V1 derived from E1/E2. V2 wasRevisionOf V1 and cites E1/E2/E3. Local priorStatus records retained or withdrawn | Revision alone implies no withdrawal. V1 remains available for history. No deletion, graph-wide automatic invalidation or proof of chronology |
| Validation and authorization | SHACL for types, counts, terms and cross-field constraints. Local code for equality, evidence and revision checks. Authority fixed to none | Constraints check this finite graph only. No inference engine, signatures or live permissions. Unsupported input is outside the tested profile |

### Scope of parity

The comparator is implemented separately in external.py. It reads RDF nodes and edges with no access to adjudication labels. It uses local scientific predicates because the standards leave those choices open. The C reader reconstructs fields from the SRTP result and extension. The D reader follows RDF links. The harness compares recovered semantic values, including uncertainty and negative details. It omits the carrier-specific draft profile string. For the common supported subset the two triage functions must agree.

1. Reject malformed structures and unbound evidence. A recorded withdrawal excludes V1 even if previously supported.
2. Hold scientific inference on incomplete work, invalid or unchecked interpretation, or unresolved findings. Narrow process observations can still be cited.
3. Restrict nondetection to the documented threshold. Retain a bounded contradiction as negative evidence. Pass a supported observation for in-scope review only.
4. The reader must compare the requested sentence to the evidence, distinguish outcome from mechanism and assess admissibility. Triage is logged by the test harness and never shown as an answer. The demo reader only enforces explicit transfer status.

The scientific fields follow the common study vocabulary. The external test ports thirteen of fourteen upstream mutations. An inconsistent uid/id pair has no literal mapping to one RDF node identifier. Removing evidence, using a missing control and assigning an unsupported cause do have graph analogues. Eight extra SHACL challenges overlap these tests. Their counts cannot be added as independent risks. Full differential equivalence outside the generated graphs has not been established.

### What gets preserved and what changes

- The [original fixtures](../../../fixtures/provisional/science-disposition/README.md) remain unchanged. Their IDs, titles and aliases are withheld from timed views. Synthetic P01 administrative scaffolding supplies historical version coordinates, actor, dataset, code, environment and receipt placeholders. These are fixture tokens. Only the delivered E files have independently recomputed data hashes. Paired hypotheses share a run. Corrected executable attempts use distinct run IDs in one campaign. No private inputs or new physics calculations are represented.
- B and C carry the same graph context. Only the reviewer-facing fields are shown. The archived bulk outcome stays success with extra negative details because the draft NegativeResult enum disallows success. The other contradictions and the nondetection use NegativeResult when compatible. Numerical examples are observations in E files. The numeric_claims array is empty, so the pilot does not validate arithmetic provenance.
- Diagnosis has no prior interpretation. B and C are intentionally identical in substance. Their partial graphs have empty results and an administrative indexing note. The full schema's sole expected failure is minItems at /results. The compact views omit the note. No fake assessment is inserted.
- E3 and the two summary versions are a separate exchange layer alongside B/C, outside the original run and the upstream result validator. D explicitly links versions and the audit. A states those relations in text. V2 withdraws or retains V1 and supplies current wording. It does not rewrite the historical assessment.
- All transfer packets go through ZIP export and reimport. D also undergoes RDF serialization and parsing with exact triple-set comparison. The second program in readback.py reopens delivered books and extracts status independently. It shares the author and design. There has been no external implementation review or second human reading.
- A regeneration check is an exact text comparison, not general narrative understanding. C/D pass an explicit shared-error challenge even when an unsupported sentence survives validation. A dialect using other RDF serializations, ontology entailment, arbitrary vocabulary or different context expansion needs additional qualification.
