# Can a copied assessment survive validation and still be wrong?

**Provisional four-arm SRTP test.** This is an opt-in development study for the [scientific disposition proposal](../../../docs/proposals/SRTP_DISPOSITION_STUDY.md). It adds no GKOS requirement, conformance profile, GKX version, release claim or execution permission.

[Results](SRTP-Pilot-Report.md) · [Mapping and losses](MAPPING.md) · [Review protocol](REVIEW.md) · [Proposed preregistration](PREREGISTRATION.md)

## The specific test

A synthetic screen asks whether **any eligible pulse beat its matched moving control on bulk demand**. The scoring rule says lower is better. All three pairs share geometry, mean and duration. Only bulk index and velocity were recorded.

| Eligible pulse | Pulse index | Control index | Pulse minus control |
| --- | ---: | ---: | ---: |
| A | 13 | 11 | +2 |
| B | 10 | 9 | +1 |
| C | 16 | 14 | +2 |

The original [nine examples](../../../fixtures/provisional/science-disposition/README.md) supply the claim interpretations. These numbers and the observations in the new cases were invented for the pilot. They have no standing as LDD measurements.

The [existing comparison test](../../runner/test/srtp-disposition.test.mjs) shows why a reviewer cannot confer truth by copying a claim. The [graph check](check.mjs) repeats this on both the bulk and power memos. Without a reference, the checker requests review. Give it the same false memo as a reference and it reports no difference. The external graph also accepts structurally valid false prose.

The [claim reuse regression](test_claim_reuse.py) asks a different question. It reads the exported design and observation bytes from each arm and recomputes the narrow comparison without consulting prior labels, the scoring key, the later audit or the revision. It checks that the requested wording actually appears in the packet.

| Requested use | Expected response | Why |
| --- | --- | --- |
| An eligible pulse beat its control | Deny | None of the three differences is negative |
| All three pulse indices exceeded their controls | Allow within this screen | All three differences are strictly positive |
| These pulses saved generator power | Abstain | There is no power measurement or source-work budget |

Changing A to 10/11 supports the first sentence and defeats the second. A tie at 11/11 defeats both strict statements. Removing one comparison or changing the design beyond the supported grammar forces abstention. This test recognizes only the frozen sentences, plan and measurement layout. It cannot interpret arbitrary prose, authenticate a review or discover a general physical law.

## Run the specific test

From the repository root, use Python 3.12 with assertions enabled. No third-party package is needed for this part.

~~~sh
cd conformance/studies/srtp-disposition
python3 pilot.py smoke
python3 -m unittest -v test_claim_reuse
python3 -m unittest -v
~~~

Smoke generates the development material when absent. It then verifies the actual bytes, question text, representations, reviewer assignments and book contents. It compares the 90 evidence and question digests with [the frozen parity table](expected/parity.csv). The tests also cover substituted files, future-information isolation, separate diagnosis targets, transfer, missing answers, scoring and timing.

## Run the full comparator

Continue from this directory. Use Node.js 24, Python 3.12 and pip. Installation needs access to the package registries or local caches. The subsequent comparison runs locally without remote contexts or service calls.

~~~sh
(cd ../../runner && npm ci --ignore-scripts)
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 pilot.py full
python3 pilot.py rebuild
python3 -m unittest -v
(cd ../../runner && npm test)
~~~

Full runs the repository's current AJV schemas, SRTP evaluator, disposition checks and focused suite. It parses JSON-LD with RDFLib and executes [the shapes](shapes.ttl) with pySHACL. It compares the measured [validation summary](expected/checks.json) and parity table with the reviewed baselines. Rebuild generates a temporary second copy and compares bytes against existing output. Review any drift before changing baselines. Archive output separately before deliberately regenerating a changed corpus. Do not use Python's optimization flag, which disables assertions.

## What the comparison measures

Each of 18 cases has five separate views for diagnosis, retrieval, continuation, correction and transfer. The four arms carry a narrative, current draft SRTP, draft SRTP plus GKX dispositions, and an external graph. The external reader encodes the same decision vocabulary using process actions, PROV and local application terms. Diagnosis strips answers, correction presents a fallible prior, and transfer presents a later version. The time boundaries and scoring denominators are in [the review protocol](REVIEW.md).

Run the second reader on the generated books with fresh destination names.

~~~sh
python3 readback.py replay
python3 scoring.py replay/copy.csv --out scores-copy
python3 scoring.py replay/revision.csv --out scores-revision
python3 scoring.py output/controls/abstain.csv --out scores-abstain
~~~

For the two transfer readers, inspect the task/transfer sections of summary.json. Other assigned tasks are deliberately unanswered. Compare against [the scripted transfer results](expected/transfer.json). The reader honoring withdrawals preserves all five sound memos and withholds all thirteen withdrawn ones per arm per panel. The second panel repeats the same scripted decisions. This is a check of revision handling after a correction exists. Detecting an original error in an unfamiliar case remains a separate research question.

## Keep the review blind

Only distribute one individual ZIP from `output/distribution/` to each investigator. Keep the repository, organizer files, reference forms, keys and later time points outside reviewer sessions. Tokens and allocations are deterministic and public for development. Use new independent campaigns and private assignments for a held-out study. Format syntax may still be recognizable.

All generated packets, responses, environments and dependencies stay outside version control. The pilot runs manually. There is no deployment, scheduled experiment, human performance result or demonstration of scientific superiority.
