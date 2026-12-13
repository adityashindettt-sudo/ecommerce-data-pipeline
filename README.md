
# E-Commerce Data Engineering Pipeline

## Project Overview
An end-to-end data engineering project using
the Brazilian Olist E-Commerce dataset.

## Technologies Used
- Python
- Pandas
- PostgreSQL
- SQL
- Git and GitHub

## Planned Technologies
- Apache Airflow
- Power BI
- Docker

## Dataset
- Source: Kaggle (Olist)
- Total CSV Files: 9
- Total Records: 1,550,922
- Dataset Size: Approximately 120 MB

## Project Progress
- [x] Environment Setup
- [x] Data Extraction
- [x] PostgreSQL Connection
- [ ] Data Cleaning
- [ ] Data Transformation
- [ ] Database Loading
- [ ] SQL Analysis
- [ ] Power BI Dashboard
- [ ] Pipeline Automation

## Dataset Source
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce


## Day 2: Data Exploration, Cleaning and Validation

### Tasks Completed

- Explored 9 Olist e-commerce datasets.
- Analyzed missing values and duplicate records.
- Standardized column names and text values.
- Converted date columns into datetime format.
- Standardized ZIP codes.
- Removed selected duplicate records.
- Implemented 10 data validation checks.
- Generated automated data quality reports.

### Data Cleaning Results

| Metric | Result |
|---|---:|
| Total Datasets | 9 |
| Original Records | 1,550,922 |
| Cleaned Records | 1,289,091 |
| Removed Records | 261,831 |
| Validation Checks | 10 |
| Passed Checks | 10 |
| Warnings | 0 |

### Run Day 2 Pipeline

```bash
python src/explore.py
python src/clean.py
python src/validate.py
```

### Generated Reports

- data_quality_report.csv
- column_quality_report.csv
- cleaning_report.csv
- validation_report.csv

### Status

Data exploration, cleaning and selected business
validation checks completed successfully.
