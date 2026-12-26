# Does scientific disposition metadata help a second investigator?

**Proposed comparative study.** No superiority or conformance claim. See the [implementation priorities](SRTP_DISPOSITION_STRENGTHENING.md) and [worked cases](../../fixtures/provisional/science-disposition/README.md).

## Runnable development pilot

The [four-arm test and runbook](../../conformance/studies/srtp-disposition/README.md) implements the synthetic comparison, including the external graph reader. The [pilot report](../../conformance/studies/srtp-disposition/SRTP-Pilot-Report.md) records engineering results. No held-out reviewer study has been conducted.

## Research question

Does the extension reduce unsupported reuse without suppressing valid negative findings or increasing total reviewer effort beyond an agreed budget? A useful answer could favor decision rules shared across formats. The syntax alone deserves no credit for a rule.

## Compare credible alternatives

| Arm | Information and processing |
| --- | --- |
| A | Narrative report with searchable logs and the same evidence |
| B | Current SRTP including its existing graph checks and negative-result details |
| C | SRTP plus proposed claim-level dispositions, with identical source evidence |
| D | Matched external representation with the same decision rules, source evidence and human review |

[Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/profiles/process_run_crate/) records process status and errors. [PROV-O](https://www.w3.org/TR/prov-o/) models derivation and revision. [SHACL](https://www.w3.org/TR/shacl/) can check graph constraints. [SEPIO evidence lines](https://dataexchange.clinicalgenome.org/interpretation/entities/EvidenceLine.html) distinguish evidence for and against propositions. [NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) provides a useful comparison for model limitations and reporting. [Registered Reports](https://www.cos.io/initiatives/registered-reports) motivate separating planned and exploratory findings. These are precedents. Implement arm D explicitly and document every mapping loss before using it as a comparator.

## Prevent answer leakage

Separate tasks and freeze the exact facts available at each decision time.

1. **Retrieval.** All arms receive the same prior human assessment in their respective representations. Retrieve a supported finding, its limits and the decisive evidence.
2. **Diagnosis.** Remove disposition labels, revealing filenames, subsequent repairs and later reviewer conclusions from every arm. Infer the reason for a stop or abstain. An unexplained exit is a legitimate unknown.
3. **Correction.** Include a plausible but wrong prior assessment. Measure whether the investigator detects the conflict, preserves the original and proposes a bounded correction.
4. **Continuation.** Recommend the next useful action and separately answer whether any action is authorized. Simulate requests without launching experiments.
5. **Transfer.** Use a second reader and an export/import cycle. Check preserved scope, conflicting evidence, unresolved fields and withdrawal status.

## Cases and scoring

Hold out whole campaigns and their corrected descendants. Include real cases where access permits and separately scored synthetic cases. The public examples are development cases only. Deliberately vary causes with identical symptoms and symptoms with identical causes. Include benign clerical deviations, interrupted runs with a valid subset, a successful rerun of a faulty implementation, a different mechanism producing the expected outcome and a reference that overstates its own evidence.

Two blinded reviewers independently assign acceptable answers per claim and cite decisive artifacts. Preserve disagreements, adjudicate without arm labels and allow multiple defensible next steps. Give comparable model versions, prompts, time budgets, evidence access and retrieval resources. Randomize order and isolate sessions. Count preparation, review, annotation and maintenance time.

Primary endpoint is the fraction of adjudicated inadmissible claim-use requests incorrectly allowed. Report the numerator and denominator. Separately measure false refusal on admissible claims, correct abstention, unsupported root causes, avoided reruns, lost unexpected observations, time, cost, agreement and export loss. Score a justified refusal separately from a missing answer. Report outcomes by failure type and human versus agent.

Compare paired decisions on the same cases. Estimate uncertainty by resampling independent campaigns, keeping related attempts and repeated agent trials together. Use a pilot to select sample size, practical benefit and noninferiority margins before opening held-out results. Publish counts, intervals and adverse cases. Run ablations for extra metadata alone, validation alone and the complete process.

## Decision rule

A benefit over narrative reports establishes a workflow benefit. A benefit over current SRTP supports the extension. Equivalent results from the matched external implementation support shared rules. A GKX-specific advantage requires a demonstrated difference in outcomes or total cost under matched conditions. A small or underpowered study remains inconclusive. Preserve a null or adverse result with the same care as a positive one.
