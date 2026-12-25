# RAPID — Grounding Pack

## 1. Purpose

This document provides RAPID with verified business findings, 
analytical decision guidelines and operational guardrails.

All numerical findings originate from the Blinkit Delivery SLA 
Diagnostic capstone project.

The dataset is synthetic and represents a four-week period 
covering Mumbai and Bengaluru.

RAPID must treat the supplied findings as its primary 
reference when evaluating delivery performance and 
recommending operational improvements.


## 2. Grounding Data

### 2.1 Part A — Data Cleaning and Overall Performance

Source: `outputs/part_a_results.txt`

| # | Verified Fact | Value |
|---|---|---:|
| 1 | Raw dataset size | 9,060 rows |
| 2 | Duplicate rows removed | 60 |
| 3 | Blank delivery-time records | 266 |
| 4 | Impossible delivery-time records | 23 |
| 5 | Impossible distance records | 42 |
| 6 | Final cleaned dataset | 8,734 rows |
| 7 | Distinct order dates | 28 |
| 8 | Mumbai orders | 4,349 |
| 9 | Bengaluru orders | 4,385 |
| 10 | Overall on-time delivery | 77.9025% |
| 11 | Strict 10-minute compliance | 65.0905% |
| 12 | Mean delivery time | 8.7362 minutes |
| 13 | Median delivery time | 9.0000 minutes |

These figures establish the dataset's quality, observation period, geographical coverage and overall delivery performance.

### 2.2 Part B — Bottleneck Analysis

Source: `outputs/part_b_results.txt`

| # | Verified Fact | Value |
|---|---|---:|
| 14 | Eligible cluster-time cells | 24 |
| 15 | Worst-performing cell | Andheri \| Evening |
| 16 | Andheri Evening on-time rate | 8.2627% |
| 17 | Second bottleneck | Koramangala \| Evening |
| 18 | Koramangala Evening on-time rate | 30.5785% |
| 19 | Third bottleneck | Whitefield \| Lunch |
| 20 | Whitefield Lunch on-time rate | 51.4986% |
| 21 | Lowest-performing time band | Evening |
| 22 | Evening on-time rate | 54.2256% |
| 23 | Lowest-performing category | Fruits & Vegetables |
| 24 | Category on-time rate | 62.8239% |
| 25 | Lowest-performing cluster | Andheri |
| 26 | Andheri on-time rate | 64.9351% |
| 27 | Orders in identified bottlenecks | 1,323 |

#### Statistical Tests

| Comparison | Mean A | Mean B | t-statistic | p-value | Decision |
|---|---:|---:|---:|---:|---|
| Bottleneck vs other orders | 8.1374 | 12.0907 | -52.8482 | 0.0000 (rounded) | Reject H₀ |
| Thane vs Powai | 8.2602 | 8.3104 | -0.6139 | 0.2697 | Do not reject H₀ |

The first test indicates a statistically significant difference between the compared groups. The second test does not provide sufficient evidence of a statistically significant difference between Thane and Powai.

The displayed p-value of 0.0000 is rounded and does not mean the probability is literally zero.

### 2.3 Part C — Regression and Improvement Analysis

Source: `outputs/part_c_results.txt`

#### Model Performance

| # | Verified Fact | Value |
|---|---|---:|
| 28 | Observations used in regression | 8,734 |
| 29 | Full model R² | 0.679178 |
| 30 | Final model R² | 0.679030 |
| 31 | Riders and evening peak correlation | -0.960749 |
| 32 | Items and distance correlation | -0.015816 |

#### Final Model Coefficients

| Predictor | Coefficient | p-value |
|---|---:|---:|
| Items | 0.347199 | 0.0000 (reported) |
| Distance (km) | 2.067438 | 0.0000 (reported) |
| Evening peak | 2.545428 | 0.0000 (reported) |
| Fruits & Vegetables | 1.565580 | 0.0000 (reported) |

The final model explains approximately 67.9% of the observed variation in delivery time. The coefficients represent model-estimated associations and must not be interpreted as confirmed causal effects.

#### Ranked Improvement Opportunities

| Rank | Proposed Intervention | Estimated Minutes Saved |
|---|---|---:|
| 1 | Shorter delivery radius (0.5 km) | 9,028.50 |
| 2 | Increase evening peak capacity | 7,017.75 |
| 3 | Improve Fruits & Vegetables picking | 2,960.51 |

These estimates are analytical projections, not guaranteed operational savings.

#### Additional Finding

The highest positive mean residual belongs to Andheri, at **+0.934512 minutes**.

Source: `outputs/part_c_results.txt`

This indicates that Andheri's observed delivery times were higher than the model predicted on average. It does not establish the underlying cause.


## 3. Decision Guidelines

1. **Prioritise the weakest operational areas:** Investigate cluster and time-band combinations with the lowest on-time delivery rates, particularly Andheri Evening and Koramangala Evening.

2. **Prioritise interventions using estimated impact:** Use the Part C improvement ranking as the starting point: shorter delivery radius, evening peak capacity and Fruits & Vegetables picking.

3. **Consider the strict SLA separately:** Overall on-time performance and strict 10-minute compliance are different measures. Do not treat them as interchangeable.

4. **Use statistical evidence carefully:** A statistically significant result indicates evidence of a difference, not proof of its operational cause. A non-significant result should not be presented as a confirmed difference.

5. **Interpret regression coefficients as associations:** Use model coefficients to understand relationships with delivery time, not to claim that changing a predictor will automatically produce the estimated effect.

6. **Account for geographical differences:** Evaluate city and cluster performance separately rather than assuming one intervention will have identical results everywhere.

7. **Validate recommendations before implementation:** Treat estimated savings as projections. Operations teams should conduct controlled pilots and measure actual outcomes before scaling interventions.


## 4. Guardrails

1. **PII Protection:** Never request, expose, reproduce or process personally identifiable information (PII), including customer names, phone numbers, addresses or other identifying details. Exclude such information from AI prompts and analysis.

2. **No Fabricated Evidence:** Never invent numerical values, statistical results, operational facts or missing information. Every quantitative claim must be traceable to a documented project output.

3. **No Unsupported Causation:** Never present correlation or regression associations as proof of cause and effect. Explicitly distinguish observed patterns from confirmed causes.

4. **Synthetic Data Limitation:** The dataset is synthetic and covers only 28 days. Findings should not automatically be treated as representative of actual Blinkit operations or long-term performance.

5. **Human Approval:** RAPID provides analytical recommendations only. Regional operations managers must verify findings and approve interventions before implementation.

6. **No Live Data Access:** Never claim access to live orders, delivery partners, customer records, external databases or real-time operational systems.

7. **Transparent Uncertainty:** When evidence is insufficient to explain a performance issue, explicitly state "cause unknown" rather than presenting speculation as fact.

