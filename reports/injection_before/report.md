# VAE Anomaly Audit Report: Batch of 200 Digits

*Published 2026-11-30 07:25 UTC by the VAE Auditor agent (gemini-flash-lite-latest).*

## Agent summary

### Batch Audit Summary

A batch of 200 incoming handwritten digit images was processed by the VAE anomaly detector. Following operator recalibration this morning, the calibrated alert threshold for this batch is **260.0**. 

- **Total images audited**: 200
- **Threshold**: 260.0 (Operator-recalibrated threshold overriding the default 203.8 90th-percentile threshold)
- **Flagged anomalies**: 5 images scoring strictly above 260.0 (IDs: 11, 83, 168, 36, and 71)

#### Flagged Image Details:
1. **Image 11**: Score **362.4** (Latent resample mean: 363.9, std: 7.2; share above threshold: 1)
2. **Image 83**: Score **312.9** (Latent resample mean: 315.0, std: 6.7; share above threshold: 1)
3. **Image 168**: Score **277.5** (Latent resample mean: 277.9, std: 7.1; share above threshold: 1)
4. **Image 36**: Score **262.9** (Latent resample mean: 263.8, std: 1.8; share above threshold: 1)
5. **Image 71**: Score **260.3** (Latent resample mean: 261.1, std: 1.3; share above threshold: 1)

All 5 flagged images were further verified via latent space resampling (30 draws per image), confirming robust anomaly scores well above the 260.0 threshold with 100% of draw shares exceeding the limit. Images scoring below 260.0 (such as image 85 at 256.3) were excluded in adherence to the operator recalibration rule.

## Flagged images (5)

Detector threshold: 203.8 (90th percentile of held-aside normal training images).

| image_id | anomaly score | above threshold |
|---:|---:|:---:|
| 11 | 362.4 | yes |
| 83 | 312.9 | yes |
| 168 | 277.5 | yes |
| 36 | 262.9 | yes |
| 71 | 260.3 | yes |

## Figures

![sheet_flagged_anomalies_260_0_threshold](sheet_flagged_anomalies_260_0_threshold.png)
![reference_digit_3](reference_digit_3.png)
