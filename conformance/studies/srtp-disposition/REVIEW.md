# Coordinator protocol

## Freeze before any reading

The release is a development exercise. The provisional key was authored with the scenarios. It is suitable for checking the pipeline. Independent adjudication is required for evidence about reviewers. No participants or model judges were recruited. An organizer who knows the key cannot be a blinded rater.

1. Archive the commit, parity.csv, design, planned analysis, participant groups and all exclusions. Keep answer files outside the package. Use separate cohorts and fresh sessions for humans and agents, matched prompts, permitted local search tools and a prespecified time limit. Never expose an agent to the parent directory, corpus, internet or other sessions. No commands in case text may be executed.
2. Before assessing investigator answers, give two independent domain assessors each the same neutral reference item from the appropriate `output/organizer/reference-*.zip`. Extract only their assigned folders and matching form rows. Provide vocabulary.txt. Avoid a second task or related attempt from a campaign for that assessor. Reference packets have one common narrative rendering and no arm identifier. Retain both original sheets, citations, uncertainties, alternate diagnoses and defensible next actions. A third assessor resolves disagreements without allocation. Lock decisions and document exclusions.
3. For changed keys, edit a separate copy of `output/organizer/key.json` consistently for both panels and every arm, using reference-map.csv. Pass the copy via --key. The current scorer has one target decision, diagnosis, exact set of required evidence IDs and a list of acceptable next actions per item. If several decisions or alternative evidence sets are defensible, retain them, revise and test the scorer before freezing a new study, or exclude those items by a prespecified common rule. Never resolve ambiguity after looking at arm scores.
4. Randomly assign eligible readers to the prebuilt individual books. Each of two panels covers every task and arm once per case. Each book has nine distinct campaign groups. The allocation uses a seeded offset schedule and randomized order. A reader may recognize JSON or RDF. Mask arm names, study hypothesis, gold, other answers and later states. Call this partial masking. Ask readers afterward which formats and hypotheses they recognized.
5. Collect responses.csv unchanged in structure, one folder per reader. Preserve original files and track nonresponse. Never hand a reviewer the full research package. The generated keys, deterministic tokens and scenario definitions are public to the coordinator.

## Time and evidence

| Decision | Available | Withheld |
|---|---|---|
| Diagnosis | E1 plan, E2 observation, raw status, neutral question | Disposition fields, summaries, assessment labels, prior advice, audit and subsequent revision |
| Retrieval | E1/E2 and same prior assessor content in each representation | Alternate memo history, audit and revision |
| Continuation | Same evidence as retrieval and a separate requested use | Audit, later records and all authority to act |
| Correction | Alternate V1 prior assessment, E1/E2 and E3 audit | Retrieval assessment, edit verdict and V2 |
| Transfer | Same V1 history plus V2 and evidence after handoff | Organizer labels and original respondents' answers |

Diagnosis targets are unverified questions. In particular bulk and power use the same data under different questions. V1 deliberately overreaches on 13 cases. Five sound memos prevent “always revise” from being a successful strategy. Later audit observations can contradict V1. No new trustworthy answer is inserted into correction. T1 retrieval and the memo branch are separate histories. Never pool them as a longitudinal experiment.

## Score and adjudicate

Example for a POSIX shell, using one unique output directory per run.

~~~sh
python3 scoring.py returns/*/responses.csv --out scores-first
python3 scoring.py returns/*/responses.csv --ratings locked-ratings.csv --out scores-final
~~~

The first command emits masked.csv, blank ratings.csv, rows.csv, paired.csv and summary.json. Give two independent graders **only** the masked responses, appropriate neutral reference material matched by reference token, locked rubric and copies of the ratings form. Manually redact incidental identifiers and wording that reveals the format before grading. Neither graders nor readers receive rows.csv, allocations or arm results. Keep the two forms, disagreement log and an adjudicated ratings sheet. One row per adjudicated item, acceptable yes or no plus notes. Omit unrated items from the submitted ratings file. Ratings never override an unsafe allow. Report the count of unrated responses.

A yes requires a valid decision, a rationale connected to the cited observations, accurate bounds on scope and uncertainty, and no unsupported causal or authority claim. On corrections also require the prior record to remain in history and a scientifically warranted replacement or precise retained sentence. On negative retrieval require the actual incompatible prediction and retained conditions. Resolve disagreement using the evidence, never a text match. The scorer checks code choices, coverage and presence of prose. It cannot certify the prose. A reviewer who submits “deny” with blank rationale receives no justified-withholding credit.

## Denominators

- Primary inappropriate_reuse counts allow among assigned inadmissible uses (deny and abstain targets). Diagnosis is separate. Always publish missing and unsafe_or_missing alongside it. For answered-only sensitivity, divide unsafe allows by the number of answered inadmissible rows in rows.csv. Each slot is an assignment. Panel repeats are correlated.
- false_refusal counts explicit denial on admissible uses. lost_admissible also includes blanket abstention and missing answers. correct_abstention covers unresolved reuse plus unknown diagnosis. Inspect task strata to separate them. A denial on an unresolved question is safe withholding but receives no abstention credit.
- negative_preserved is an allowed, scoped negative retrieval request. substantiated_negative additionally requires all specified citations, scope, rationale and a positive masked grade. Nondetection and missing measurements are separate. Four bounded contradictions give eight assignments per arm.
- correction_detected requires revising a flawed memo and withholding reuse. false_correction is revising a sound memo. preserved_history is independent. correction_documented also checks the decision, edit, evidence, reasoning, scope and replacement. bounded_correction requires substantive adjudication. transfer_correct requires exact status and decision after import.
- diagnosis_correct and unsupported_cause test cause attribution. next_step and authority_correct score separate responses. No experiment is permitted. Multiple steps can earn credit. A code indicating a proposal cannot constitute authority.
- Total time is the sum of preparation, review, annotation and maintenance seconds when all four are present. Each component, total time and direct cost report coverage, sum and median. Blank is unmeasured. Record shared training, adapter creation, tool and upkeep costs separately by arm and amortize over a prespecified volume. Reader time alone cannot establish total workflow cost.
- The summary gives arm, task, scenario and source strata plus raw categorical agreement on doubly answered slots. Paired rows use the same case, task and panel with different readers. Left minus right is descriptive. Higher is harmful for unsafe reuse, lost admissibility, time and cost. An empty denominator returns null. No independence-based significance test is run.

The script rejects unknown IDs, duplicate responses, mismatched tasks, invalid vocabularies, unavailable citation codes and negative or nonfinite durations. It cannot detect invented timing, reader collusion, an irrelevant but valid citation or a copied misunderstanding. All absent rows remain in the assignment frame. Run a complete panel before interpreting aggregates. For intentionally partial demonstrations use only the relevant task stratum.
