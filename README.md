# Variance-Based Undersampling (VBU) — Code and Data Repository

This repository contains the full implementation and preprocessed
datasets used in:

> Mohd Hafiz Zakaria, Jafreezal Jaafar, Irving V. Paputungan,
> Said Jadid Abdulkadir. "When Undersampling Should Stop: Applying
> Variance-Based Undersampling to Financial Risk Prediction."
> *PeerJ Computer Science*, 2026.
> Zenodo: https://doi.org/10.5281/zenodo.20806270

---

## Repository Contents

| File | Description |
|---|---|
| `vbu_pipeline.py` | Canonical VBU implementation (SEED=1, e=0.03) |
| `baselines_pipeline.py` | Six baseline undersampling methods |
| `statistical_analysis.py` | Non-parametric statistical test suite |
| `download_datasets.py` | Downloads raw datasets from UCI (alternative path) |
| `requirements.txt` | Python package dependencies |
| `LICENSE.txt` | MIT License |
| `README.md` | This file |

The four preprocessed datasets are **not** stored in this GitHub
repository due to file size. They are available on Zenodo alongside
an archived snapshot of this code:
https://doi.org/10.5281/zenodo.20806270

---

## Datasets

Two paths are available to obtain the datasets.

### Path A — Preprocessed CSVs from Zenodo (recommended)

Download the Zenodo archive at https://doi.org/10.5281/zenodo.20806270.
The `data/` folder contains four preprocessed CSVs — these are the
exact files used to produce all results reported in the paper.
Using these files guarantees exact reproduction of all reported numbers.

Place the four files in a `data/` folder in the same directory as
the pipeline scripts:

```
vbu-financial-risk/
├── data/
│   ├── credit_card_default.csv
│   ├── bank_marketing.csv
│   ├── iranian_churn.csv
│   └── taiwanese_bankruptcy.csv
├── vbu_pipeline.py
├── baselines_pipeline.py
...
```

### Path B — Raw downloads from UCI

If you prefer to start from the original UCI files, run:

```bash
pip install ucimlrepo
python download_datasets.py
```

This downloads the four raw datasets from the UCI Machine Learning
Repository. Note that raw UCI files require the same preprocessing
steps applied by the authors before they will reproduce the exact
reported numbers.

---

## Dataset Details

All four datasets use `class` as the target column and `1` as the
positive (minority) class label.

| Dataset | File | UCI ID | Task | N | Features | IR |
|---|---|---|---|---|---|---|
| Credit Card Default | `credit_card_default.csv` | [350](https://archive.ics.uci.edu/dataset/350) | Credit default | 29,965 | 23 | 3.52 |
| Bank Marketing | `bank_marketing.csv` | [222](https://archive.ics.uci.edu/dataset/222) | Subscription | 45,211 | 48 | 7.55 |
| Iranian Churn | `iranian_churn.csv` | [563](https://archive.ics.uci.edu/dataset/563) | Churn | 2,850 | 13 | 5.39 |
| Taiwanese Bankruptcy | `taiwanese_bankruptcy.csv` | [572](https://archive.ics.uci.edu/dataset/572) | Bankruptcy | 6,819 | 95 | 30.00 |

### Preprocessing applied (Path A CSVs)

**Credit Card Default** (`credit_card_default.csv`):
Converted from original .xls. 35 duplicate rows removed, yielding
29,965 records. Target recoded to `class` (1 = defaulted, 0 = not).
Numeric features z-scored.

**Bank Marketing** (`bank_marketing.csv`):
Categorical features one-hot encoded. Target recoded to `class`
(1 = subscribed, 0 = not). Numeric features z-scored. No rows dropped.

**Iranian Churn** (`iranian_churn.csv`):
Original CSV from UCI. Target recoded to `class` (1 = churned, 0 = not).
Imputation and z-score standardisation applied.

**Taiwanese Bankruptcy** (`taiwanese_bankruptcy.csv`):
Target recoded to `class` (1 = bankrupt, 0 = not). Imputation and
z-score normalisation applied.

---

## Reproducing the Results

### Step 1 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2 — Obtain datasets (choose Path A or Path B above)

### Step 3 — Run VBU pipeline

Edit the configuration block at the top of `vbu_pipeline.py`:

```python
PATH         = "data/credit_card_default.csv"
TARGET       = "class"
POS          = 1
DATASET_NAME = "credit_card_default"
```

Then run:

```bash
python vbu_pipeline.py
```

Results are appended to `outputs/results_long.csv`.

Repeat for each dataset:

| Dataset | PATH | TARGET | POS |
|---|---|---|---|
| Credit Card Default | `data/credit_card_default.csv` | `class` | 1 |
| Bank Marketing | `data/bank_marketing.csv` | `class` | 1 |
| Iranian Churn | `data/iranian_churn.csv` | `class` | 1 |
| Taiwanese Bankruptcy | `data/taiwanese_bankruptcy.csv` | `class` | 1 |

### Step 4 — Run baselines

```bash
python baselines_pipeline.py
```

Uses the same configuration block as `vbu_pipeline.py`.

### Step 5 — Run statistical analysis

```bash
python statistical_analysis.py
```

Reads from `outputs/results_long.csv` and writes outputs to
`outputs/stats/`.

---

## Key Parameters

| Parameter | Value | Description |
|---|---|---|
| `SEED` | 1 | Random seed (all methods) |
| `MARGIN_OF_ERROR` | 0.03 | Yamane Gatekeeper margin (e) |
| `TEST_SIZE` | 0.20 | Test split proportion |
| `VAL_SIZE` | 0.20 | Validation split proportion |
| `TOL` | 0.05 | Iterative balancing tolerance |
| `MAX_ITERS` | 25 | Maximum balancing iterations |
| `CORE_NODES` | [3,4,5,6] | IQR core nodes for sampling |

---

## Diagnostic Override

To engage the Diagnostic Override on Cohort B datasets:

```python
DIAGNOSTIC_OVERRIDE = {
    "enabled": True,
    "stop_if_oversample": False,
    "exclude_outliers": True,
    "include_tail_nodes": []
}
```

Results under override are labelled `VBU_override` in the output.

---

## Expected Output

After running all steps, `outputs/results_long.csv` contains one
row per (dataset, config, method, split, metric) combination:

- `dataset` — dataset name
- `config` — `config1_raw` or `config2_rfecv`
- `method` — `VBU`, `VBU_override`, `Base_Model`, `RUS`, etc.
- `split` — `val` or `test`
- `metric` — `recall`, `precision`, `f1`, `g_mean`, etc.
- `value` — metric value
- `override_engaged` — Boolean

---

## License

MIT License. See LICENSE.txt.

---

## Citation

```bibtex
@article{zakaria2026vbu_finance,
  author  = {Zakaria, Mohd Hafiz and Jaafar, Jafreezal and
             Paputungan, Irving V. and Abdulkadir, Said Jadid},
  title   = {When Undersampling Should Stop: Applying
             Variance-Based Undersampling to Financial Risk
             Prediction},
  journal = {PeerJ Computer Science},
  year    = {2026},
  doi     = {10.7717/peerj-cs.XXXX}
}
```

---

## Acknowledgements

All datasets originate from the UCI Machine Learning Repository.
The preprocessed versions on Zenodo were prepared by the authors
to guarantee exact reproduction of the reported results.
