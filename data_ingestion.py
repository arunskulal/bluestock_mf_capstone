import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. Define Project Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

FUND_MASTER_PATH = BASE_DIR / "data" / "raw" / "01_fund_master.csv"
NAV_HISTORY_PATH = BASE_DIR / "data" / "raw" / "02_nav_history.csv"


# --------------------------------------------------
# 2. Load Datasets
# --------------------------------------------------

def load_datasets():

    print("\nLoading datasets...")

    if not FUND_MASTER_PATH.exists():
        raise FileNotFoundError(f"Fund Master file not found: {FUND_MASTER_PATH}")

    if not NAV_HISTORY_PATH.exists():
        raise FileNotFoundError(f"NAV History file not found: {NAV_HISTORY_PATH}")

    fund_master_df = pd.read_csv(FUND_MASTER_PATH)
    nav_history_df = pd.read_csv(NAV_HISTORY_PATH)

    print("Fund Master loaded successfully:", fund_master_df.shape)
    print("NAV History loaded successfully:", nav_history_df.shape)

    return fund_master_df, nav_history_df


# --------------------------------------------------
# 3. Validate AMFI Codes
# --------------------------------------------------

def validate_amfi_codes(fund_master_df, nav_history_df):

    print("\nValidating AMFI codes...")

    required_column = "amfi_code"

    if required_column not in fund_master_df.columns:
        raise ValueError("amfi_code column missing in Fund Master dataset.")

    if required_column not in nav_history_df.columns:
        raise ValueError("amfi_code column missing in NAV History dataset.")

    fund_master_codes = set(
        pd.to_numeric(fund_master_df[required_column], errors="coerce").dropna().unique()
    )

    nav_history_codes = set(
        pd.to_numeric(nav_history_df[required_column], errors="coerce").dropna().unique()
    )

    matching_codes = fund_master_codes.intersection(nav_history_codes)
    missing_codes = fund_master_codes.difference(nav_history_codes)

    total_codes = len(fund_master_codes)

    matching_percentage = (
        len(matching_codes) / total_codes * 100
        if total_codes > 0 else 0
    )

    print("\n========== DATA QUALITY SUMMARY ==========")

    print("\n1. Fund Master Dataset")
    print("   Total Records:", len(fund_master_df))
    print("   Unique AMFI Codes:", len(fund_master_codes))

    print("\n2. NAV History Dataset")
    print("   Total Records:", len(nav_history_df))
    print("   Unique AMFI Codes:", len(nav_history_codes))

    print("\n3. AMFI Code Validation")
    print("   Matching Codes:", len(matching_codes))
    print("   Missing Codes:", len(missing_codes))
    print(f"   Matching Percentage: {matching_percentage:.2f}%")

    if missing_codes:
        print("\nMissing AMFI Codes:")
        for code in sorted(missing_codes):
            print(int(code))

    print("\n4. Validation Result")

    if not missing_codes:
        print("   PASSED - All Fund Master AMFI codes exist in NAV History.")
    else:
        print("   FAILED - Some Fund Master AMFI codes are missing in NAV History.")

    print("\n==========================================")

    return matching_codes, missing_codes


# --------------------------------------------------
# 4. Main Function
# --------------------------------------------------

def main():

    fund_master_df, nav_history_df = load_datasets()

    validate_amfi_codes(fund_master_df, nav_history_df)


if __name__ == "__main__":
    main()