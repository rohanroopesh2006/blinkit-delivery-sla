# blinkit-delivery-sla
Blinkit 10-minute SLA Diagnostic - Business Analytics Capstone

## Project Overview

Blinkit's 10-minute delivery promise is a critical part of its quick-commerce model. However, maintaining consistent delivery performance across different cities, operational clusters and time periods presents several challenges.

This project analyses delivery performance across Mumbai and Bengaluru using a structured Business Analytics workflow involving data cleaning, exploratory analysis, statistical hypothesis testing and regression modelling.

The objective is to identify where delivery performance falls short, investigate the operational patterns associated with delays, and prioritise potential improvements using evidence from the analysed dataset.

The project also introduces **RAPID (Routing Analytics & Performance Intelligence for Deliveries)**, an AI-assisted analytical co-pilot designed to interpret verified project findings and communicate actionable operational recommendations.

## Project Objectives

The project aims to:

1. **Clean and validate data:** Identify duplicates, missing values, inconsistent labels and invalid records to prepare a reliable dataset.
2. **Identify delivery bottlenecks:** Examine performance across cities, clusters, time bands and product categories.
3. **Apply statistical analysis:** Use hypothesis testing and regression modelling to investigate delivery-time patterns and relationships.
4. **Prioritise improvements:** Estimate potential operational improvement opportunities and rank them using analytical evidence.
5. **Develop an AI analytical agent:** Build RAPID to interpret verified findings, communicate recommendations and maintain evidence-based reasoning.

## Dataset

The project uses a synthetic quick-commerce delivery dataset covering operations across two Indian cities:

- **Mumbai**
- **Bengaluru**

### Dataset Characteristics

| Attribute | Description |
|---|---|
| Original records | 9,060 |
| Cleaned records | 8,734 |
| Observation period | 28 days |
| Cities | Mumbai and Bengaluru |
| Data type | Synthetic delivery-order data |

The dataset contains operational information used to analyse delivery times, delivery distances, order characteristics, operational clusters and time periods.

**Note:** The dataset is synthetic and is intended for analytical and educational purposes. Its findings should not be interpreted as verified measurements of actual Blinkit operations.

## Project Methodology

The analysis follows a four-stage workflow.

### Part A — Data Cleaning and Validation

- Inspected the raw dataset for duplicates, missing values and invalid records.
- Standardised inconsistent cluster and product-category labels.
- Applied median imputation where required.
- Generated a cleaned dataset and calculated baseline delivery performance metrics.

### Part B — Exploratory Analysis and Bottleneck Identification

- Compared delivery performance across cities, operational clusters, time bands and product categories.
- Identified the three lowest-performing eligible operational cells.
- Conducted statistical hypothesis tests to investigate differences in delivery performance. Only operational cells containing at least 150 orders were considered.
- Only operational cells containing at least 150 orders were considered for this comparison.

### Part C — Statistical Modelling and Improvement Prioritisation

- Investigated correlations between operational variables.
- Developed and evaluated regression models to understand delivery-time relationships.
- Analysed cluster-level residuals.
- Estimated and ranked three potential operational improvement opportunities.

### Part D — AI Agent and Business Communication

- Designed RAPID, an evidence-grounded analytical co-pilot.
- Compared an unguided baseline response against a guided agent response.
- Verified numerical claims and documented unsupported interpretations.
- Prepared chart specifications and an executive memo to communicate findings.

## Project Structure

```text
blinkit-delivery-sla/
│
├── agent/
│   ├── agent_spec.md
│   ├── grounding_pack.md
│   ├── baseline_run.md
│   ├── run_1.md
│   └── verification_log.md
│
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
│
├── data/
│   └── orders_raw.csv
│
├── docs/
│   ├── chart_spec.md
│   ├── data_dictionary.md
│   ├── executive_memo.md
│   ├── kpi_tree.md
│   ├── part_b_findings.md
│   └── part_c_findings.md
│
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_band_table.csv
│   ├── part_b_category_table.csv
│   ├── part_b_cell_table.csv
│   ├── part_b_cluster_table.csv
│   ├── part_b_results.txt
│   ├── part_c_regression.csv
│   ├── part_c_residual_by_cluster.csv
│   └── part_c_results.txt
│
├── generate_data.py
├── helpers.py
├── README.md
└── requirements.txt
```

### Directory Description

| Directory / File | Purpose |
|---|---|
| `agent/` | RAPID specification, grounding information and evaluation records. |
| `code/` | Python scripts for Parts A, B and C. |
| `data/` | Raw delivery-order dataset. |
| `docs/` | Project documentation, findings, chart specifications and executive memo. |
| `outputs/` | Results, analytical tables and dataset fingerprint. |
| `generate_data.py` | Dataset generation script. |
| `helpers.py` | Shared project helper functions. |
| `requirements.txt` | Python dependencies. |

