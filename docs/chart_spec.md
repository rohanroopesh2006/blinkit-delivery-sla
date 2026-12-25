# Blinkit Delivery SLA — Chart Specification

## 1. Purpose

This document specifies three visualisations designed to communicate delivery SLA performance across Mumbai and Bengaluru.

The charts focus on identifying delivery bottlenecks, comparing operational performance and explaining the relationship between delivery conditions and delivery time.

All chart values must be derived from verified project outputs. Visualisations must present comparisons honestly, use clear units and avoid implying causation where the analysis establishes only an association.

## 2. Chart 1 — SLA Bottlenecks by Operational Cell

**Analytical question:** Which cluster and time-band combinations have the lowest on-time delivery rates?

**Chart type:** Horizontal bar chart — comparison.

**Data source:** `outputs/part_b_results.txt`

**Axes:**
- Y-axis: Operational cell (cluster + time band).
- X-axis: On-time delivery rate (%).

**Values:**

| Operational Cell | On-time Delivery Rate |
|---|---:|
| Andheri — Evening | 8.2627% |
| Koramangala — Evening | 30.5785% |
| Whitefield — Lunch | 51.4986% |

**Visual rules:**
- Start the X-axis at zero to avoid exaggerating differences.
- Use a consistent percentage scale from 0% to 100%.
- Use a colourblind-friendly sequential palette, with darker saturation representing lower performance.
- Avoid rainbow colours.
- Keep bar lengths proportional to the actual percentages; no truncated baseline or misleading scaling.

**Interpretation:** Andheri Evening is the most severe bottleneck, followed by Koramangala Evening and Whitefield Lunch. These are the three lowest-performing eligible operational cells in the supplied analysis.

## 3. Chart 2 — Distance and Delivery Time

**Analytical question:** How is delivery distance associated with delivery time?

**Chart type:** Scatter plot with a fitted regression trend line — relationship.

**Data source:** `outputs/part_c_regression.csv` and `outputs/part_c_results.txt`.

**Axes:**
- X-axis: Delivery distance (kilometres).
- Y-axis: Delivery time (minutes).

**Verified model values:**

| Metric | Value |
|---|---:|
| Distance coefficient | 2.0674 |
| Distance coefficient p-value | 0.0000 (rounded) |
| Final model R² | 0.6790 |
| Model observations | 8,734 |

**Visual rules:**
- Start both axes at zero where the displayed data range permits a meaningful comparison.
- Use a consistent, readable scale without distorting the relationship.
- Use a colourblind-friendly single-hue palette for observations.
- Use a contrasting but accessible line style for the regression trend.
- Avoid rainbow colours and unnecessary visual effects.

**Interpretation:** The regression model estimates an association of approximately 2.07 additional delivery minutes per kilometre, holding the other included predictors constant. The model explains approximately 67.90% of the observed variation in delivery time.

**Caveat:** This is a statistical association, not proof that distance alone causes delivery delays. The regression coefficient is an adjusted model estimate, not necessarily the slope of a simple scatter-plot trend line.

## 4. Chart 3 — Delivery Time Distribution

**Analytical question:** How are delivery times distributed across the cleaned dataset?

**Chart type:** Histogram — distribution.

**Data source:** `outputs/part_c_regression.csv` and `outputs/part_a_results.txt`.

**Axes:**
- X-axis: Delivery time (minutes).
- Y-axis: Number of orders (frequency).

**Verified summary values:**

| Metric | Value |
|---|---:|
| Cleaned observations | 8,734 |
| Mean delivery time | 8.7362 minutes |
| Median delivery time | 9.0000 minutes |

**Visual rules:**
- Start the frequency axis at zero.
- Use consistent delivery-time intervals (bins) across the chart.
- Use a colourblind-friendly single-hue palette.
- Avoid rainbow colours and unnecessary visual effects.
- Clearly label the bin width and frequency units.

**Interpretation:** The mean delivery time is approximately 8.74 minutes, while the median is 9 minutes. The histogram will show how individual delivery times are spread around these summary values and whether unusually long deliveries form a noticeable tail.

**Caveat:** The mean and median alone do not reveal the full distribution. The histogram must be generated from the actual order-level delivery-time observations.

## 5. Dashboard Layout

The dashboard will use a simple three-chart layout:

| Position | Visualisation | Purpose |
|---|---|---|
| Top — full width | SLA Bottlenecks by Operational Cell | Highlight the worst-performing operational cells. |
| Bottom left | Distance and Delivery Time | Show the relationship between delivery distance and delivery time. |
| Bottom right | Delivery Time Distribution | Show the overall distribution of delivery times. |

### 5.1 Dashboard Filters

Provide the following interactive filters:

- **City:** Mumbai or Bengaluru.
- **Cluster:** Individual operational clusters.
- **Time Band:** Lunch or Evening.
- **Product Category:** Individual product categories.

Filters should update the relevant charts consistently. The dashboard should also provide a reset option to restore the complete dataset view.

### 5.2 Reader Filter

The primary reader is a regional operations director.

The dashboard should prioritise:
1. Identifying the most severe SLA bottlenecks.
2. Comparing performance across operational areas.
3. Understanding delivery-time patterns.
4. Supporting decisions about where operational improvements should be investigated first.

Technical details such as regression coefficients and statistical significance should be available as supporting information rather than dominating the main dashboard.

## 6. Data Integrity and Visualisation Principles

- All displayed figures must match the committed project outputs.
- Percentage charts must use clearly labelled percentage scales.
- Bar charts must use honest baselines.
- Colours must remain distinguishable for colourblind readers.
- Visualisations must not imply causation from statistical association.
- Missing or unavailable values must not be fabricated.

## 7. Lie Factor and Colour Consistency

### Lie Factor

The visual size of a displayed effect must remain proportional to the underlying numerical difference.

- **Chart 1:** Use a zero-based percentage axis from 0% to 100%. Bar lengths must represent the actual on-time percentages.
- **Chart 2:** Use clearly labelled numerical axes and avoid distorted aspect ratios that exaggerate the relationship.
- **Chart 3:** Use a zero-based frequency axis and consistent histogram bin widths.

No chart should visually exaggerate or minimise an observed difference.

### Colour Strategy

- Use hue to distinguish categories where multiple categories are displayed.
- Use saturation to represent ordered magnitude, such as delivery performance.
- Choose colourblind-friendly combinations.
- Avoid rainbow palettes and relying on colour alone to communicate meaning.

