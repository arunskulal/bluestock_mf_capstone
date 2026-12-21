# Day 1 – Data Quality Summary

## 1. Dataset Overview

Two datasets were used for AMFI code validation.

| Dataset | Total Records | Unique AMFI Codes |
|---|---:|---:|
| Fund Master | 40 | 40 |
| NAV History | 46,000 | 40 |

## 2. AMFI Code Validation

The AMFI codes from the Fund Master dataset were compared against the AMFI codes available in the NAV History dataset.

| Validation Metric | Result |
|---|---:|
| Total Fund Master AMFI Codes | 40 |
| Matching AMFI Codes | 40 |
| Missing AMFI Codes | 0 |
| Matching Percentage | 100.00% |

## 3. Data Quality Findings

- All 40 unique AMFI codes in the Fund Master dataset were found in the NAV History dataset.
- No Fund Master AMFI codes were missing from NAV History.
- The AMFI code matching percentage was 100%.
- Each dataset contained 40 unique AMFI codes.

## 4. Validation Result

**PASSED:** All AMFI codes listed in the Fund Master dataset exist in the NAV History dataset.

## 5. Conclusion

The AMFI code validation was successful. Both datasets contain matching sets of 40 unique AMFI codes, with no missing codes identified.
