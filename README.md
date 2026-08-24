# Data Analysis Project

## Overview
This repository contains a **Python data analysis script** that reads customer churn data from an Excel workbook (`customer_churn_data_raw.xlsx`) and performs a series of preprocessing steps followed by several visualizations. The visualizations give insights into:
- Distribution of monthly charges
- Plan‑type breakdown
- Correlation heatmap of numeric features
- Relationships between charges, churn score, and plan type
- CLTV distribution per plan type
- Gender distribution
- Additional violin, pair‑plot, scatter, and box plots

## Dataset
The script expects the Excel file `customer_churn_data_raw.xlsx` with three worksheets:
- `db_customer`
- `db_subscription`
- `db_support`
The workbook should be placed in the same directory as `main.py`.

## Prerequisites
- Python 3.9+ (tested with 3.11)
- Virtual environment (recommended) located in `.venv`
- Required Python packages:
  ```
  numpy
  pandas
  seaborn
  matplotlib
  openpyxl  # for pandas to read .xlsx files
  ```
You can install them with:
```bash
python -m venv .venv
# Activate:
# Windows PowerShell
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```
*(A `requirements.txt` can be generated with `pip freeze > requirements.txt` after installing the packages.)*

## How to Run
1. Activate the virtual environment:
   ```
   # Windows PowerShell
   .\\.venv\\Scripts\\Activate.ps1
   ```
2. Execute the script:
   ```bash
   python main.py
   ```
   The script will:
   - Load and clean the data
   - Merge the three tables on `customerid`
   - Print column names and some summary statistics
   - Display a series of Matplotlib/Seaborn charts (one after another). Close each figure window to continue to the next.

## Visualizations
The script generates the following figures (displayed sequentially):
1. **Histogram** of `monthly_charges`
2. **Bar plot** of `plan_type` counts
3. **Correlation heatmap** of all numeric columns
4. **Scatter plot** – `monthly_charges` vs `churn_score` (colored by `plan_type`)
5. **Box plot** – `cltv` distribution per `plan_type`
6. **Count plot** – gender distribution
7. **Violin plot** – `monthly_charges` distribution per `plan_type`
8. **Pairplot** – pairwise relationships of numeric features

## Notes & Future Work
- The script uses `sns.countplot(..., palette='viridis')` without a `hue` argument, which raises a **FutureWarning** in newer Seaborn versions. The warning does not affect the output but can be silenced by adding `hue='plan_type'` or removing the `palette` argument.
- Additional visualizations (e.g., time‑series analysis of subscription dates) could be added.
- Exporting the plots to PNG files instead of showing them interactively may be useful for reporting.

## License
This is a personal demonstration project. Feel free to reuse or adapt the code for your own analyses.
