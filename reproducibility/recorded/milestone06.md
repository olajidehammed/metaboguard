```
======================================================================
METABOGUARD — MILESTONE 06
======================================================================
PASS | Frozen development fingerprint
Participants: 2962
Positive outcomes: 158
PASS | All four clean baselines reproduced
PASS | Zero-error input preserved
PASS | BMI consistency checks
PASS | Systematic | Lower | Weight | Undermeasurement
PASS | Systematic | Lower | Weight | Overmeasurement
PASS | Systematic | Lower | Height | Undermeasurement
PASS | Systematic | Lower | Height | Overmeasurement
PASS | Systematic | Lower | Waist | Undermeasurement
PASS | Systematic | Lower | Waist | Overmeasurement
PASS | Systematic | Lower | Joint | Undermeasurement
PASS | Systematic | Lower | Joint | Overmeasurement
PASS | Systematic | Higher | Weight | Undermeasurement
PASS | Systematic | Higher | Weight | Overmeasurement
PASS | Systematic | Higher | Height | Undermeasurement
PASS | Systematic | Higher | Height | Overmeasurement
PASS | Systematic | Higher | Waist | Undermeasurement
PASS | Systematic | Higher | Waist | Overmeasurement
PASS | Systematic | Higher | Joint | Undermeasurement
PASS | Systematic | Higher | Joint | Overmeasurement
PASS | Random | Lower | Weight | 20 repetitions
PASS | Random | Lower | Height | 20 repetitions
PASS | Random | Lower | Waist | 20 repetitions
PASS | Random | Lower | Joint | 20 repetitions
PASS | Random | Higher | Weight | 20 repetitions
PASS | Random | Higher | Height | 20 repetitions
PASS | Random | Higher | Waist | 20 repetitions
PASS | Random | Higher | Joint | 20 repetitions

======================================================================
SYSTEMATIC MEASUREMENT ERROR RESULTS
======================================================================
 level mechanism        direction model  weighted_AUROC  delta_weighted_AUROC  weighted_Brier  calibration_intercept  calibration_slope  mean_absolute_prediction_change_pp
 Lower    Weight Undermeasurement    M1         0.77235               0.00008         0.03727                0.07156            0.94951                             0.26964
 Lower    Weight Undermeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
 Lower    Weight Undermeasurement    M3         0.77450               0.00022         0.03728                0.02373            0.93505                             0.10725
 Lower    Weight  Overmeasurement    M1         0.77251               0.00023         0.03733               -0.08058            0.94859                             0.28695
 Lower    Weight  Overmeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
 Lower    Weight  Overmeasurement    M3         0.77446               0.00018         0.03729               -0.03559            0.93654                             0.10997
 Lower    Height Undermeasurement    M1         0.77259               0.00032         0.03733               -0.04777            0.94121                             0.16076
 Lower    Height Undermeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
 Lower    Height Undermeasurement    M3         0.77436               0.00009         0.03729               -0.02287            0.93347                             0.06245
 Lower    Height  Overmeasurement    M1         0.77218              -0.00009         0.03726                0.03809            0.95685                             0.15324
 Lower    Height  Overmeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
 Lower    Height  Overmeasurement    M3         0.77437               0.00010         0.03727                0.01074            0.93804                             0.06063
 Lower     Waist Undermeasurement    M1         0.77227               0.00000         0.03729               -0.00451            0.94890                             0.00000
 Lower     Waist Undermeasurement    M2         0.77385              -0.00003         0.03723                0.14337            0.94294                             0.51615
 Lower     Waist Undermeasurement    M3         0.77407              -0.00021         0.03724                0.09004            0.93775                             0.33793
 Lower     Waist  Overmeasurement    M1         0.77227               0.00000         0.03729               -0.00451            0.94890                             0.00000
 Lower     Waist  Overmeasurement    M2         0.77380              -0.00008         0.03741               -0.15549            0.94034                             0.58340
 Lower     Waist  Overmeasurement    M3         0.77460               0.00032         0.03738               -0.10201            0.93340                             0.36589
 Lower     Joint Undermeasurement    M1         0.77253               0.00026         0.03728                0.02922            0.94299                             0.12250
 Lower     Joint Undermeasurement    M2         0.77385              -0.00003         0.03723                0.14337            0.94294                             0.51615
 Lower     Joint Undermeasurement    M3         0.77421              -0.00007         0.03724                0.10314            0.93540                             0.38185
 Lower     Joint  Overmeasurement    M1         0.77211              -0.00016         0.03729               -0.03707            0.95552                             0.12124
 Lower     Joint  Overmeasurement    M2         0.77380              -0.00008         0.03741               -0.15549            0.94034                             0.58340
 Lower     Joint  Overmeasurement    M3         0.77462               0.00034         0.03739               -0.11463            0.93613                             0.41631
Higher    Weight Undermeasurement    M1         0.77192              -0.00035         0.03729                0.18557            0.94996                             0.64323
Higher    Weight Undermeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
Higher    Weight Undermeasurement    M3         0.77440               0.00012         0.03728                0.06815            0.93383                             0.26313
Higher    Weight  Overmeasurement    M1         0.77242               0.00014         0.03748               -0.19484            0.94665                             0.75231
Higher    Weight  Overmeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
Higher    Weight  Overmeasurement    M3         0.77425              -0.00002         0.03732               -0.08014            0.93716                             0.28017
Higher    Height Undermeasurement    M1         0.77306               0.00079         0.03745               -0.13729            0.92642                             0.51011
Higher    Height Undermeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
Higher    Height Undermeasurement    M3         0.77439               0.00011         0.03732               -0.05785            0.92937                             0.19391
Higher    Height  Overmeasurement    M1         0.77151              -0.00076         0.03725                0.12065            0.97044                             0.43633
Higher    Height  Overmeasurement    M2         0.77388               0.00000         0.03725               -0.00605            0.94166                             0.00000
Higher    Height  Overmeasurement    M3         0.77434               0.00007         0.03726                0.04315            0.94184                             0.17631
Higher     Waist Undermeasurement    M1         0.77227               0.00000         0.03729               -0.00451            0.94890                             0.00000
Higher     Waist Undermeasurement    M2         0.77383              -0.00005         0.03730                0.29276            0.94417                             0.97151
Higher     Waist Undermeasurement    M3         0.77387              -0.00041         0.03724                0.18588            0.93955                             0.64968
Higher     Waist  Overmeasurement    M1         0.77227               0.00000         0.03729               -0.00451            0.94890                             0.00000
Higher     Waist  Overmeasurement    M2         0.77384              -0.00004         0.03773               -0.30494            0.93899                             1.24080
Higher     Waist  Overmeasurement    M3         0.77472               0.00044         0.03755               -0.19822            0.93086                             0.76158
Higher     Joint Undermeasurement    M1         0.77274               0.00046         0.03731                0.06013            0.92748                             0.23906
Higher     Joint Undermeasurement    M2         0.77383              -0.00005         0.03730                0.29276            0.94417                             0.97151
Higher     Joint Undermeasurement    M3         0.77405              -0.00023         0.03726                0.21105            0.93142                             0.72653
Higher     Joint  Overmeasurement    M1         0.77159              -0.00068         0.03728               -0.06281            0.96852                             0.22985
Higher     Joint  Overmeasurement    M2         0.77384              -0.00004         0.03773               -0.30494            0.93899                             1.24080
Higher     Joint  Overmeasurement    M3         0.77486               0.00058         0.03757               -0.22059            0.93856                             0.85945

======================================================================
RANDOM MEASUREMENT ERROR SUMMARY
======================================================================
 level mechanism model  repetitions  mean_AUROC  sd_AUROC  mean_delta_AUROC  mean_average_precision  mean_Brier  mean_delta_Brier  mean_calibration_intercept  mean_calibration_slope  mean_absolute_prediction_change_pp
Higher    Height    M1           20     0.77015   0.00354          -0.00212                 0.12900     0.03737           0.00008                    -0.01236                 0.93102                             0.37570
Higher    Height    M2           20     0.77388   0.00000           0.00000                 0.12644     0.03725           0.00000                    -0.00605                 0.94166                             0.00000
Higher    Height    M3           20     0.77407   0.00123          -0.00020                 0.12934     0.03730           0.00002                    -0.00746                 0.93208                             0.14687
Higher     Joint    M1           20     0.76524   0.00583          -0.00703                 0.12556     0.03752           0.00023                    -0.02961                 0.89411                             0.68829
Higher     Joint    M2           20     0.76634   0.00578          -0.00754                 0.12357     0.03749           0.00024                    -0.04308                 0.87407                             0.88942
Higher     Joint    M3           20     0.76971   0.00445          -0.00457                 0.12560     0.03743           0.00015                    -0.02599                 0.89671                             0.63276
Higher     Waist    M1           20     0.77227   0.00000           0.00000                 0.12903     0.03729           0.00000                    -0.00451                 0.94890                             0.00000
Higher     Waist    M2           20     0.76634   0.00578          -0.00754                 0.12357     0.03749           0.00024                    -0.04308                 0.87407                             0.88942
Higher     Waist    M3           20     0.77109   0.00374          -0.00319                 0.12765     0.03736           0.00008                    -0.02117                 0.90809                             0.56415
Higher    Weight    M1           20     0.76739   0.00457          -0.00488                 0.12720     0.03742           0.00013                    -0.02113                 0.91196                             0.55943
Higher    Weight    M2           20     0.77388   0.00000           0.00000                 0.12644     0.03725           0.00000                    -0.00605                 0.94166                             0.00000
Higher    Weight    M3           20     0.77360   0.00162          -0.00068                 0.12862     0.03732           0.00004                    -0.00900                 0.92768                             0.21698
 Lower    Height    M1           20     0.77190   0.00111          -0.00037                 0.12976     0.03730           0.00001                    -0.00483                 0.94675                             0.12430
 Lower    Height    M2           20     0.77388   0.00000           0.00000                 0.12644     0.03725           0.00000                    -0.00605                 0.94166                             0.00000
 Lower    Height    M3           20     0.77441   0.00037           0.00014                 0.12997     0.03729           0.00000                    -0.00589                 0.93517                             0.04880
 Lower     Joint    M1           20     0.77078   0.00222          -0.00150                 0.12909     0.03733           0.00004                    -0.00793                 0.93887                             0.25770
 Lower     Joint    M2           20     0.77203   0.00283          -0.00185                 0.12626     0.03730           0.00005                    -0.01550                 0.92438                             0.43925
 Lower     Joint    M3           20     0.77326   0.00204          -0.00102                 0.12830     0.03731           0.00003                    -0.01040                 0.92652                             0.30057
 Lower     Waist    M1           20     0.77227   0.00000           0.00000                 0.12903     0.03729           0.00000                    -0.00451                 0.94890                             0.00000
 Lower     Waist    M2           20     0.77203   0.00283          -0.00185                 0.12626     0.03730           0.00005                    -0.01550                 0.92438                             0.43925
 Lower     Waist    M3           20     0.77372   0.00183          -0.00056                 0.12902     0.03729           0.00001                    -0.00975                 0.92922                             0.28062
 Lower    Weight    M1           20     0.77122   0.00190          -0.00106                 0.12946     0.03732           0.00003                    -0.00751                 0.94124                             0.22213
 Lower    Weight    M2           20     0.77388   0.00000           0.00000                 0.12644     0.03725           0.00000                    -0.00605                 0.94166                             0.00000
 Lower    Weight    M3           20     0.77436   0.00067           0.00008                 0.13004     0.03729           0.00001                    -0.00658                 0.93366                             0.08661

======================================================================
JOINT MEASUREMENT ERROR — HIGHER MAGNITUDE
======================================================================
 level mechanism model  repetitions  mean_AUROC  sd_AUROC  mean_delta_AUROC  mean_average_precision  mean_Brier  mean_delta_Brier  mean_calibration_intercept  mean_calibration_slope  mean_absolute_prediction_change_pp
Higher     Joint    M0           20     0.67179   0.00000           0.00000                 0.06796     0.03836           0.00000                    -0.00201                 0.90573                             0.00000
Higher     Joint    M1           20     0.76524   0.00583          -0.00703                 0.12556     0.03752           0.00023                    -0.02961                 0.89411                             0.68829
Higher     Joint    M2           20     0.76634   0.00578          -0.00754                 0.12357     0.03749           0.00024                    -0.04308                 0.87407                             0.88942
Higher     Joint    M3           20     0.76971   0.00445          -0.00457                 0.12560     0.03743           0.00015                    -0.02599                 0.89671                             0.63276

======================================================================
METABOGUARD — MILESTONE 06 VERDICT
======================================================================
PASS | Frozen development fingerprint
PASS | Original baseline reproduction
PASS | Coherent BMI reconstruction
PASS | Protected outcome integrity
PASS | Age-and-sex negative control
PASS | Predictor-specific negative controls
PASS | Systematic error experiments
PASS | Random measurement error experiments
PASS | Identical evaluation population
PASS | Source data unchanged

Clean baseline evaluations: 4
Systematic error evaluations: 64
Random error evaluations: 640
Total model evaluations: 708
Models refitted: NO
Temporal validation accessed: NO
Clinical thresholds selected: NO
Participant-level data exported: NO

MILESTONE 06 COMPLETE
Audit directory: /content/metaboguard_milestone06

```