# CSYE 7380 Assignment III: The VAE Meets the Agent

* `A3_CSYE7380.ipynb`: the notebook, with all outputs saved (Question 1 and Question 2).
* `A3_CSYE7380.html`: HTML export of the notebook.
* `reports/`: reports published to this repository by the VAE Auditor agent during the runs in Question 2 (`main_run`, `injection_before`, `injection_after`).
* `scan_heldout.py`, `scan_heldout_results.txt`: the scan over all ten digits used to choose the held-out digit in 1(b); the notebook prints this file (or recomputes it with `RUN_SCAN = True`).

## Running it

The notebook runs top to bottom on a CPU (it was run on a Google Colab CPU runtime). It needs `torch`, `torchvision`, `scikit-learn`, `matplotlib`, `numpy` and `requests` (see `requirements.txt`).

Question 2 needs two secrets, read from environment variables or Colab secrets, never stored in the notebook or here:

* `GEMINI_API_KEY`: a Google AI Studio key for the Gemini REST API
* `GITHUB_TOKEN`: a token that can write to the repository the agent publishes to (`GITHUB_REPO`, default this repository)
