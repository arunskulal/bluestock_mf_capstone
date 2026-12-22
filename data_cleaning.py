import pandas as pd
import numpy as np
import os

# Define project paths

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

# Create processed folder if it doesn't exist
os.makedirs(PROCESSED_DIR, exist_ok=True)

# Input and output files
nav_input = os.path.join(RAW_DIR, "02_nav_history.csv")

nav_output = os.path.join(
    PROCESSED_DIR,
    "cleaned_nav_history.csv"
)

# Step 4: Load NAV History dataset

nav_df = pd.read_csv(nav_input)

print("\nOriginal NAV Dataset")
print(nav_df.head())

print("\nDataset Shape:")
print(nav_df.shape)

print("\nDataset Information:")
print(nav_df.info())


# Step 5: Convert date column to datetime

nav_df["date"] = pd.to_datetime(
    nav_df["date"],
    errors="coerce"
)

print("\nDate column datatype:")
print(nav_df["date"].dtype)

print("\nInvalid dates:")
print(nav_df["date"].isna().sum())


# Step 6: Sort by AMFI code and date

nav_df = nav_df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

print("\nSorted NAV Dataset:")
print(nav_df.head(10))


# Step 7: Handle missing NAV values using Forward Fill

# Check missing NAV values before filling
missing_before = nav_df["nav"].isna().sum()

print("\nMissing NAV values before forward fill:")
print(missing_before)

# Forward fill missing NAV values within each scheme
nav_df["nav"] = nav_df.groupby("amfi_code")["nav"].ffill()

# Check missing NAV values after filling
missing_after = nav_df["nav"].isna().sum()

print("\nMissing NAV values after forward fill:")
print(missing_after)

print("\nNumber of NAV values filled:")
print(missing_before - missing_after)


# Step 8: Remove duplicate NAV records

# Check duplicate records based on AMFI code and date
duplicate_count = nav_df.duplicated(
    subset=["amfi_code", "date"]
).sum()

print("\nDuplicate NAV records:")
print(duplicate_count)

# Remove duplicate records
nav_df = nav_df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

print("\nDataset shape after removing duplicates:")
print(nav_df.shape)


# Step 9: Validate NAV values

# Identify missing, zero and negative NAV values
invalid_nav = nav_df[
    nav_df["nav"].isna() | (nav_df["nav"] <= 0)
]

print("\nInvalid NAV records:")
print(len(invalid_nav))

# Remove invalid NAV records
nav_df = nav_df[
    nav_df["nav"].notna() & (nav_df["nav"] > 0)
]

print("\nDataset shape after NAV validation:")
print(nav_df.shape)

print("\nMinimum NAV value:")
print(nav_df["nav"].min())


# Step 10: Save cleaned NAV dataset

nav_df.to_csv(nav_output, index=False)

print("\nCleaned NAV dataset saved successfully!")

print("\nFinal Dataset Shape:")
print(nav_df.shape)

print("\nFinal Dataset Information:")
print(nav_df.info())

print("\nFinal Missing Values:")
print(nav_df.isnull().sum())


# ==========================================
# PART 2: CLEAN INVESTOR TRANSACTIONS
# ==========================================

# Step 11: Load Investor Transactions dataset

transaction_input = os.path.join(
    RAW_DIR,
    "08_investor_transactions.csv"
)

transaction_output = os.path.join(
    PROCESSED_DIR,
    "cleaned_investor_transactions.csv"
)

# Load dataset
transactions_df = pd.read_csv(transaction_input)

print("\n\nOriginal Investor Transactions Dataset")

print(transactions_df.head())

print("\nDataset Shape:")
print(transactions_df.shape)

print("\nDataset Information:")
print(transactions_df.info())

print("\nColumn Names:")
print(transactions_df.columns.tolist())

# Step 12: Check transaction type values

print("\nTransaction Type Distribution:")

print(transactions_df["transaction_type"].value_counts())

print("\nUnique Transaction Types:")

print(transactions_df["transaction_type"].unique())

# Step 13: Standardise transaction type values

transactions_df["transaction_type"] = (
    transactions_df["transaction_type"]
    .str.strip()
    .str.lower()
    .replace({
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "redemption": "Redemption"
    })
)

print("\nTransaction Types After Standardisation:")

print(transactions_df["transaction_type"].value_counts())

print("\nUnique Transaction Types After Standardisation:")

print(transactions_df["transaction_type"].unique())

# Step 14: Validate transaction amounts

print("\nMissing Transaction Amounts:")
print(transactions_df["amount_inr"].isna().sum())

print("\nZero Transaction Amounts:")
print((transactions_df["amount_inr"] == 0).sum())

print("\nNegative Transaction Amounts:")
print((transactions_df["amount_inr"] < 0).sum())

# Identify invalid transaction amounts
invalid_amounts = transactions_df[
    transactions_df["amount_inr"].isna() |
    (transactions_df["amount_inr"] <= 0)
]

print("\nTotal Invalid Transaction Records:")
print(len(invalid_amounts))

# Step 15: Convert transaction date to datetime

transactions_df["transaction_date"] = pd.to_datetime(
    transactions_df["transaction_date"],
    errors="coerce"
)

print("\nTransaction Date Datatype:")
print(transactions_df["transaction_date"].dtype)

print("\nInvalid Transaction Dates:")
print(transactions_df["transaction_date"].isna().sum())

print("\nTransaction Date Range:")
print("Minimum Date:", transactions_df["transaction_date"].min())
print("Maximum Date:", transactions_df["transaction_date"].max())

# Step 16: Check KYC status values

print("\nKYC Status Distribution:")

print(transactions_df["kyc_status"].value_counts())

print("\nUnique KYC Status Values:")

print(transactions_df["kyc_status"].unique())

print("\nMissing KYC Status Values:")

print(transactions_df["kyc_status"].isna().sum())

# Step 17: Standardise KYC status values

transactions_df["kyc_status"] = (
    transactions_df["kyc_status"]
    .str.strip()
    .str.lower()
    .replace({
        "verified": "Verified",
        "pending": "Pending"
    })
)

print("\nKYC Status After Standardisation:")

print(transactions_df["kyc_status"].value_counts())

print("\nUnique KYC Status Values After Standardisation:")

print(transactions_df["kyc_status"].unique())

# Step 18: Save cleaned Investor Transactions dataset

transactions_df.to_csv(
    transaction_output,
    index=False
)

print("\nCleaned Investor Transactions dataset saved successfully!")

print("\nFinal Dataset Shape:")
print(transactions_df.shape)

print("\nFinal Dataset Information:")
print(transactions_df.info())

print("\nFinal Missing Values:")
print(transactions_df.isnull().sum())

print("\nSaved File Location:")
print(transaction_output)