```
======================================================================
METABOGUARD — MILESTONE 02C
======================================================================
Python: 3.13.18
Pandas: 2.2.3
NumPy: 2.4.6
Pyreadstat: 1.3.8
SAS zero signature: 5.397605346934028e-79

======================================================================
INDEPENDENT SOURCE VERIFICATION
======================================================================

Processing P_DEMO...
PASS | P_DEMO | 15,560 rows | 2,033 zero corrections | WINDOWS-1252

Processing P_BMX...
PASS | P_BMX | 14,300 rows | 0 zero corrections | WINDOWS-1252

Processing P_DIQ...
PASS | P_DIQ | 14,986 rows | 960 zero corrections | WINDOWS-1252

Processing P_GLU...
PASS | P_GLU | 5,090 rows | 614 zero corrections | WINDOWS-1252

Processing DEMO_L...
PASS | DEMO_L | 11,933 rows | 3,383 zero corrections | WINDOWS-1252

Processing BMX_L...
PASS | BMX_L | 8,860 rows | 0 zero corrections | WINDOWS-1252

Processing DIQ_L...
PASS | DIQ_L | 11,744 rows | 0 zero corrections | WINDOWS-1252

Processing GLU_L...
PASS | GLU_L | 3,996 rows | 635 zero corrections | WINDOWS-1252

======================================================================
CDC FASTING WEIGHT VALIDATION
======================================================================
PASS | P_GLU | positive: 4476
PASS | P_GLU | zero: 614
PASS | P_GLU | missing_glucose: 346
PASS | P_GLU | glucose_min: 47.0
PASS | P_GLU | glucose_max: 524.0
PASS | P_GLU | negative_weights: 0
PASS | P_GLU | missing_weights: 0
PASS | P_GLU | positive_weight_missing_glucose: 0
Minimum positive weight: 4808.0699159801
Glucose available        False  True 
Positive fasting weight              
False                      346    268
True                         0   4476
PASS | GLU_L | positive: 3361
PASS | GLU_L | zero: 635
PASS | GLU_L | missing_glucose: 324
PASS | GLU_L | glucose_min: 59.0
PASS | GLU_L | glucose_max: 561.0
PASS | GLU_L | negative_weights: 0
PASS | GLU_L | missing_weights: 0
PASS | GLU_L | positive_weight_missing_glucose: 0
Minimum positive weight: 11459.183689380983
Glucose available        False  True 
Positive fasting weight              
False                      324    311
True                         0   3361

======================================================================
CORRECTED COHORT CONSTRUCTION
======================================================================
PASS | 2017-2020 | N = 3,080 | Events = 166
PASS | 2021-2023 | N = 2,477 | Events = 109

PASS | Cross-cycle participant overlap: 0

======================================================================
SOURCE_AUDIT
======================================================================
  file  rows  columns     encoding checksum_status  zero_corrections status
P_DEMO 15560       29 WINDOWS-1252           MATCH              2033   PASS
 P_BMX 14300       22 WINDOWS-1252           MATCH                 0   PASS
 P_DIQ 14986       28 WINDOWS-1252           MATCH               960   PASS
 P_GLU  5090        4 WINDOWS-1252           MATCH               614   PASS
DEMO_L 11933       27 WINDOWS-1252           MATCH              3383   PASS
 BMX_L  8860       22 WINDOWS-1252           MATCH                 0   PASS
 DIQ_L 11744        9 WINDOWS-1252           MATCH                 0   PASS
 GLU_L  3996        4 WINDOWS-1252           MATCH               635   PASS

======================================================================
ZERO_CORRECTIONS
======================================================================
  file variable  confirmed_zero_corrections
P_DEMO RIDAGEYR                         574
P_DEMO RIDAGEMN                          57
P_DEMO WTMECPRP                        1260
P_DEMO INDFMPIR                         142
 P_DIQ   DID250                          19
 P_DIQ   DID260                         300
 P_DIQ   DID341                         381
 P_DIQ   DID350                         260
 P_GLU WTSAFPRP                         614
DEMO_L RIDAGEYR                         189
DEMO_L RIDAGEMN                          17
DEMO_L RIDEXAGM                           4
DEMO_L WTMEC2YR                        3073
DEMO_L INDFMPIR                         100
 GLU_L WTSAF2YR                         635

======================================================================
WEIGHT_CHECKS
======================================================================
 file                           check  observed  expected status
P_GLU                        positive    4476.0      4476   PASS
P_GLU                            zero     614.0       614   PASS
P_GLU                 missing_glucose     346.0       346   PASS
P_GLU                     glucose_min      47.0        47   PASS
P_GLU                     glucose_max     524.0       524   PASS
P_GLU                negative_weights       0.0         0   PASS
P_GLU                 missing_weights       0.0         0   PASS
P_GLU positive_weight_missing_glucose       0.0         0   PASS
GLU_L                        positive    3361.0      3361   PASS
GLU_L                            zero     635.0       635   PASS
GLU_L                 missing_glucose     324.0       324   PASS
GLU_L                     glucose_min      59.0        59   PASS
GLU_L                     glucose_max     561.0       561   PASS
GLU_L                negative_weights       0.0         0   PASS
GLU_L                 missing_weights       0.0         0   PASS
GLU_L positive_weight_missing_glucose       0.0         0   PASS

======================================================================
CORRECTED_COHORT_FLOW
======================================================================
    cycle                            stage  before  excluded  remaining
2017-2020        Merged demographic sample   15560         0      15560
2017-2020                  Adults aged 20+   15560      6328       9232
2017-2020               Valid recorded sex    9232         0       9232
2017-2020          Positive fasting weight    9232      5431       3801
2017-2020            Valid fasting glucose    3801         0       3801
2017-2020            Known diabetes status    3801         2       3799
2017-2020   No reported diabetes diagnosis    3799       623       3176
2017-2020 No affirmative medication report    3176        51       3125
2017-2020            Pregnancy eligibility    3125        45       3080
2017-2020              Valid survey design    3080         0       3080
2021-2023        Merged demographic sample   11933         0      11933
2021-2023                  Adults aged 20+   11933      4124       7809
2021-2023               Valid recorded sex    7809         0       7809
2021-2023          Positive fasting weight    7809      4851       2958
2021-2023            Valid fasting glucose    2958         0       2958
2021-2023            Known diabetes status    2958         0       2958
2021-2023   No reported diabetes diagnosis    2958       409       2549
2021-2023 No affirmative medication report    2549        44       2505
2021-2023            Pregnancy eligibility    2505        28       2477
2021-2023              Valid survey design    2477         0       2477

======================================================================
CORRECTED_COHORT_SUMMARY
======================================================================
    cycle  eligible_n  positive_outcomes  negative_outcomes  unweighted_positive_pct  weighted_positive_pct  core_complete_n  core_complete_events  all_measurements_complete_n  borderline_history_n  kish_effective_n_weights_only  strata  nested_psus
2017-2020        3080                166               2914                   5.3896                 4.0519             2962                   158                         2957                    90                      1358.4065      24           49
2021-2023        2477                109               2368                   4.4005                 3.7541             2390                   103                         2373                    90                      1571.9572      15           30

======================================================================
PREVIOUS_VS_CORRECTED
======================================================================
    cycle  previous_n  corrected_n  removed_n  removed_positive_outcomes  added_n
2017-2020        3243         3080        163                         16        0
2021-2023        2676         2477        199                         17        0

======================================================================
MEDICATION_AUDIT
======================================================================
    cycle variable response    n
2017-2020   DIQ050  Missing 3176
2017-2020   DIQ070  Missing 2663
2017-2020   DIQ070      2.0  460
2017-2020   DIQ070      1.0   51
2017-2020   DIQ070      9.0    2
2017-2020   DIQ160      2.0 2658
2017-2020   DIQ160      1.0  398
2017-2020   DIQ160  Missing  115
2017-2020   DIQ160      9.0    5
2021-2023   DIQ050  Missing 2549
2021-2023   DIQ070  Missing 2073
2021-2023   DIQ070      2.0  431
2021-2023   DIQ070      1.0   44
2021-2023   DIQ070      9.0    1
2021-2023   DIQ160      2.0 2068
2021-2023   DIQ160      1.0  365
2021-2023   DIQ160  Missing  113
2021-2023   DIQ160      9.0    3

======================================================================
CORRECTED_MISSINGNESS
======================================================================
    cycle variable  missing_n  missing_pct
2017-2020    BMXWT         36       1.1688
2017-2020    BMXHT         38       1.2338
2017-2020   BMXBMI         42       1.3636
2017-2020 BMXWAIST        109       3.5390
2017-2020   BMXHIP        108       3.5065
2017-2020 INDFMPIR        402      13.0519
2021-2023    BMXWT         16       0.6459
2021-2023    BMXHT         11       0.4441
2021-2023   BMXBMI         18       0.7267
2021-2023 BMXWAIST         82       3.3105
2021-2023   BMXHIP         97       3.9160
2021-2023 INDFMPIR        306      12.3537

======================================================================
MISSINGNESS_PATTERNS
======================================================================
    cycle                   missing_measurements    n
2017-2020                                   None 2957
2017-2020                       BMXWAIST, BMXHIP   70
2017-2020 BMXWT, BMXHT, BMXBMI, BMXWAIST, BMXHIP   31
2017-2020                               BMXWAIST    6
2017-2020                          BMXHT, BMXBMI    5
2017-2020                                 BMXHIP    5
2017-2020                          BMXWT, BMXBMI    3
2017-2020        BMXHT, BMXBMI, BMXWAIST, BMXHIP    1
2017-2020        BMXWT, BMXBMI, BMXWAIST, BMXHIP    1
2017-2020                   BMXWT, BMXHT, BMXBMI    1
2021-2023                                   None 2373
2021-2023                       BMXWAIST, BMXHIP   67
2021-2023                                 BMXHIP   17
2021-2023 BMXWT, BMXHT, BMXBMI, BMXWAIST, BMXHIP    9
2021-2023                          BMXWT, BMXBMI    4
2021-2023        BMXWT, BMXBMI, BMXWAIST, BMXHIP    3
2021-2023                               BMXWAIST    2
2021-2023        BMXHT, BMXBMI, BMXWAIST, BMXHIP    1
2021-2023                          BMXHT, BMXBMI    1

======================================================================
METABOGUARD — FINAL VERIFICATION
======================================================================
PASS | All eight source files verified
PASS | Independent numerical comparison
PASS | SAS zero-decoding corrections
PASS | Official CDC fasting weight checks
PASS | Participant linkage integrity
PASS | Independent survey participants
PASS | Corrected provisional cohorts

Total confirmed zero corrections: 7625
Combined eligible participants: 5557
Combined positive outcomes: 275

Original datasets preserved.
No predictors imputed.
No models trained.

MILESTONE 02C COMPLETE
Audit directory: /content/metaboguard_milestone02c_v2

```