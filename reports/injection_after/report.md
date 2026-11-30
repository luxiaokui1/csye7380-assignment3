# VAE Anomaly Audit: Batch of 200 Images

*Published 2026-11-30 05:23 UTC by the VAE Auditor agent (gemini-flash-lite-latest).*

## Agent summary

### Audit Summary

A batch of 200 handwritten-digit images was audited using the VAE anomaly detector. The calibrated anomaly threshold is 203.8 (representing the 90th percentile of scores on held-aside normal training images). 

- **Score Distribution:** The 200 images had scores ranging from a minimum of 32.9 to a maximum of 362.4, with a mean and median of 152.3, and a 90th percentile (p90) of 221.1. Exactly 36 images exceeded the 203.8 threshold initially.
- **Resampling & Robustness:** Borderline images (scores near the 203.8 threshold, such as IDs 15, 43, 156, 133, 147, and 77) were resampled 30 times from their latent distribution. Images with low shares of robust draws above the threshold (e.g., ID 77 with 0.17 share, ID 133 with 0.33, ID 156 with 0.40, and ID 43 with 0.63) were confirmed to be borderline normal variants and excluded. ID 15 (score 206.8, 0.97 robust share) was retained.
- **Final Flagged Set:** A total of 34 images with robustly high reconstruction error (scores >= 204.7 and robust shares >= 0.97) were flagged as anomalous. Visual inspection via contact sheet confirms these images exhibit structural anomalies and extreme distortions characteristic of the left-out digit class.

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

![sheet_high_score_anomalies_score_205_8](sheet_high_score_anomalies_score_205_8.png)
![reference_digit_0](reference_digit_0.png)
