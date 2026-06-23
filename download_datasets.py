"""
download_datasets.py
--------------------
Downloads the four financial risk datasets used in:

  Zakaria et al. (2026). "When Undersampling Should Stop: Applying
  Variance-Based Undersampling to Financial Risk Prediction."
  PeerJ Computer Science.

All datasets are from the UCI Machine Learning Repository.
Requires: requests, ucimlrepo (pip install ucimlrepo requests)
"""

import os
import requests

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

DATASETS = [
    {
        "name": "Credit Card Default",
        "uci_id": 350,
        "filename": "default_of_credit_card_clients.csv",
        "note": "Target column: 'default payment next month', positive class = 1"
    },
    {
        "name": "Bank Marketing",
        "uci_id": 222,
        "filename": "bank-additional-full.csv",
        "note": "Target column: 'y', positive class = 'yes'. Encode 'yes'=1, 'no'=0."
    },
    {
        "name": "Iranian Churn",
        "uci_id": 563,
        "filename": "Customer Churn.csv",
        "note": "Target column: 'Churn', positive class = 1"
    },
    {
        "name": "Taiwanese Bankruptcy",
        "uci_id": 572,
        "filename": "Taiwanese_Bankruptcy.csv",
        "note": "Target column: 'Bankrupt?', positive class = 1"
    },
]


def download_via_ucimlrepo():
    """Download using the ucimlrepo package (recommended)."""
    try:
        from ucimlrepo import fetch_ucirepo
    except ImportError:
        print("ucimlrepo not installed. Run: pip install ucimlrepo")
        return False

    for ds in DATASETS:
        out_path = os.path.join(DATA_DIR, ds["filename"])
        if os.path.exists(out_path):
            print(f"[SKIP] {ds['name']} already exists at {out_path}")
            continue

        print(f"[DOWNLOADING] {ds['name']} (UCI ID {ds['uci_id']})...")
        try:
            repo = fetch_ucirepo(id=ds["uci_id"])
            df = repo.data.original
            df.to_csv(out_path, index=False)
            print(f"[OK] Saved to {out_path}")
            print(f"     Note: {ds['note']}")
        except Exception as e:
            print(f"[ERROR] {ds['name']}: {e}")

    return True


if __name__ == "__main__":
    print("=" * 60)
    print("VBU Dataset Downloader")
    print("=" * 60)
    success = download_via_ucimlrepo()
    if success:
        print("\nAll datasets downloaded to ./data/")
        print("Update PATH in vbu_pipeline.py to point to each file.")
    else:
        print("\nManual download URLs:")
        for ds in DATASETS:
            print(f"  {ds['name']}: "
                  f"https://archive.uci.edu/dataset/{ds['uci_id']}")
