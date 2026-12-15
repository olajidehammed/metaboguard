```
======================================================================
METABOGUARD — MILESTONE 08
======================================================================
PASS | Development fingerprint
PASS | Eight frozen models loaded
PASS | Development-only imputation means
PASS | Temporal protocol recorded
Protocol SHA256: 950154955b10452da786cd305fc20467ff2ebb1f9e58511a89f95718a4969ab0
PASS | Independent validation fingerprint
Validation participants: 2477
Validation events: 109
Complete-core participants: 2390
Complete-core events: 103

======================================================================
INDEPENDENT BASELINE PERFORMANCE
======================================================================
                     model  evaluation_n  events  weighted_observed_pct  weighted_predicted_pct  weighted_AUROC  weighted_average_precision  weighted_Brier  scaled_Brier  weighted_log_loss  calibration_intercept  calibration_slope  observed_expected_ratio
         M0_age_sex_shared          2390     103                3.68338                 4.19189         0.68561                     0.06619         0.03505       0.01202            0.15072               -0.13709            0.97261                  0.87869
      M0_age_sex_available          2390     103                3.68338                 4.17205         0.68485                     0.06614         0.03505       0.01203            0.15076               -0.13197            0.98096                  0.88287
     M1_age_sex_bmi_shared          2390     103                3.68338                 4.31603         0.79288                     0.12647         0.03422       0.03543            0.13836               -0.17642            0.98594                  0.85342
  M1_age_sex_bmi_available          2390     103                3.68338                 4.24233         0.79233                     0.12465         0.03413       0.03785            0.13833               -0.15606            1.02615                  0.86825
   M2_age_sex_waist_shared          2390     103                3.68338                 4.26575         0.79519                     0.14140         0.03379       0.04747            0.13712               -0.16360            0.99389                  0.86348
M2_age_sex_waist_available          2390     103                3.68338                 4.24880         0.79509                     0.14143         0.03378       0.04777            0.13710               -0.15902            0.99826                  0.86692
       M3_full_core_shared          2390     103                3.68338                 4.28666         0.79790                     0.13546         0.03392       0.04403            0.13711               -0.16918            0.99348                  0.85927
           M3_ridge_shared          2390     103                3.68338                 4.28366         0.79782                     0.13572         0.03391       0.04428            0.13710               -0.16828            0.99748                  0.85987
PASS | Complete-input policy equivalence
PASS | Temporal | Clean | Missingness 0%
PASS | Temporal | Clean | Missingness 30%
PASS | Temporal | Clean | Missingness 50%
PASS | Temporal | Higher_joint_random | Missingness 0%
PASS | Temporal | Higher_joint_random | Missingness 30%
PASS | Temporal | Higher_joint_random | Missingness 50%
PASS | Full fasting-sample design support
Strata: 15
Nested PSUs: 30
PASS | Bootstrap allocation implementation
Bootstrap 100/500
Bootstrap 200/500
Bootstrap 300/500
Bootstrap 400/500
Bootstrap 500/500

======================================================================
TEMPORAL NATURAL MISSINGNESS — 20% CAPACITY
======================================================================
             policy  predictions_n  weighted_coverage_pct   AUROC   Brier  event_capture_pct  testing_yield_pct  events_without_score_pct
Complete_input_only           2390               96.37656 0.79790 0.03392           54.15986           10.16610                    5.4391
    Mean_imputation           2477              100.00000 0.80252 0.03443           58.67674           11.01394                    0.0000
    Shared_fallback           2477              100.00000 0.80319 0.03430           57.94796           10.87714                    0.0000
   Guarded_fallback           2464               99.49288 0.80355 0.03445           58.67674           11.01394                    0.0000

======================================================================
TEMPORAL JOINT ROBUSTNESS — 20% CAPACITY
======================================================================
        error_state  missing_rate              policy  testing_capacity_pct  repetitions  weighted_coverage_pct  mean_AUROC  mean_Brier  mean_event_capture_pct  simulation_sd_event_capture  mean_testing_yield_pct  mean_events_without_score_pct  mean_actual_testing_pct
              Clean           0.0 Complete_input_only                  20.0            1              100.00000     0.79790     0.03392                56.64589                          NaN                10.43242                        0.00000                     20.0
              Clean           0.0    Guarded_fallback                  20.0            1              100.00000     0.79790     0.03392                56.64589                          NaN                10.43242                        0.00000                     20.0
              Clean           0.0     Mean_imputation                  20.0            1              100.00000     0.79790     0.03392                56.64589                          NaN                10.43242                        0.00000                     20.0
              Clean           0.0     Shared_fallback                  20.0            1              100.00000     0.79790     0.03392                56.64589                          NaN                10.43242                        0.00000                     20.0
              Clean           0.3 Complete_input_only                  20.0           20               69.96356     0.79720     0.03406                47.47585                      3.47420                 8.74359                       29.84427                     20.0
              Clean           0.3    Guarded_fallback                  20.0           20               89.94733     0.79700     0.03358                52.72565                      3.01459                 9.71044                       11.17751                     20.0
              Clean           0.3     Mean_imputation                  20.0           20              100.00000     0.78196     0.03412                53.07460                      2.46466                 9.77470                        0.00000                     20.0
              Clean           0.3     Shared_fallback                  20.0           20              100.00000     0.78961     0.03407                55.06142                      1.97361                10.14061                        0.00000                     20.0
              Clean           0.5 Complete_input_only                  20.0           20               50.12288     0.80023     0.03313                41.43161                      6.09236                 7.63042                       51.04047                     20.0
              Clean           0.5    Guarded_fallback                  20.0           20               83.18859     0.79811     0.03307                50.02717                      4.68470                 9.21346                       19.11994                     20.0
              Clean           0.5     Mean_imputation                  20.0           20              100.00000     0.76864     0.03421                50.04943                      4.26313                 9.21756                        0.00000                     20.0
              Clean           0.5     Shared_fallback                  20.0           20              100.00000     0.78076     0.03415                53.22823                      3.44334                 9.80300                        0.00000                     20.0
Higher_joint_random           0.0 Complete_input_only                  20.0           20              100.00000     0.79487     0.03401                56.06747                      1.95560                10.32590                        0.00000                     20.0
Higher_joint_random           0.0    Guarded_fallback                  20.0           20              100.00000     0.79487     0.03401                56.06747                      1.95560                10.32590                        0.00000                     20.0
Higher_joint_random           0.0     Mean_imputation                  20.0           20              100.00000     0.79487     0.03401                56.06747                      1.95560                10.32590                        0.00000                     20.0
Higher_joint_random           0.0     Shared_fallback                  20.0           20              100.00000     0.79487     0.03401                56.06747                      1.95560                10.32590                        0.00000                     20.0
Higher_joint_random           0.3 Complete_input_only                  20.0           20               69.96356     0.79414     0.03416                47.54872                      3.13418                 8.75701                       29.84427                     20.0
Higher_joint_random           0.3    Guarded_fallback                  20.0           20               89.94733     0.79468     0.03370                53.13934                      3.74028                 9.78663                       11.17751                     20.0
Higher_joint_random           0.3     Mean_imputation                  20.0           20              100.00000     0.78035     0.03418                53.15110                      3.41298                 9.78879                        0.00000                     20.0
Higher_joint_random           0.3     Shared_fallback                  20.0           20              100.00000     0.78747     0.03418                54.67699                      2.93491                10.06981                        0.00000                     20.0
Higher_joint_random           0.5 Complete_input_only                  20.0           20               50.12288     0.79859     0.03322                40.51657                      5.60587                 7.46190                       51.04047                     20.0
Higher_joint_random           0.5    Guarded_fallback                  20.0           20               83.18859     0.79641     0.03321                50.34781                      4.49798                 9.27251                       19.11994                     20.0
Higher_joint_random           0.5     Mean_imputation                  20.0           20              100.00000     0.76826     0.03425                51.08259                      4.38189                 9.40784                        0.00000                     20.0
Higher_joint_random           0.5     Shared_fallback                  20.0           20              100.00000     0.77935     0.03428                52.69451                      4.06141                 9.70470                        0.00000                     20.0

======================================================================
TEMPORAL PAIRED POLICY COMPARISONS
======================================================================
        error_state  missing_rate  testing_capacity_pct  fallback_vs_imputation_pp  fallback_vs_complete_pp  guarded_vs_unrestricted_pp
              Clean           0.0                  20.0                    0.00000                  0.00000                     0.00000
              Clean           0.3                  20.0                    1.98682                  7.58557                    -2.33577
              Clean           0.5                  20.0                    3.17880                 11.79662                    -3.20106
Higher_joint_random           0.0                  20.0                    0.00000                  0.00000                     0.00000
Higher_joint_random           0.3                  20.0                    1.52589                  7.12828                    -1.53765
Higher_joint_random           0.5                  20.0                    1.61192                 12.17794                    -2.34670

======================================================================
SYSTEMATIC WAIST ERROR — CALIBRATION
======================================================================
model  waist_error_cm  weighted_AUROC  weighted_Brier  calibration_intercept  calibration_slope
   M1            -6.0         0.79288         0.03422               -0.17642            0.98594
   M2            -6.0         0.79519         0.03369                0.13480            0.99389
   M3            -6.0         0.79790         0.03379                0.02235            0.99348
   M1             0.0         0.79288         0.03422               -0.17642            0.98594
   M2             0.0         0.79519         0.03379               -0.16360            0.99389
   M3             0.0         0.79790         0.03392               -0.16918            0.99348
   M1             6.0         0.79288         0.03422               -0.17642            0.98594
   M2             6.0         0.79519         0.03452               -0.46200            0.99389
   M3             6.0         0.79790         0.03429               -0.36070            0.99348

======================================================================
SURVEY-AWARE BOOTSTRAP INTERVALS
======================================================================
                    metric  estimate  bootstrap_se  lower_95  upper_95  valid_replicates
      fallback_capture_pct  52.69451       5.14568  43.95520  63.36909               500
    imputation_capture_pct  51.08259       4.87367  42.66239  61.09019               500
      complete_capture_pct  40.51657       1.79380  37.13289  44.28170               500
       guarded_capture_pct  50.34781       3.84654  43.19601  57.92631               500
 fallback_vs_imputation_pp   1.61192       1.46167  -0.54243   4.60175               500
   fallback_vs_complete_pp  12.17794       4.02436   4.89303  20.68984               500
guarded_vs_unrestricted_pp  -2.34670       1.65118  -5.56794   0.29709               500
         M3_weighted_AUROC   0.79790       0.02083   0.75934   0.84174               500
         M3_weighted_Brier   0.03392       0.00350   0.02709   0.04055               500
  M3_calibration_intercept  -0.16918       0.13383  -0.47037   0.05853               500
      M3_calibration_slope   0.99348       0.08093   0.85080   1.16573               500
M3_observed_expected_ratio   0.85927       0.10187   0.65404   1.05380               500

======================================================================
MEDICATION SENSITIVITY
======================================================================
             policy  target_n  target_events  weighted_coverage_pct  event_capture_pct
Complete_input_only      2476            109               96.37549           54.15986
    Mean_imputation      2476            109              100.00000           58.67674
    Shared_fallback      2476            109              100.00000           58.30818
   Guarded_fallback      2476            109               99.49273           58.67674

======================================================================
METABOGUARD — MILESTONE 08 VERDICT
======================================================================
PASS | Frozen development models
PASS | Evaluation protocol recorded
PASS | Independent temporal cohort
PASS | Baseline model validation
PASS | Natural missingness evaluation
PASS | Joint robustness experiments
PASS | Systematic calibration evaluation
PASS | Survey design verification
PASS | Paired policy comparisons
PASS | Survey-aware bootstrap evaluation
PASS | Medication sensitivity analysis
PASS | Source data and models unchanged

Validation participants: 2477
Validation positive outcomes: 109
Successful bootstrap replicates: 500
Failed bootstrap replicates: 0
Models refitted: NO
Predictions recalibrated: NO
Validation threshold optimization: NO
Participant-level data exported: NO

MILESTONE 08 COMPLETE
Audit directory: /content/metaboguard_milestone08

```