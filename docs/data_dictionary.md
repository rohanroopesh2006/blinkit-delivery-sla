
# Blinkit Delivery SLA — Data Dictionary

| Table | Column | Meaning | Unit / Allowed Values | Owning Team | Data-Quality Risk                                                                                                                               |
|---|---|---|---|---|-------------------------------------------------------------------------------------------------------------------------------------------------|
| orders_raw | order_id | Unique identifier assigned to an order | Order ID (identifier) | Order Data Team | 60 duplicate rows were identified during cleaning, which can inflate order counts if not removed.                                               |
| orders_raw | store_id | Identifier of the store handling the order | Store ID (identifier) | Store Operations Team | Invalid or missing store IDs could cause orders to be assigned to the wrong store or excluded from store-level analysis.                        |
| orders_raw | cluster | Delivery cluster associated with the order | Cluster name (categorical) | Delivery Operations Team | 17 distinct spellings were found before standardisation, which could split the same cluster into multiple groups during analysis.               |
| orders_raw | city | City where the order was placed and delivered | City name (categorical) | City Operations Team | Incorrect or inconsistent city labels could assign orders to the wrong city and distort city-level comparisons.                                 |
| orders_raw | category | Product category associated with the order | Category name (categorical) | Category Operations Team | 10 distinct spellings were found before standardisation, which could split the same category into multiple groups during analysis.              |
| orders_raw | order_ts | Date and time when the order was placed | Timestamp (date and time) | Order Data Team | Invalid or incorrectly formatted timestamps could place orders in the wrong date or time band, distorting peak-hour analysis.                   |
| orders_raw | items | Number of items included in the order | Positive integer (item count) | Order Operations Team | Zero, negative or incorrectly recorded item counts could distort workload analysis and comparisons between order sizes.                         |
| orders_raw | distance_km | Distance between the store and the delivery location | Kilometres (km) | Delivery Operations Team | 42 impossible values above 10 km were identified, which could distort distance-based delivery analysis.                                         |
| orders_raw | riders_per_open_order | Number of available riders relative to open orders | Numeric ratio (riders per open order) | Delivery Operations Team | Incorrect or missing values could misrepresent rider availability and distort analysis of delivery capacity.                                    |
| orders_raw | delivery_min | Time taken to deliver an order | Minutes | Delivery Operations Team | 266 blank values and 23 impossible values above 90 minutes were identified, which could distort delivery-time and on-time performance analysis. |

