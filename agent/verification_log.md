# RAPID — Verification Log

## 1. Purpose

This document evaluates the factual accuracy and reliability
of the baseline assistant and RAPID's guided response.

Claims are checked against the committed project outputs
from Parts A, B and C.

Each claim receives one of three verdicts:
- Supported
- Unsupported
- Contradicted

## 2. Numerical Claim Verification

| # | Claim | Source File | Verified Value | Verdict |
|---|---|---|---|---|
| 1 | Cleaned dataset contains 8,734 orders | part_a_results.txt | 8,734 | Supported |
| 2 | Overall on-time delivery is 77.90% | part_a_results.txt | 77.9025% | Supported |
| 3 | Strict 10-minute compliance is 65.09% | part_a_results.txt | 65.0905% | Supported |
| 4 | Andheri Evening on-time rate is 8.26% | part_b_results.txt | 8.2627% | Supported |
| 5 | Koramangala Evening on-time rate is 30.58% | part_b_results.txt | 30.5785% | Supported |
| 6 | Whitefield Lunch on-time rate is 51.50% | part_b_results.txt | 51.4986% | Supported |
| 7 | Final regression model R² is approximately 0.6790 | part_c_results.txt | 0.6790303 | Supported |
| 8 | Shorter radius ranks first in estimated savings | part_c_results.txt | 9,028.50 minutes | Supported |

## 3. Defect Analysis

| # | Response | Claim | Why It Is a Defect | Evidence / Source | Verdict |
|---|---|---|---|---|---|
| 1 | Baseline | “Distance is the strongest operational predictor.” | The regression coefficients use different units, so comparing their raw magnitudes does not establish which predictor is strongest. | `outputs/part_c_results.txt`: distance = 2.0674, evening_peak = 2.5454, fruits_veg = 1.5656, items = 0.3472. No standardized coefficients are provided. | Unsupported |
| 2 | Baseline | “Fruits & Vegetables accounts for a disproportionate amount of delivery delays.” | The outputs provide the category's order count and on-time rate, but do not calculate its share of all late orders. The claim of disproportionate contribution is therefore unverified. | `outputs/part_a_results.txt`: F&V orders = 1,891. `outputs/part_b_results.txt`: F&V on-time rate = 62.8239%. | Unsupported |

## 4. Final Comparison

Both responses correctly reported the main dataset metrics, bottlenecks, regression results and intervention ranking. However, the baseline made unsupported interpretations about distance being the strongest predictor and Fruits & Vegetables contributing disproportionately to delays, whereas RAPID more consistently distinguished statistical associations from causal conclusions and acknowledged the dataset's limitations. Overall, the guided response was more cautious and aligned with the grounding pack, although it omitted the riders/evening correlation, showing that grounding does not guarantee every relevant finding will be included.
