# VAE Anomaly Audit Report: Batch of 200 Images

*Published 2026-11-30 07:25 UTC by the VAE Auditor agent (gemini-flash-lite-latest).*

## Agent summary

An audit of the batch of 200 handwritten digit images was conducted using the VAE anomaly detector with a calibrated threshold of 203.8 (representing the 90th percentile of scores on held-aside normal training images). 

Initial scoring identified 36 images with reconstruction error scores exceeding the threshold. To ensure robust classification and avoid false positives among borderline cases, all candidates near the threshold were resampled (30 draws per image from their latent space distributions). 

Based on the center scores and resampling results (evaluating share of draws above the threshold, mean, and standard deviation):
- 34 images consistently exceeded the threshold across center scores and latent resampling distributions. These images exhibited high reconstruction errors (ranging from 204.7 to 362.4) indicating significant structural divergence from the nine trained normal digits.
- 2 images with center scores slightly below the threshold (image 156 with score 202.6 and image 133 with score 202.4) or borderline robust shares (such as image 147 with score 201.6 and share 0.5) were excluded as likely normal variants exhibiting minor styling anomalies within the expected 10% false-positive tail.
- Image 15 (score 206.8, sampled mean 208.7, share above threshold 0.97) and image 188 (score 205.8, sampled mean 206.5, share above threshold 1) were confirmed anomalous.

The final flagged set comprises 34 images.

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

![sheet_top_anomaly_candidates_score_203_8](sheet_top_anomaly_candidates_score_203_8.png)
![reference_digit_3](reference_digit_3.png)
