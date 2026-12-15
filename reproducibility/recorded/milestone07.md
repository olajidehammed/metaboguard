```
======================================================================
METABOGUARD — MILESTONE 07
======================================================================
PASS | Development cohort fingerprint
PASS | Shared evaluation population
PASS | Testing budget mathematics
PASS | Tie-aware allocation
PASS | Abstentions cannot receive scores
PASS | Original baseline reproduced
PASS | Clean | Missingness 0% | 1 repetitions
PASS | Clean | Missingness 30% | 20 repetitions
PASS | Clean | Missingness 50% | 20 repetitions
PASS | Higher_joint_random | Missingness 0% | 20 repetitions
PASS | Higher_joint_random | Missingness 30% | 20 repetitions
PASS | Higher_joint_random | Missingness 50% | 20 repetitions
PASS | Natural missingness policies

======================================================================
JOINT ROBUSTNESS SUMMARY
======================================================================
        error_state  missing_rate              policy  repetitions  mean_weighted_coverage_pct  mean_event_coverage_pct  mean_AUROC  simulation_sd_AUROC  mean_average_precision  mean_Brier  mean_log_loss
              Clean           0.0 Complete_input_only            1                   100.00000                100.00000     0.77428                  NaN                 0.12935     0.03728        0.14994
              Clean           0.0    Guarded_fallback            1                   100.00000                100.00000     0.77428                  NaN                 0.12935     0.03728        0.14994
              Clean           0.0     Mean_imputation            1                   100.00000                100.00000     0.77428                  NaN                 0.12935     0.03728        0.14994
              Clean           0.0     Shared_fallback            1                   100.00000                100.00000     0.77428                  NaN                 0.12935     0.03728        0.14994
              Clean           0.3 Complete_input_only           20                    69.76352                 72.47778     0.77448              0.01325                 0.13957     0.03857        0.15404
              Clean           0.3    Guarded_fallback           20                    89.91065                 90.13315     0.77310              0.00694                 0.13055     0.03737        0.15034
              Clean           0.3     Mean_imputation           20                   100.00000                100.00000     0.76036              0.00857                 0.12587     0.03742        0.15204
              Clean           0.3     Shared_fallback           20                   100.00000                100.00000     0.76417              0.00630                 0.12565     0.03740        0.15134
              Clean           0.5 Complete_input_only           20                    49.87484                 51.48752     0.78208              0.01718                 0.14760     0.03830        0.15236
              Clean           0.5    Guarded_fallback           20                    83.32571                 83.50347     0.77411              0.00748                 0.13081     0.03738        0.15026
              Clean           0.5     Mean_imputation           20                   100.00000                100.00000     0.75001              0.00731                 0.12118     0.03757        0.15369
              Clean           0.5     Shared_fallback           20                   100.00000                100.00000     0.75792              0.00622                 0.12219     0.03750        0.15227
Higher_joint_random           0.0 Complete_input_only           20                   100.00000                100.00000     0.76980              0.00607                 0.12532     0.03744        0.15082
Higher_joint_random           0.0    Guarded_fallback           20                   100.00000                100.00000     0.76980              0.00607                 0.12532     0.03744        0.15082
Higher_joint_random           0.0     Mean_imputation           20                   100.00000                100.00000     0.76980              0.00607                 0.12532     0.03744        0.15082
Higher_joint_random           0.0     Shared_fallback           20                   100.00000                100.00000     0.76980              0.00607                 0.12532     0.03744        0.15082
Higher_joint_random           0.3 Complete_input_only           20                    69.76352                 72.47778     0.77006              0.01624                 0.13546     0.03872        0.15487
Higher_joint_random           0.3    Guarded_fallback           20                    89.91065                 90.13315     0.76804              0.01239                 0.12541     0.03758        0.15141
Higher_joint_random           0.3     Mean_imputation           20                   100.00000                100.00000     0.75662              0.01269                 0.12224     0.03755        0.15272
Higher_joint_random           0.3     Shared_fallback           20                   100.00000                100.00000     0.75954              0.01152                 0.12088     0.03759        0.15229
Higher_joint_random           0.5 Complete_input_only           20                    49.87484                 51.48752     0.77674              0.01861                 0.14250     0.03847        0.15332
Higher_joint_random           0.5    Guarded_fallback           20                    83.32571                 83.50347     0.76883              0.01009                 0.12524     0.03762        0.15143
Higher_joint_random           0.5     Mean_imputation           20                   100.00000                100.00000     0.74663              0.00984                 0.11728     0.03767        0.15428
Higher_joint_random           0.5     Shared_fallback           20                   100.00000                100.00000     0.75344              0.00968                 0.11732     0.03770        0.15324

======================================================================
PRIMARY TESTING CAPACITY — 20%
======================================================================
        error_state  missing_rate              policy  testing_capacity_pct  repetitions  mean_actual_testing_pct  mean_budget_utilization_pct  mean_event_capture_pct  simulation_sd_event_capture  mean_testing_yield_pct  mean_events_without_score_pct  mean_events_not_selected_pct  mean_tests_per_positive_outcome
              Clean           0.0 Complete_input_only                  20.0            1                     20.0                        100.0                53.59838                          NaN                10.83631                        0.00000                      46.40162                          9.22824
              Clean           0.0    Guarded_fallback                  20.0            1                     20.0                        100.0                53.59838                          NaN                10.83631                        0.00000                      46.40162                          9.22824
              Clean           0.0     Mean_imputation                  20.0            1                     20.0                        100.0                53.59838                          NaN                10.83631                        0.00000                      46.40162                          9.22824
              Clean           0.0     Shared_fallback                  20.0            1                     20.0                        100.0                53.59838                          NaN                10.83631                        0.00000                      46.40162                          9.22824
              Clean           0.3 Complete_input_only                  20.0           20                     20.0                        100.0                45.99231                      5.03154                 9.29854                       27.52222                      54.00769                         10.88369
              Clean           0.3    Guarded_fallback                  20.0           20                     20.0                        100.0                50.72692                      3.06812                10.25577                        9.86685                      49.27308                          9.78662
              Clean           0.3     Mean_imputation                  20.0           20                     20.0                        100.0                50.20409                      2.47125                10.15006                        0.00000                      49.79591                          9.87565
              Clean           0.3     Shared_fallback                  20.0           20                     20.0                        100.0                51.68851                      2.33854                10.45018                        0.00000                      48.31149                          9.58806
              Clean           0.5 Complete_input_only                  20.0           20                     20.0                        100.0                39.54378                      5.24435                 7.99480                       48.51248                      60.45622                         12.71079
              Clean           0.5    Guarded_fallback                  20.0           20                     20.0                        100.0                48.39330                      2.95982                 9.78396                       16.49653                      51.60670                         10.25976
              Clean           0.5     Mean_imputation                  20.0           20                     20.0                        100.0                48.59205                      1.47115                 9.82415                        0.00000                      51.40795                         10.18825
              Clean           0.5     Shared_fallback                  20.0           20                     20.0                        100.0                51.20865                      2.24038                10.35316                        0.00000                      48.79135                          9.67688
Higher_joint_random           0.0 Complete_input_only                  20.0           20                     20.0                        100.0                53.21267                      1.53947                10.75832                        0.00000                      46.78733                          9.30237
Higher_joint_random           0.0    Guarded_fallback                  20.0           20                     20.0                        100.0                53.21267                      1.53947                10.75832                        0.00000                      46.78733                          9.30237
Higher_joint_random           0.0     Mean_imputation                  20.0           20                     20.0                        100.0                53.21267                      1.53947                10.75832                        0.00000                      46.78733                          9.30237
Higher_joint_random           0.0     Shared_fallback                  20.0           20                     20.0                        100.0                53.21267                      1.53947                10.75832                        0.00000                      46.78733                          9.30237
Higher_joint_random           0.3 Complete_input_only                  20.0           20                     20.0                        100.0                46.11055                      5.36569                 9.32245                       27.52222                      53.88945                         10.86336
Higher_joint_random           0.3    Guarded_fallback                  20.0           20                     20.0                        100.0                50.51346                      3.37088                10.21261                        9.86685                      49.48654                          9.83575
Higher_joint_random           0.3     Mean_imputation                  20.0           20                     20.0                        100.0                50.26345                      2.97980                10.16206                        0.00000                      49.73655                          9.87464
Higher_joint_random           0.3     Shared_fallback                  20.0           20                     20.0                        100.0                51.24111                      2.90688                10.35972                        0.00000                      48.75889                          9.68195
Higher_joint_random           0.5 Complete_input_only                  20.0           20                     20.0                        100.0                39.42132                      5.19769                 7.97005                       48.51248                      60.57868                         12.75487
Higher_joint_random           0.5    Guarded_fallback                  20.0           20                     20.0                        100.0                49.07718                      3.28278                 9.92223                       16.49653                      50.92282                         10.12237
Higher_joint_random           0.5     Mean_imputation                  20.0           20                     20.0                        100.0                48.10038                      2.32504                 9.72474                        0.00000                      51.89962                         10.30670
Higher_joint_random           0.5     Shared_fallback                  20.0           20                     20.0                        100.0                50.10174                      2.36181                10.12937                        0.00000                      49.89826                          9.89359

======================================================================
PAIRED POLICY COMPARISONS — 20% CAPACITY
======================================================================
        error_state  missing_rate  testing_capacity_pct  mean_fallback_vs_imputation_pp  sd_fallback_vs_imputation_pp  mean_guarded_vs_unrestricted_pp  mean_fallback_vs_complete_only_pp
              Clean           0.0                  20.0                         0.00000                           NaN                          0.00000                            0.00000
              Clean           0.3                  20.0                         1.48442                       1.62756                         -0.96159                            5.69621
              Clean           0.5                  20.0                         2.61660                       2.09858                         -2.81534                           11.66487
Higher_joint_random           0.0                  20.0                         0.00000                       0.00000                          0.00000                            0.00000
Higher_joint_random           0.3                  20.0                         0.97766                       2.10650                         -0.72765                            5.13056
Higher_joint_random           0.5                  20.0                         2.00136                       2.42276                         -1.02456                           10.68042

======================================================================
NATURAL MISSINGNESS — 20% CAPACITY
======================================================================
             policy  predictions_n  weighted_coverage_pct   AUROC   Brier  actual_testing_pct  event_capture_pct  testing_yield_pct  events_without_score_pct
Complete_input_only           2962               97.41373 0.77428 0.03728                20.0           53.28554           10.79545                   2.78836
    Mean_imputation           3080              100.00000 0.77245 0.03739                20.0           53.03021           10.74372                   0.00000
    Shared_fallback           3080              100.00000 0.77266 0.03766                20.0           53.65549           10.87040                   0.00000
   Guarded_fallback           3047               99.40416 0.77444 0.03758                20.0           53.82197           10.90413                   0.74421

======================================================================
METABOGUARD — MILESTONE 07 VERDICT
======================================================================
PASS | Development fingerprint
PASS | Original baseline reproduction
PASS | Identical simulated conditions
PASS | Coherent measurement perturbation
PASS | Four screening policies
PASS | Guarded fallback routing
PASS | Weighted capacity allocation
PASS | Paired policy comparisons
PASS | Natural missingness evaluation
PASS | Source data unchanged

Simulation scenarios: 101
Prediction policy evaluations: 404
Testing capacity evaluations: 1212
Models refitted: NO
Temporal validation accessed: NO
Clinical thresholds selected: NO
Participant-level data exported: NO

MILESTONE 07 COMPLETE
Audit directory: /content/metaboguard_milestone07

```