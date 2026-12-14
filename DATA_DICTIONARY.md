# Data dictionary

CSV files use UTF-8 with a header. Percentages end in _pct. CER and WER are
unweighted means of utterance-level error percentages and can exceed 100%.
Accuracy is 100 times correct divided by n. seed_sample_sd_pct is the sample
standard deviation across seed percentages. Blank reference fields indicate
no separate reference-state label in that source.

experiment: S01 main, B01 factorized, B02 classification, A01 gradient
ablation, NEW_TEXT text replacement, FIXED_VAD fixed codes, R01 reference test.
arm: method variant. new_ marks text replacement. fixed_lm and fixed_cc use
fixed VAD. a01_stop_wrong_grad blocks the contrasting branch's direct gradient.
training_seed or seed: training run. paired_seed: archived paired seed.
condition_id: generation condition. speaker and text_id: corpus and sentence
identifiers. record_id: hash-derived real-recording key. evaluator or encoder:
scoring system. target_emotion, emotion or target: intended label.
evaluator_target: mapped evaluator label. predicted: predicted class.
hit: correctness indicator. truncated: source truncation flag.
reference_state and reference_emotion: reference condition and reference label.
table: comparison group. source_arm: arm that triggered a flag.
flags and own_diagnostic_flags: archived diagnostics. asr_length: character count.
included_full and included_sensitivity: row inclusion indicators. A paired
counterpart can be excluded even if it has no flag. numeral_changed indicates
a substitution. mode combines full/sensitivity with original/normalized.
configuration_id: unique curve setting. lambda_value: contrastive weight.
step: update count. archived and recomputed CER refer to the same configuration.

## Files and columns

- 02_Emotion_Recognition/all_emotion_predictions.csv (33300 rows) — experiment, evaluator, arm, training_seed, condition_id, speaker, text_id, target_emotion, evaluator_target, predicted, hit, reference_state, reference_emotion, paired_seed, truncated
- 06_Reference_Emotion/reference_robustness_predictions.csv (7200 rows) — experiment, evaluator, arm, training_seed, condition_id, speaker, text_id, target_emotion, evaluator_target, predicted, hit, reference_state, reference_emotion, paired_seed, truncated
- 06_Reference_Emotion/reference_robustness.csv (6 rows) — arm, reference_state, n, correct, accuracy_pct
- 07_Evaluator_Validation/real_speech_predictions.csv (15780 rows) — record_id, evaluator, speaker, target, predicted, hit, truncated
- 07_Evaluator_Validation/real_speech_summary.csv (2 rows) — encoder, n, correct, accuracy_pct
- 02_Emotion_Recognition/overall_accuracy.csv (23 rows) — experiment, evaluator, arm, reference_state, n, correct, accuracy_pct, seed_mean_pct, seed_sample_sd_pct
- 02_Emotion_Recognition/multi_evaluator_results.csv (15 rows) — experiment, evaluator, arm, reference_state, n, correct, accuracy_pct, seed_mean_pct, seed_sample_sd_pct
- 02_Emotion_Recognition/accuracy_by_seed.csv (69 rows) — experiment, evaluator, arm, reference_state, training_seed, n, correct, accuracy_pct
- 02_Emotion_Recognition/accuracy_by_emotion.csv (111 rows) — experiment, evaluator, arm, reference_state, emotion, n, correct, accuracy_pct
- 02_Emotion_Recognition/accuracy_by_speaker.csv (460 rows) — experiment, evaluator, arm, reference_state, speaker, n, correct, accuracy_pct
- 03_Transcription_Evaluation/all_scored_records.csv (18000 rows) — table, arm, training_seed, condition_id, speaker, text_id, emotion, paired_seed, cer_pct, wer_pct, own_diagnostic_flags, included_full, included_sensitivity
- 03_Transcription_Evaluation/flagged_records.csv (8 rows) — table, source_arm, training_seed, condition_id, cer_pct, wer_pct, flags, asr_length
- 03_Transcription_Evaluation/summary.csv (12 rows) — table, arm, full_n, full_cer_pct, full_wer_pct, sensitivity_n, sensitivity_cer_pct, sensitivity_wer_pct
- 03_Transcription_Evaluation/by_seed.csv (36 rows) — table, arm, seed, full_n, full_cer_pct, full_wer_pct, sensitivity_n, sensitivity_cer_pct, sensitivity_wer_pct
- 04_Text_Replacement/normalization_all_records.csv (3000 rows) — arm, training_seed, condition_id, speaker, text_id, emotion, numeral_changed, included_sensitivity, original_cer_pct, original_wer_pct, normalized_cer_pct, normalized_wer_pct
- 04_Text_Replacement/normalization_summary.csv (8 rows) — mode, arm, n, cer_pct, wer_pct, numeral_changed_rows
- 04_Text_Replacement/normalization_by_seed.csv (24 rows) — mode, arm, training_seed, n, cer_pct, wer_pct, numeral_changed_rows
- 04_Text_Replacement/normalization_by_text.csv (40 rows) — mode, arm, text_id, n, cer_pct, wer_pct, numeral_changed_rows
- 05_Hyperparameter_Analysis/curve_configuration_mapping.csv (30 rows) — configuration_id, lambda_value, step, n, correct, accuracy_pct, archived_cer_pct, recomputed_cer_pct
- 05_Hyperparameter_Analysis/curve_scores.csv (6500 rows) — configuration_id, condition_id, predicted, target, hit, cer_pct, wer_pct
- 01_Experimental_Setup/training_splits.csv (3 rows) — training_seed, total, train, validation

