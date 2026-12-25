# Blinkit Delivery SLA — KPI Tree

## 1. North Star Metric

**Metric:** On-time Delivery Rate

- **Value:** 77.9025%
- **Formula:** `mean(on_time) × 100`
- **Definition:** Percentage of clean orders delivered in 10 minutes or less.
- **Source:** `outputs/part_a_results.txt`
- **Owner:** Delivery Operations Team


## 2. Influencing Metrics

### 2.1 Evening Peak Share

- **Formula:** `evening_peak_orders / rows_clean × 100`
- **Calculation:** `2757 / 8734 × 100`
- **Value:** 31.5663%
- **Owner:** Delivery Operations Team
- **Impact:** A higher evening order share may increase delivery pressure during peak hours, potentially reducing the overall on-time delivery rate.

### 2.2 Fruits & Vegetables Share

- **Formula:** `fruits_veg_orders / rows_clean × 100`
- **Calculation:** `1891 / 8734 × 100`
- **Value:** 21.6510%
- **Owner:** Category Operations Team
- **Impact:** A higher share of fruits-and-vegetables orders may change picking and handling workloads, potentially affecting delivery speed and the on-time delivery rate.

### 2.3 Mean Delivery Time

- **Formula:** `mean_delivery_min`
- **Value:** 8.7362 minutes
- **Owner:** Delivery Operations Team
- **Impact:** A reduction in mean delivery time generally indicates faster deliveries and can improve the overall on-time delivery rate.


## 3. Guardrail Metrics

### 3.1 Strict On-time Delivery Rate

- **Formula:** `mean(on_time_strict) × 100`
- **Value:** 65.0905%
- **Owner:** Delivery Quality Team
- **Risk:** Focusing only on the 10-minute threshold could hide deterioration in deliveries completed in less than 10 minutes.

### 3.2 Median Delivery Time

- **Formula:** `median_delivery_min`
- **Value:** 9.0 minutes
- **Owner:** Delivery Operations Team
- **Risk:** Focusing only on the on-time percentage could improve the number of fast deliveries while allowing the typical delivery time to worsen. Monitoring the median helps protect the typical customer experience.

### 3.3 Blank Delivery-Time Share

- **Formula:** `blank_delivery_min / rows_after_dedupe × 100`
- **Calculation:** `266 / 9000 × 100`
- **Value:** 2.9556%
- **Owner:** Delivery Data Quality Team
- **Risk:** Pressure to improve the reported on-time rate could encourage incomplete delivery-time records. Monitoring blank values helps prevent missing records from hiding delivery problems.



## 4. KPI Tree Classification

This KPI tree is descriptive because it summarizes historical delivery performance and its associated metrics. Part C extends the analysis with regression to investigate relationships between operational factors and delivery time, and estimate potential improvements.
