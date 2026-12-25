# Part B: Where the Promise Breaks

## A. Three Bottleneck Patterns
The three worst-performing cells are Andheri | Evening, Koramangala | Evening, and Whitefield | Lunch. Their on-time delivery percentages are 8.2627%, 30.5785%, and 51.4986%, respectively.

The fourth-lowest cell is Powai | Evening, with an on-time percentage of 70.1717%. This is 61.9090 percentage points higher than the first bottleneck, 39.5932 percentage points higher than the second, and 18.6731 percentage points higher than the third. This highlights the substantial performance gap between the three identified bottlenecks and even the next-lowest-performing cell.

## B. Lowest-Performing Band, Category and Cluster
The Evening band has the lowest on-time delivery percentage at 54.2256%. Among categories, Fruits & Vegetables performs worst, with an on-time percentage of 62.8239%. At the cluster level, Andheri has the lowest on-time percentage at 64.9351%.

However, cluster-level averages alone can hide important performance differences. For example, Andheri's overall on-time percentage is 64.9351%, but its Evening cell performs much worse at only 8.2627%. This shows why examining the combination of cluster and time band is important.

## C. Boundary and Metric Definitions
The regular on-time delivery metric counts orders delivered in 10 minutes or less (delivery_min <= 10), whereas the strict on-time metric counts orders delivered in less than 10 minutes (delivery_min < 10). The regular on-time delivery rate is 77.9025%, while the strict on-time delivery rate is 65.0905%.

This distinction matters because orders delivered in exactly 10 minutes are included in the regular metric but excluded from the strict metric. Therefore, the boundary condition must be explicitly defined to avoid ambiguity when calculating and interpreting delivery performance.

## D. Statistical Test 1: Bottleneck vs Other Orders
The first Welch's t-test compares the mean delivery time of orders outside the three bottleneck cells (Group A) with orders inside those cells (Group B).

The null hypothesis (H0) states that the mean delivery time of Group A is greater than or equal to Group B. The alternative hypothesis (H1) states that Group A has a lower mean delivery time than Group B.

At a significance level of 0.05, the test produced a t-statistic of -52.8482 and a one-tailed p-value of 0.0000 (rounded to four decimal places). Therefore, we reject H0. The mean delivery times were 8.1374 minutes for Group A and 12.0907 minutes for Group B.

A Type I error would mean concluding that orders outside the bottleneck cells are faster on average when, in reality, they are not. Because the three bottleneck cells were selected using the same data being tested, the usual p-value may overstate the strength of the evidence. A pre-planned comparison using independently selected data would provide a more reliable statistical assessment.

## E. Statistical Test 2: Thane vs Powai
The second Welch's t-test compares the mean delivery time of orders in Thane (Group A) with orders in Powai (Group B).

The null hypothesis (H0) states that the mean delivery time in Thane is greater than or equal to that in Powai. The alternative hypothesis (H1) states that the mean delivery time in Thane is lower than that in Powai.

At a significance level of 0.05, the test produced a t-statistic of -0.6139 and a one-tailed p-value of 0.2697. Since the p-value is greater than 0.05, we fail to reject H0. There is insufficient statistical evidence to conclude that Thane has a lower mean delivery time than Powai.

A Type II error would mean failing to identify a genuine difference when one actually exists. Failing to reject H0 does not prove that Thane and Powai have equal delivery times.

## F. Limitations and Possible Lurking Variables
The cell-level analysis identifies where delivery performance is poor, but it does not explain why the performance is poor. The observed relationship between a particular cluster and time band and its on-time delivery rate does not establish causation.

Possible lurking variables include traffic congestion, rider availability, weather conditions, order complexity and store preparation time. These factors could influence delivery performance and may help explain the differences between cells. Further investigation would be required to establish their individual effects.




