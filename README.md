# EmoBind | Objective evaluation data

Companion material for *EmoBind: A Contrastive Training Method Across Emotion Conditions for Autoregressive Text-to-Speech*.

This repository covers the automatic evaluations in Tables 2–6 and Figure 3.
Figure 2 and listening-test data are outside the scope of this release.

## Recompute the summaries

From the repository root, run the following command with Python 3.9 or later.
No additional packages are required.

```bash
python 09_Reproduction/reproduce_results.py
```

A successful run ends with `REPRODUCTION_COMPLETE`. The script checks
file integrity and recomputes aggregate metrics from the supplied scores.
It does not train models, synthesize speech or run speech recognizers.
Source audio, model weights and transcripts are excluded.
See [the data dictionary](DATA_DICTIONARY.md) for file and column definitions.

## Transcription sensitivity analysis

A record was flagged if CER or WER exceeded 100%, a letter appeared at
least 20 times consecutively, or a word appeared at least 10 times consecutively.
Within each table, a flag in any arm excluded that training seed and condition
across all arms from the sensitivity analysis only. The file
`03_Transcription_Evaluation/flagged_records.csv` lists the triggering records.
The per-record inclusion flags are provided for audit. Rechecking repetitions
would require the omitted transcripts.

## Analyses

- Table 2 compares Standard-LM, Factorized-CC, Emotion-Cls and EmoBind.
  Table 3 replaces the five texts. Table 4 blocks the direct gradient in
  the contrasting branch. Table 5 compares full and fixed VAD conditions.
  Some arms recur across tables. Do not pool these rows across tables.
- Emotion accuracy uses the full set of judgments by each automatic evaluator.
  The main evaluator is emotion2vec_plus_large. WavLM and wav2vec2 are
  additional evaluators. The validation folder covers real recordings.
- Full ASR estimates include all 1,500 observations per arm. The post hoc
  sensitivity analysis omits the same two seed-condition keys across arms
  within each table (1,498 retained). Flags concern transcription patterns
  or extreme error rates. They do not establish defective audio. Keep full
  and sensitivity estimates separate. The omitted keys can differ by table.
- Table 3 additionally compares original scores with scores after converting
  standalone 9 to nine. This post hoc analysis crosses normalization with
  inclusion status. Only the original full scores correspond to the full,
  unmodified ASR analysis. Use normalization_summary for the four modes.
- Reference comparisons (Table 6) use four non-neutral target emotions.
  The neutral-reference subset reuses main-test observations. Matched,
  neutral and conflicting references must be compared within this subset.
- The development curve uses one training seed. Five weights share step 0,
  so 30 plotted points represent 26 configurations, each with 250 conditions.
  The archived relative CER rule selected lambda 1 at step 300. Applying
  an absolute CER ceiling of 0.5% retrospectively and maximizing accuracy
  selects lambda 1 at step 500. The two selection rules are distinct.
- Training split counts describe the archived ESD split reconstruction.
  No utterance-level training membership or training corpus is included.