### Directory Description

| Directory / File | Purpose |
|---|---|
| `agent/` | RAPID specification, grounding information and evaluation records. |
| `code/` | Project analysis scripts. |
| `data/` | Raw delivery-order dataset. |
| `docs/` | Chart specifications and executive memo. |
| `outputs/` | Results generated during Parts A, B and C. |
| `generate_data.py` | Dataset generation script. |
| `helpers.py` | Shared project helper functions. |
| `requirements.txt` | Python dependencies. |

## Key Findings

### Overall Delivery Performance

- Cleaned dataset: **8,734 orders**.
- Overall on-time delivery: **77.90%**.
- Strict 10-minute compliance: **65.09%**.
- Mean delivery time: **8.74 minutes**.

### Major Operational Bottlenecks

The three lowest-performing eligible operational cells were:

| Operational Cell | On-Time Delivery |
|---|---:|
| Andheri — Evening | 8.26% |
| Koramangala — Evening | 30.58% |
| Whitefield — Lunch | 51.50% |

### Regression Model

The final regression model achieved an R² of approximately 0.6790, indicating that the model explains approximately 67.90% of the variation in delivery time within the analysed dataset.

The model identified positive associations between delivery time and:
- Delivery distance.
- Evening peak periods.
- Fruits & Vegetables orders.
- Number of items.

### Estimated Improvement Opportunities

| Priority | Proposed Intervention | Estimated Minutes Saved |
|---|---|---:|
| 1 | Shorter delivery radius | 9,028.50 |
| 2 | Evening peak capacity | 7,017.75 |
| 3 | Fruits & Vegetables picking improvements | 2,960.51 |

These estimates represent model-based opportunities, not guaranteed savings or proven causal effects.

## RAPID — AI Analytical Co-pilot

**RAPID (Routing Analytics & Performance Intelligence for Deliveries)** is an AI-assisted analytical co-pilot developed as part of this project.

Its purpose is to interpret verified findings from Parts A, B and C and translate them into structured operational insights.

### Capabilities

- Identify delivery SLA bottlenecks.
- Compare performance across operational clusters and time bands.
- Interpret statistical tests and regression findings.
- Prioritise potential operational improvements.
- Communicate findings through structured business recommendations.

### Design and Evaluation

RAPID was designed using:
- A formal agent specification.
- A verified grounding pack containing project findings.
- Defined autonomy boundaries and analytical guardrails.
- Baseline and guided response experiments.
- A verification log documenting factual accuracy and unsupported claims.

### Autonomy Level

**Level 2 — Co-pilot**

RAPID assists human decision-makers but cannot independently execute operational changes or access live Blinkit systems.

### Limitations

- Relies exclusively on information supplied in its conversation.
- Has no external tools or live operational integrations.
- Cannot independently verify real-world Blinkit performance.
- Its recommendations require human review and approval.

## Limitations

The findings and recommendations in this project should be interpreted within the following limitations:

1. **Synthetic dataset:** The analysis uses synthetic delivery-order data and does not represent verified internal Blinkit operational records.
2. **Limited observation period:** The dataset covers 28 days, which may not capture longer-term operational patterns or seasonal variations.
3. **Correlation versus causation:** Statistical relationships and regression coefficients do not independently establish causal relationships.
4. **Estimated improvements:** The calculated intervention savings are model-based estimates, not guaranteed operational outcomes.
5. **Unknown operational causes:** The available dataset identifies performance gaps but cannot conclusively establish their underlying operational causes.
6. **No live integrations:** RAPID cannot access live delivery systems, external databases or real-time operational information.

Further validation using actual operational data would be necessary before implementing any proposed intervention.

## Installation and Setup

### Prerequisites

- Python 3 and a version compatible with the dependencies listed in requirements.txt.
- Git.
- A code editor such as PyCharm or VS Code.

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd blinkit-delivery-sla
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell:**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Generate the Dataset

```bash
python generate_data.py
```

This generates the synthetic delivery-order dataset using a fixed random seed and writes 9,060 records to data/orders_raw.csv. Running the script again overwrites the existing file with the reproducible generated dataset.

### 5. Run the Analysis

The analysis scripts are organised inside the `code/` directory. Execute the relevant scripts in the order of Parts A, B and C.

Refer to the project files and their documentation for the specific execution sequence.

## Project Status

**Status: Analytical development and documentation completed.**

The project covers:
- Data cleaning and validation.
- Exploratory analysis and bottleneck identification.
- Statistical hypothesis testing.
- Regression modelling and improvement prioritisation.
- AI agent specification and evaluation.
- Chart specifications and executive reporting.

The repository represents an educational Business Analytics capstone project. Its findings and recommendations are intended for analytical demonstration and require validation against real operational data before practical implementation.



