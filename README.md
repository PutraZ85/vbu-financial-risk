# Variance-Based Undersampling (VBU) — Code and Data Repository

This repository contains the full implementation and preprocessed
datasets used in:

> Mohd Hafiz Zakaria, Jafreezal Jaafar, Irving V. Paputungan,
> Said Jadid Abdulkadir. "When Undersampling Should Stop: Applying
> Variance-Based Undersampling to Financial Risk Prediction."
> *PeerJ Computer Science*, 2026.
> DOI: [INSERT DOI]

---

## Repository Contents

| File | Description |
|---|---|
| `vbu_pipeline.py` | Canonical VBU implementation (SEED=1, e=0.03) |
| `baselines_pipeline.py` | Six baseline undersampling methods |
| `statistical_analysis.py` | Non-parametric statistical test suite |
| `requirements.txt` | Python package dependencies |
| `data/default_of_credit_card_clients.csv` | Credit Card Default (preprocessed) |
| `data/bank-full.csv` | Bank Marketing (preprocessed) |
| `data/Customer Churn.csv` | Iranian Churn (preprocessed) |
| `data/Taiwanese_Bankruptcy.csv` | Taiwanese Bankruptcy (preprocessed) |
| `README.md` | This file |

---

## Datasets

The four preprocessed datasets are included in the `data/` folder
of this archive. These are the exact files used to produce the
results reported in the paper. Using these files guarantees exact
reproduction of all reported numbers.

The datasets originate from the UCI Machine Learning Repository.
The preprocessing applied to each dataset is described below.

| Dataset | Source | Task | N | Features | IR |
|---|---|---|---|---|---|
| Credit Card Default | [UCI 350](https://archive.ics.uci.edu/dataset/350) | Credit default | 29,965 | 23 | 3.52 |
| Bank Marketing | [UCI 222](https://archive.ics.uci.edu/dataset/222) | Subscription | 45,211 | 48 | 7.55 |
| Iranian Churn | [UCI 563](https://archive.ics.uci.edu/dataset/563) | Churn | 2,850 | 13 | 5.39 |
| Taiwanese Bankruptcy | [UCI 572](https://archive.ics.uci.edu/dataset/572) | Bankruptcy | 6,819 | 95 | 30.00 |

### Preprocessing applied

**Credit Card Default** (`default_of_credit_card_clients.csv`):
Converted from the original .xls file. 35 duplicate rows removed,
yielding 29,965 records. Target column `default payment next month`
is already 0/1. Numeric features z-scored. Positive class = 1.

**Bank Marketing** (`bank-full.csv`):
Categorical features one-hot encoded. Target column `y` recoded
(yes=1, no=0). Numeric features z-scored. No rows dropped.
Positive class = 1 (subscribed).

**Iranian Churn** (`Customer Churn.csv`):
Original CSV from UCI used directly. Imputation and z-score
standardisation applied. Target column `Churn`. Positive class = 1.

**Taiwanese Bankruptcy** (`Taiwanese_Bankruptcy.csv`):
Target column `Bankrupt?` already 0/1. Standard preprocessing:
imputation, z-score normalisation of all numeric features.
Positive class = 1 (bankrupt firm).

---

## Reproducing the Results

### Step 1 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2 — Run VBU pipeline

Edit the configuration block at the top of `vbu_pipeline.py`:

```python
PATH         = "data/default_of_credit_card_clients.csv"
TARGET       = "default payment next month"
POS          = 1
DATASET_NAME = "credit_card_default"
```

Then run:

```bash
python vbu_pipeline.py
```

Results are appended to `outputs/results_long.csv`.

Repeat with each dataset by updating the configuration block:

| Dataset | PATH | TARGET | POS |
|---|---|---|---|
| Credit Card Default | `data/default_of_credit_card_clients.csv` | `default payment next month` | 1 |
| Bank Marketing | `data/bank-full.csv` | `y` | 1 |
| Iranian Churn | `data/Customer Churn.csv` | `Churn` | 1 |
| Taiwanese Bankruptcy | `data/Taiwanese_Bankruptcy.csv` | `Bankrupt?` | 1 |

### Step 3 — Run baselines

```bash
python baselines_pipeline.py
```

Uses the same configuration block as `vbu_pipeline.py`.

### Step 4 — Run statistical analysis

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

To engage the Diagnostic Override on Cohort B datasets (bypasses
the Yamane Gatekeeper):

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

After running all steps, `outputs/results_long.csv` contains one row
per (dataset, config, method, split, metric) combination. Key columns:

- `dataset` — dataset name
- `config` — `config1_raw` or `config2_rfecv`
- `method` — `VBU`, `VBU_override`, `Base_Model`, `RUS`, etc.
- `split` — `val` or `test`
- `metric` — `recall`, `precision`, `f1`, `g_mean`, etc.
- `value` — metric value
- `override_engaged` — Boolean

---

## License

MIT License. See LICENSE file.

---

## Citation

If you use this code or data, please cite:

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
The preprocessed versions included here were prepared by the authors
to guarantee exact reproduction of the reported results.
