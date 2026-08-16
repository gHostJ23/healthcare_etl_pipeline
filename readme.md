# Healthcare Metrics ETL Pipeline

An offline, automated ETL (Extract, Transform, Load) proof-of-concept pipeline built in Python to aggregate and analyze remote member engagement metrics. 

This project was developed as an architectural simulation to demonstrate how to eliminate manual data entry bottlenecks between disparate enterprise healthcare platforms (telephony logs and EHRs) while strictly adhering to HIPAA compliance protocols for localized data processing.

## The Simulated Scenario
In highly regulated corporate healthcare environments, telephonic routing logs (like Five9) and electronic health record interactions (like Epic) often exist in siloed databases. This project simulates the resolution of a common administrative bottleneck: programmatically aggregating Key Performance Indicators (KPIs) - such as total outbound dials, unique members reached, and enrollment conversion rates - without relying on manual spreadsheet cross-referencing. 

## The Proof of Concept
This standalone, offline Python application serves as a proof-of-concept for automating clinical reporting workflows. It utilizes the `pandas` data manipulation library to programmatically ingest raw CSV exports from both simulated platforms, clean the data, calculate relational KPIs based on specific patient identifiers (AHM numbers), and output a mathematically accurate weekly summary report. 

## Technology Stack
* **Language:** Python 3.x
* **Libraries:** `pandas` (Data manipulation), `datetime`, `random`, `uuid`
* **Architecture:** Localized ETL Pipeline, Relational Data Abstraction

## Data Security & HIPAA Compliance (Mock Environment)
**Note on Protected Health Information (PHI):** To strictly adhere to HIPAA regulations and internal IT data governance policies, this script is designed to never interface with live patient APIs or external cloud frameworks. 

The repository includes a `generate_mock_data.py` script. This generator fabricates synthetic CSV datasets that perfectly mirror the strict column schemas of standard telephony and EHR exports, including the generation of synthetic AHM Member IDs. This allows the 1:1 relational data aggregation logic to be safely tested and validated in a completely localized environment without exposing real PHI.

## Setup and Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/gHostJ23/healthcare_etl_pipeline.git
   cd healthcare_etl_pipeline
   ```

2. **Install dependencies:**
   Ensure Python is installed, then install the required data analysis library:
   ```bash
   pip install pandas
   ```

3. **Generate the mock environment data:**
   Run the synthetic data generator to create the HIPAA-compliant, relational CSV files (`mock_five9_export.csv` and `mock_epic_export.csv`).
   ```bash
   python generate_mock_data.py
   ```

4. **Execute the ETL pipeline:**
   Run the aggregation script to ingest the CSV files, abstract the unique member data, calculate the metrics, and generate the final `weekly_productivity_report.txt` deliverable.
   ```bash
   python aggregate_metrics.py
   ```