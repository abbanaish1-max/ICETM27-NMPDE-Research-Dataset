# Dataset file inventory

This inventory is generated from the contents of this deposit. Row counts exclude CSV header rows.

| Path | Size (bytes) | Contents |
|---|---:|---|
| `.zenodo.json` | 3434 | JSON supporting evidence/metadata |
| `CITATION.cff` | 2146 | CFF file |
| `README.md` | 7190 | MD file |
| `requirements.txt` | 43 | TXT file |
| `code/recompute_seed_metrics_and_figures.py` | 5714 | Python source code |
| `code/reproduce_icetm27_sensitivity.py` | 2592 | Python source code |
| `data/auxiliary/ai_results_0p5pct.csv` | 3667 | CSV; 30 data rows; fields: regime, noise, seed, median_error, mean_error, p90, fit_error_median, fit_error_mean, n_iter |
| `data/auxiliary/ai_results_0p5pct_exact_forward.csv` | 2380 | CSV; 30 data rows; fields: regime, noise, seed, median_error, mean_error, p90, n_iter |
| `data/auxiliary/ai_results_1pct.csv` | 3630 | CSV; 30 data rows; fields: regime, noise, seed, median_error, mean_error, p90, fit_error_median, fit_error_mean, n_iter |
| `data/auxiliary/ai_results_1pct_exact_forward.csv` | 2345 | CSV; 30 data rows; fields: regime, noise, seed, median_error, mean_error, p90, n_iter |
| `data/auxiliary/metrics_rank_deficient_05.csv` | 1427 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/auxiliary/metrics_rank_deficient_10.csv` | 1411 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/auxiliary/metrics_strong_05.csv` | 1351 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/auxiliary/metrics_strong_10.csv` | 1341 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/auxiliary/metrics_weak_05.csv` | 1328 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/auxiliary/metrics_weak_10.csv` | 1320 | CSV; 10 data rows; fields: regime, noise, seed, rmse_scaled, pmse_scaled, mean_l2, median_l2, p90_l2, n_iter, prediction_pmse, prediction_rmse, R2 |
| `data/derived/ICETM27_NMPDE_Paired_Seed_Statistics_Recomputed.csv` | 1037 | CSV; 6 data rows; fields: noise, contrast, n_paired_seeds, mean_delta_RMSE_theta, sd_paired_difference, ci95_low, ci95_high, paired_t_p_two_sided, wilcoxon_p_two_sided_exact, all_differences_same_sign, wilcoxon_p_holm_6_contrasts |
| `data/derived/ICETM27_NMPDE_Paired_Statistics_Archive_Validation_v2.3.csv` | 385 | CSV; 6 data rows; fields: noise, contrast, mean_delta_match, ci_low_match, ci_high_match, wilcoxon_match, holm_match |
| `data/derived/ICETM27_NMPDE_Seed_Level_Recomputed_Summary.csv` | 1622 | CSV; 6 data rows; fields: noise, regime, n_seeds, source_file, RMSE_theta_mean, RMSE_theta_sd, PMSE_theta_mean, PMSE_theta_sd, RMSE_y_mean, RMSE_y_sd, PMSE_y_mean, PMSE_y_sd, R2_mean, R2_sd, median_L2_mean, median_L2_sd |
| `data/derived/ICETM27_Paired_Seed_Statistics_Archived.csv` | 827 | CSV; 6 data rows; fields: noise, contrast, mean_delta_rmse, ci95_low, ci95_high, wilcoxon_p_two_sided, n_paired_seeds, all_differences_same_sign, holm_p |
| `data/observation_design/ICETM27_Observation_Design_Schedule.csv` | 1029 | CSV; 36 data rows; fields: design, observation_index, mode_k, time_t |
| `data/observation_design/Table3_Nominal_Sensitivity_Summary.csv` | 290 | CSV; 3 data rows; fields: regime, numerical_rank, sigma1, sigma2, sigma3, sigma4, effective_condition_number, observations, relative_rank_threshold |
| `data/observation_design/claim_evidence_matrix.csv` | 1471 | CSV; 12 data rows; fields: ID, Claim, Status |
| `data/observation_design/final_evidence_summary.json` | 3976 | JSON supporting evidence/metadata |
| `data/observation_design/nominal_design_summary.csv` | 420 | CSV; 3 data rows; fields: regime, rank, sigma1, sigma2, sigma3, sigma4, condition_number, n_observations |
| `data/seed_level_metrics/fit_all_rank_deficient_05.csv` | 1533 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `data/seed_level_metrics/fit_all_rank_deficient_10.csv` | 1515 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `data/seed_level_metrics/fit_all_strong_05.csv` | 1460 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `data/seed_level_metrics/fit_all_strong_10.csv` | 1446 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `data/seed_level_metrics/fit_all_weak_05.csv` | 1435 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `data/seed_level_metrics/fit_all_weak_10.csv` | 1423 | CSV; 10 data rows; fields: regime, noise, seed, param_RMSE_scaled, param_PMSE_scaled, prediction_PMSE, prediction_RMSE, R2, median_l2 |
| `docs/ICETM27_NMPDE_Supplementary_Table_S1_Observation_Schedules.docx` | 38432 | Editable Microsoft Word supplementary table |
| `figures/Figure3_Parameter_Recovery_RMSE_From_Seed_Files.png` | 113210 | Figure image |
| `figures/Figure4_Prediction_Identification_Gap_From_Seed_Files.png` | 130708 | Figure image |


## Licence files

- `LICENSE` — CC BY 4.0 notice for research data, derived tables, figures, documentation, and supplementary materials.
- `code/LICENSE` — MIT License for original source code in `code/`.
