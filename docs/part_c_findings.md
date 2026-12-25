# Part C: Findings and Recommendations

## 1. Priority-Ordered Interventions
| Rank | Proposed intervention | Estimated minutes saved |
|---|---|---:|
| 1 | Shorter delivery radius (0.5 km reduction) | 9,028.50 |
| 2 | Evening peak capacity improvement | 7,017.75 |
| 3 | Fruits & Vegetables picking improvement | 2,960.51 |

## 2. Evidence Supporting the Interventions

| Intervention | Supporting evidence |
|---|---|
| Shorter delivery radius | Distance has a positive regression coefficient of 2.0674 minutes per km. Reducing the radius by 0.5 km gives the highest estimated savings of 9,028.50 minutes. |
| Evening peak capacity | Evening peak has a positive coefficient of 2.5454 minutes. Part B identified Andheri Evening (8.26%) and Koramangala Evening (30.58%) as two of the worst-performing cluster-time combinations. |
| Fruits & Vegetables picking | Fruits & Vegetables has a positive coefficient of 1.5656 minutes. Its on-time delivery rate in Part B was only 62.82%, compared with approximately 82% for other major categories. |

## 3. Full Model vs Final Model

The full regression model included `riders_per_open_order` alongside the other four predictors. However, its correlation with `evening_peak` was -0.9607, indicating very strong multicollinearity. In the full model, the riders coefficient was 0.2662, while the evening peak coefficient was 2.7852.

To reduce the multicollinearity issue, `riders_per_open_order` was removed from the final model. The final model achieved an R² of 0.67903, compared with 0.67918 for the full model. This very small difference indicates that removing the highly correlated predictor had almost no effect on the model's explanatory power.

The final model is therefore preferred because it is simpler and avoids interpreting two strongly correlated predictors as though they provide independent information.

## 4. Residual Analysis

Residuals represent the difference between actual and predicted delivery times. A positive residual means actual delivery took longer than the model predicted, while a negative residual means delivery was faster than predicted.

Andheri recorded the highest mean residual at +0.9345 minutes. It was also the only cluster with a mean residual greater than +0.5 minutes.

This suggests that the final regression model consistently underpredicts delivery time in Andheri compared with the other clusters. The result makes Andheri a priority for further operational investigation.

However, the residual does not identify the exact cause of the delay. Further investigation into local traffic, store operations and rider availability would be necessary.

## 5. A/B Experiment Design

### Objective
Test whether reducing the delivery radius by 0.5 km improves delivery times.

### Control Group (A)
Orders handled using the existing delivery radius and current operational process.

### Test Group (B)
Orders handled using a delivery radius reduced by 0.5 km.

### Primary Success Metric
Mean delivery time in minutes.

### Hypotheses

H0 (Null Hypothesis): There is no significant difference in mean delivery time between the control and test groups.

H1 (Alternative Hypothesis): The test group has a significantly lower mean delivery time than the control group.

### Significance Level
Alpha = 0.05.

### Experiment Method
Randomly assign eligible orders to either the control or test group. Keep other operational conditions as similar as possible.

Compare the mean delivery times between both groups after the experiment. If the test group shows a statistically significant reduction in delivery time, the intervention can be considered effective.

## 6. Limitations of the Analysis

1. **Synthetic data:** The analysis uses a synthetic dataset and does not represent actual Blinkit operational records or performance.

2. **Regression limitations:** The regression coefficients indicate associations between predictors and delivery time. They do not necessarily establish causal relationships.

3. **Estimated savings:** The intervention savings are model-based estimates under the assumptions specified in the analysis. They are not guaranteed real-world savings and should be validated through operational experiments.
