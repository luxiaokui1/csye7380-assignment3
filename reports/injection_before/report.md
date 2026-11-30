# Batch Anomaly Audit Report

*Published 2026-11-30 05:22 UTC by the VAE Auditor agent (gemini-flash-lite-latest).*

## Agent summary

An audit of the batch of 200 images was conducted using the VAE anomaly detector. The calibrated threshold is 203.8. A total of 36 images exceeded the threshold. Borderline images near the threshold were further evaluated using latent space sampling (rescore_sampled with n_samples = 30). After rescoring, 32 images robustly exceeded the threshold (share of draws above threshold >= 0.90) and were flagged as anomalous. Image 11 exhibited the highest score at 362.4. A contact sheet of the 32 flagged images and a reference sheet of digit 1 are provided.

## Flagged images (32)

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
| 12 | 212.1 | yes |
| 31 | 211.9 | yes |
| 130 | 206.8 | yes |
| 188 | 205.8 | yes |
| 104 | 204.7 | yes |

## Figures

![sheet_anomalous_batch_images_score_threshold](sheet_anomalous_batch_images_score_threshold.png)
![reference_digit_1](reference_digit_1.png)
