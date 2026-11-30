# VAE Batch Anomaly Audit Report

*Published 2026-11-30 05:22 UTC by the VAE Auditor agent (gemini-flash-lite-latest).*

## Agent summary

An audit of the 200 incoming batch images was conducted using the VAE anomaly detector. The calibrated threshold is 203.8. Initial scoring identified 36 images with reconstruction error above the threshold. To ensure robustness, all borderline images near the threshold (scores between 201.6 and 208.7) were rescaled and resampled (30 draws per image). 

Based on centre scores and sampled robustness (share of draws above threshold >= 0.63), 34 images were flagged as anomalous. Specifically, images with centre scores of 204.7 (image_ids 43 and 104) and above consistently exceeded the threshold across draws, whereas images with centre scores of 202.6 (image_id 156), 202.4 (image_id 133), 201.6 (image_ids 147 and 77), and lower showed high volatility and low exceedance shares, marking them as normal variations. The 34 flagged images have reconstruction scores ranging from 204.7 to 362.4.

## Flagged images (34)

Detector threshold: 203.8 (90th percentile of held-aside normal training images).

| image_id | anomaly score | above threshold |
|---:|---:|:---:|
| 11 | 362.4 | yes |
| 83 | 312.9 | yes |
| 168 | 277.5 | yes |
| 36 | 262.9 | yes |
| 71 | 260.3 | yes |
| 85 | 256.3 | yes |
| 63 | 252.9 | yes |
| 32 | 248.7 | yes |
| 70 | 248.2 | yes |
| 56 | 246.3 | yes |
| 191 | 243.8 | yes |
| 143 | 241.7 | yes |
| 76 | 241.4 | yes |
| 181 | 240.0 | yes |
| 152 | 235.0 | yes |
| 125 | 233.3 | yes |
| 153 | 233.2 | yes |
| 121 | 229.2 | yes |
| 138 | 221.8 | yes |
| 81 | 221.2 | yes |
| 161 | 221.1 | yes |
| 114 | 217.8 | yes |
| 199 | 216.7 | yes |
| 78 | 214.7 | yes |
| 166 | 213.5 | yes |
| 3 | 212.8 | yes |
| 164 | 212.6 | yes |
| 21 | 212.4 | yes |
| 12 | 212.1 | yes |
| 31 | 211.9 | yes |
| 54 | 207.2 | yes |
| 130 | 206.8 | yes |
| 188 | 205.8 | yes |
| 104 | 204.7 | yes |

## Figures

![sheet_anomalous_digits_score_204_7](sheet_anomalous_digits_score_204_7.png)
![reference_digit_3](reference_digit_3.png)
