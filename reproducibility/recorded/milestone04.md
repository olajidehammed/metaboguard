```
======================================================================
METABOGUARD — MILESTONE 04
======================================================================
PASS | Frozen development fingerprint
Development participants: 3080
Development events: 166

PASS | Shared comparison sample
Participants: 2962
Events: 158

======================================================================
INTERNAL CROSS-VALIDATION
======================================================================
PASS | Fold 01/24 | Held-out participants = 136
PASS | Fold 02/24 | Held-out participants = 112
PASS | Fold 03/24 | Held-out participants = 140
PASS | Fold 04/24 | Held-out participants = 123
PASS | Fold 05/24 | Held-out participants = 96
PASS | Fold 06/24 | Held-out participants = 107
PASS | Fold 07/24 | Held-out participants = 117
PASS | Fold 08/24 | Held-out participants = 213
PASS | Fold 09/24 | Held-out participants = 120
PASS | Fold 10/24 | Held-out participants = 135
PASS | Fold 11/24 | Held-out participants = 157
PASS | Fold 12/24 | Held-out participants = 65
PASS | Fold 13/24 | Held-out participants = 111
PASS | Fold 14/24 | Held-out participants = 104
PASS | Fold 15/24 | Held-out participants = 117
PASS | Fold 16/24 | Held-out participants = 134
PASS | Fold 17/24 | Held-out participants = 120
PASS | Fold 18/24 | Held-out participants = 112
PASS | Fold 19/24 | Held-out participants = 98
PASS | Fold 20/24 | Held-out participants = 135
PASS | Fold 21/24 | Held-out participants = 115
PASS | Fold 22/24 | Held-out participants = 138
PASS | Fold 23/24 | Held-out participants = 122
PASS | Fold 24/24 | Held-out participants = 135

======================================================================
POOLED OUT-OF-FOLD PERFORMANCE
======================================================================
                     model  evaluation_n  events  weighted_observed_pct  weighted_predicted_pct  weighted_AUROC  weighted_average_precision  weighted_Brier  scaled_Brier  weighted_log_loss  calibration_intercept  calibration_slope  observed_expected_ratio
           NULL_prevalence          2962     158                4.04352                 4.04776         0.36845                     0.02974         0.03883      -0.00077            0.16971               -0.00109          -21.69902                  0.99895
         M0_age_sex_shared          2962     158                4.04352                 4.05118         0.67179                     0.06796         0.03836       0.01130            0.16269               -0.00201            0.90573                  0.99811
      M0_age_sex_available          2962     158                4.04352                 4.03501         0.67139                     0.06782         0.03836       0.01144            0.16266                0.00223            0.91902                  1.00211
     M1_age_sex_bmi_shared          2962     158                4.04352                 4.05997         0.77227                     0.12903         0.03729       0.03900            0.15021               -0.00451            0.94890                  0.99595
  M1_age_sex_bmi_available          2962     158                4.04352                 3.99599         0.77089                     0.12938         0.03722       0.04083            0.15018                0.01303            0.99007                  1.01190
   M2_age_sex_waist_shared          2962     158                4.04352                 4.06568         0.77388                     0.12644         0.03725       0.03987            0.14992               -0.00605            0.94166                  0.99455
M2_age_sex_waist_available          2962     158                4.04352                 4.05053         0.77370                     0.12864         0.03724       0.04010            0.14991               -0.00191            0.94570                  0.99827
       M3_full_core_shared          2962     158                4.04352                 4.06515         0.77428                     0.12935         0.03728       0.03911            0.14994               -0.00592            0.93570                  0.99468
           M3_ridge_shared          2962     158                4.04352                 4.06487         0.77443                     0.12987         0.03727       0.03947            0.14989               -0.00584            0.94018                  0.99475

======================================================================
INTERNAL_PERFORMANCE
======================================================================
                     model  evaluation_n  events  weighted_observed_pct  weighted_predicted_pct  weighted_AUROC  weighted_average_precision  weighted_Brier  scaled_Brier  weighted_log_loss  calibration_intercept  calibration_slope  observed_expected_ratio
           NULL_prevalence          2962     158                4.04352                 4.04776         0.36845                     0.02974         0.03883      -0.00077            0.16971               -0.00109          -21.69902                  0.99895
         M0_age_sex_shared          2962     158                4.04352                 4.05118         0.67179                     0.06796         0.03836       0.01130            0.16269               -0.00201            0.90573                  0.99811
      M0_age_sex_available          2962     158                4.04352                 4.03501         0.67139                     0.06782         0.03836       0.01144            0.16266                0.00223            0.91902                  1.00211
     M1_age_sex_bmi_shared          2962     158                4.04352                 4.05997         0.77227                     0.12903         0.03729       0.03900            0.15021               -0.00451            0.94890                  0.99595
  M1_age_sex_bmi_available          2962     158                4.04352                 3.99599         0.77089                     0.12938         0.03722       0.04083            0.15018                0.01303            0.99007                  1.01190
   M2_age_sex_waist_shared          2962     158                4.04352                 4.06568         0.77388                     0.12644         0.03725       0.03987            0.14992               -0.00605            0.94166                  0.99455
M2_age_sex_waist_available          2962     158                4.04352                 4.05053         0.77370                     0.12864         0.03724       0.04010            0.14991               -0.00191            0.94570                  0.99827
       M3_full_core_shared          2962     158                4.04352                 4.06515         0.77428                     0.12935         0.03728       0.03911            0.14994               -0.00592            0.93570                  0.99468
           M3_ridge_shared          2962     158                4.04352                 4.06487         0.77443                     0.12987         0.03727       0.03947            0.14989               -0.00584            0.94018                  0.99475

======================================================================
MODEL_COEFFICIENTS
======================================================================
                     model parameter  coefficient  exp_coefficient
         M0_age_sex_shared Intercept     -3.12807          0.04380
         M0_age_sex_shared  RIDAGEYR      0.38960          1.47639
         M0_age_sex_shared  RIAGENDR     -0.20619          0.81368
      M0_age_sex_available Intercept     -3.14778          0.04295
      M0_age_sex_available  RIDAGEYR      0.38521          1.46992
      M0_age_sex_available  RIAGENDR     -0.16905          0.84447
     M1_age_sex_bmi_shared Intercept     -3.72296          0.02416
     M1_age_sex_bmi_shared  RIDAGEYR      0.47134          1.60214
     M1_age_sex_bmi_shared  RIAGENDR     -0.47778          0.62016
     M1_age_sex_bmi_shared    BMXBMI      0.53041          1.69963
  M1_age_sex_bmi_available Intercept     -3.70349          0.02464
  M1_age_sex_bmi_available  RIDAGEYR      0.46685          1.59497
  M1_age_sex_bmi_available  RIAGENDR     -0.43303          0.64854
  M1_age_sex_bmi_available    BMXBMI      0.49904          1.64713
   M2_age_sex_waist_shared Intercept     -3.97282          0.01882
   M2_age_sex_waist_shared  RIDAGEYR      0.40423          1.49815
   M2_age_sex_waist_shared  RIAGENDR     -0.11920          0.88763
   M2_age_sex_waist_shared  BMXWAIST      0.49734          1.64434
M2_age_sex_waist_available Intercept     -3.97460          0.01879
M2_age_sex_waist_available  RIDAGEYR      0.40318          1.49657
M2_age_sex_waist_available  RIAGENDR     -0.11173          0.89428
M2_age_sex_waist_available  BMXWAIST      0.49498          1.64047
       M3_full_core_shared Intercept     -3.90484          0.02014
       M3_full_core_shared  RIDAGEYR      0.43298          1.54185
       M3_full_core_shared  RIAGENDR     -0.25787          0.77269
       M3_full_core_shared    BMXBMI      0.20818          1.23144
       M3_full_core_shared  BMXWAIST      0.31920          1.37603
           M3_ridge_shared Intercept     -3.90664          0.02011
           M3_ridge_shared  RIDAGEYR      0.43041          1.53789
           M3_ridge_shared  RIAGENDR     -0.24557          0.78226
           M3_ridge_shared    BMXBMI      0.20404          1.22635
           M3_ridge_shared  BMXWAIST      0.32145          1.37912

======================================================================
TRAINING_AUDIT
======================================================================
                     model  training_n  training_events training_strategy         estimator
         M0_age_sex_shared        2962              158            shared weighted_logistic
      M0_age_sex_available        3080              166         available weighted_logistic
     M1_age_sex_bmi_shared        2962              158            shared weighted_logistic
  M1_age_sex_bmi_available        3038              164         available weighted_logistic
   M2_age_sex_waist_shared        2962              158            shared weighted_logistic
M2_age_sex_waist_available        2971              158         available weighted_logistic
       M3_full_core_shared        2962              158            shared weighted_logistic
           M3_ridge_shared        2962              158            shared    ridge_logistic

======================================================================
PREDICTION_REPRODUCIBILITY
======================================================================
                     model  predictions_checked  maximum_absolute_difference status
         M0_age_sex_shared                 3080                          0.0   PASS
      M0_age_sex_available                 3080                          0.0   PASS
     M1_age_sex_bmi_shared                 3038                          0.0   PASS
  M1_age_sex_bmi_available                 3038                          0.0   PASS
   M2_age_sex_waist_shared                 2971                          0.0   PASS
M2_age_sex_waist_available                 2971                          0.0   PASS
       M3_full_core_shared                 2962                          0.0   PASS
           M3_ridge_shared                 2962                          0.0   PASS

======================================================================
METABOGUARD — MILESTONE 04 VERDICT
======================================================================
PASS | Development cohort fingerprint
PASS | Prespecified baseline feature sets
PASS | Weighted logistic model fitting
PASS | Fixed ridge comparator
PASS | Survey-stratum separation
PASS | Complete out-of-fold predictions
PASS | Identical evaluation population
PASS | Model serialization and reproduction

Model variants: 8
Cross-validation folds: 24
OOF evaluation sample: 2962
OOF positive outcomes: 158

No temporal validation fitting performed.
No clinical decision thresholds selected.
No participant-level predictions exported.

MILESTONE 04 COMPLETE
Audit directory: /content/metaboguard_milestone04

```