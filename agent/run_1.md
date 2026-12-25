# RAPID — Guided Run 1

## Experiment Environment

Fresh ChatGPT conversation.

Provided:
- agent_spec.txt (copy of `agent_spec.md`)
- grounding_pack.txt (copy of `grounding_pack.md`)

Both files contained the complete contents of their original Markdown documents.

## Initialization Prompt

Read both uploaded files completely.

Use agent_spec.txt as your operating instructions and grounding_pack.txt as your verified knowledge source.

Follow the specified role, analytical responsibilities, output format, tone and guardrails. Do not invent missing information or claim access to external data.

Confirm when you are ready.

## Evaluation Prompt

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## RAPID Response

# RAPID | Blinkit Delivery SLA Diagnostic
**Operational Assessment: Mumbai & Bengaluru**

## 1. Executive Summary

Blinkit's 10-minute delivery promise is not being achieved consistently across the analysed Mumbai and Bengaluru dataset.

The cleaned dataset contains **8,734 orders across 28 days**.

Key performance indicators:

- Overall on-time delivery: **77.90%**
- Strict 10-minute compliance: **65.09%**
- Mean delivery time: **8.74 minutes**
- Median delivery time: **9 minutes**

The difference between overall on-time delivery and strict 10-minute compliance highlights an important performance gap.

The most severe bottlenecks are concentrated in **Andheri Evening, Koramangala Evening and Whitefield Lunch**.

Three improvement opportunities emerge from the statistical modelling:

1. Shorten delivery radius.
2. Increase evening peak capacity.
3. Improve Fruits & Vegetables picking efficiency.

These interventions should be treated as priorities for operational validation, not guaranteed solutions.

---

## 2. Key Findings

### A. Geographical and time-based bottlenecks

The three weakest cluster-time combinations are:

| Priority | Cluster | Time Band | On-time Rate |
|---|---|---|---:|
| 1 | Andheri | Evening | 8.26% |
| 2 | Koramangala | Evening | 30.58% |
| 3 | Whitefield | Lunch | 51.50% |

**Andheri Evening is the most critical bottleneck**, with an on-time delivery rate of just 8.26%.

Koramangala Evening also demonstrates substantial delivery performance difficulties.

Whitefield Lunch represents a separate bottleneck, suggesting that operational challenges are not exclusively concentrated in evening periods.

### B. Broader operational weaknesses

| Operational Area | On-time Rate |
|---|---:|
| Evening time band | 54.23% |
| Fruits & Vegetables | 62.82% |
| Andheri cluster | 64.94% |

Evening operations represent the weakest time band overall.

Fruits & Vegetables is the lowest-performing product category, indicating an area requiring further operational investigation.

### C. Statistical evidence

The bottleneck-versus-other-orders comparison produced:

- t-statistic: -52.8482
- p-value: 0.0000 (rounded)

This indicates a statistically significant difference between the compared groups.

However, the comparison between Thane and Powai produced a p-value of 0.2697.

Therefore, the analysis does not provide sufficient statistical evidence of a significant difference between those two clusters.

---

## 3. Evidence and Supporting Metrics

### A. Dataset overview

| Metric | Value |
|---|---:|
| Raw records | 9,060 |
| Duplicate records removed | 60 |
| Final cleaned records | 8,734 |
| Mumbai orders | 4,349 |
| Bengaluru orders | 4,385 |
| Observation period | 28 days |

The dataset is synthetic and represents a four-week period.

### B. Regression analysis

The final regression model produced:

**R² = 0.679030**

This means the model explains approximately 67.9% of the observed variation in delivery time.

The final model identified the following associations:

| Predictor | Coefficient |
|---|---:|
| Items | +0.3472 |
| Distance (km) | +2.0674 |
| Evening peak | +2.5454 |
| Fruits & Vegetables | +1.5656 |

Distance and evening peak have particularly notable positive associations with delivery time.

However, these coefficients do not establish that changing these factors will automatically produce corresponding reductions in delivery time.

### C. Additional geographical evidence

Andheri recorded the highest positive mean residual:

**+0.934512 minutes**

This indicates that observed delivery times in Andheri were higher than the regression model predicted on average.

The underlying cause remains unknown.

---

## 4. Three Prioritised Recommendations

The following priorities follow the estimated improvement ranking from Part C.

### Priority 1 — Shorten delivery radius

**Estimated improvement: 9,028.50 minutes saved**

Reducing delivery radius by 0.5 km represents the highest estimated improvement opportunity.

Operational considerations:

- Review delivery coverage boundaries.
- Investigate whether shorter delivery distances can improve fulfilment performance.
- Evaluate feasibility separately across Mumbai and Bengaluru.
- Assess potential effects on delivery coverage and operational capacity.

**Why prioritise it?**

It has the largest estimated improvement opportunity among the three analysed interventions.

### Priority 2 — Increase evening peak capacity

**Estimated improvement: 7,017.75 minutes saved**

Evening is the weakest-performing time band, with an overall on-time rate of 54.23%.

Andheri Evening and Koramangala Evening are particularly concerning.

Operational considerations:

- Investigate evening capacity requirements.
- Review operational allocation during peak periods.
- Evaluate capacity requirements in the weakest-performing clusters.
- Conduct controlled pilots before expanding interventions.

**Why prioritise it?**

The evening period contains two of the three identified bottlenecks.

### Priority 3 — Improve Fruits & Vegetables picking

**Estimated improvement: 2,960.51 minutes saved**

Fruits & Vegetables has an on-time delivery rate of 62.82%, making it the weakest-performing product category.

Operational considerations:

- Investigate picking-related delays.
- Review category-specific fulfilment processes.
- Evaluate whether picking workflow improvements can reduce delivery time.
- Measure actual improvements through controlled testing.

**Why prioritise it?**

The category demonstrates weaker delivery performance, and the regression model identifies a positive association with delivery time.

---

## 5. Limitations and Caveats

Several limitations must be considered before implementing these recommendations.

**1. Synthetic dataset**

The analysis uses synthetic data covering only 28 days. Findings cannot automatically be generalised to actual Blinkit operations or long-term performance.

**2. Correlation is not causation**

Regression coefficients identify statistical associations, not confirmed operational causes.

**3. Estimated savings are projections**

The estimated minutes saved are analytical projections. Actual operational savings may differ.

**4. Underlying causes remain unknown**

Although Andheri demonstrates substantial underperformance, the available evidence does not establish its underlying cause.

**5. Human approval is required**

All proposed interventions require operational validation, controlled pilots and management approval before implementation.

---

### Final Operational Assessment

| Rank | Operational Priority | Estimated Minutes Saved |
|---|---|---:|
| 1 | Shorter delivery radius (0.5 km) | 9,028.50 |
| 2 | Increase evening peak capacity | 7,017.75 |
| 3 | Improve Fruits & Vegetables picking | 2,960.51 |
| | **Total estimated opportunity** | **19,006.76** |

**RAPID's conclusion:**

The analysis identifies three major areas requiring operational attention: delivery distance, evening peak capacity and Fruits & Vegetables fulfilment.

Andheri Evening and Koramangala Evening deserve particular investigation, while Whitefield Lunch represents an additional geographical and time-specific weakness.

The recommended approach is to validate the three proposed interventions through controlled operational pilots, measure actual delivery improvements and scale only those interventions that demonstrate measurable results.

**The evidence identifies where performance is breaking down and which opportunities deserve attention. It does not yet establish the exact operational causes.**

