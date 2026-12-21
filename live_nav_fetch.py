import pandas as pd
import requests
import time
from pathlib import Path


# --------------------------------------------------
# 1. Define Project Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_PATH = BASE_DIR / "data" / "raw" / "five_schemes_nav_raw.csv"


# --------------------------------------------------
# 2. Define Mutual Fund Scheme Codes
# --------------------------------------------------

SCHEME_CODES = [
    119598,
    120586,
    118632,
    120465,
    120152
]


# --------------------------------------------------
# 3. Fetch NAV Data from MFAPI
# --------------------------------------------------

def fetch_nav_data(scheme_code):

    api_url = f"https://api.mfapi.in/mf/{scheme_code}"

    print(f"\nFetching NAV data for Scheme Code: {scheme_code}")

    try:
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()

        result = response.json()

        metadata = result.get("meta", {})
        nav_records = result.get("data", [])

        if not nav_records:
            print(f"No NAV records found for Scheme Code: {scheme_code}")
            return []

        scheme_name = metadata.get("scheme_name", "Unknown Scheme")
        fund_house = metadata.get("fund_house", "Unknown Fund House")

        print("Scheme Name:", scheme_name)
        print("Fund House:", fund_house)
        print("NAV Records:", len(nav_records))

        records = []

        for item in nav_records:

            records.append({
                "date": item.get("date"),
                "nav": item.get("nav"),
                "scheme_code": scheme_code,
                "scheme_name": scheme_name,
                "fund_house": fund_house
            })

        return records

    except requests.exceptions.RequestException as error:
        print(f"API request failed for {scheme_code}: {error}")

    except (ValueError, TypeError) as error:
        print(f"Invalid API response for {scheme_code}: {error}")

    return []


# --------------------------------------------------
# 4. Fetch Data for All Five Schemes
# --------------------------------------------------

def main():

    all_records = []

    for scheme_code in SCHEME_CODES:

        records = fetch_nav_data(scheme_code)

        all_records.extend(records)

        # Small delay between API requests
        time.sleep(1)

    if not all_records:
        print("\nNo NAV data was fetched. CSV file was not created.")
        return

    # Convert collected records into DataFrame
    nav_df = pd.DataFrame(all_records)

    # Convert columns to appropriate data types
    nav_df["date"] = pd.to_datetime(
        nav_df["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    nav_df["nav"] = pd.to_numeric(
        nav_df["nav"],
        errors="coerce"
    )

    # Remove records with invalid date or NAV
    nav_df = nav_df.dropna(subset=["date", "nav"])

    # Sort data by scheme and date
    nav_df = nav_df.sort_values(
        by=["scheme_code", "date"]
    ).reset_index(drop=True)

    # Save combined NAV data
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    nav_df.to_csv(OUTPUT_PATH, index=False)

    print("\n========== NAV DATA FETCH SUMMARY ==========")

    print("Total Schemes Requested:", len(SCHEME_CODES))
    print("Schemes with Data:", nav_df["scheme_code"].nunique())
    print("Total NAV Records:", len(nav_df))
    print("Output File:", OUTPUT_PATH)

    print("\nNAV Records by Scheme:")
    print(nav_df.groupby("scheme_code").size())

    print("\n============================================")


if __name__ == "__main__":
    main()