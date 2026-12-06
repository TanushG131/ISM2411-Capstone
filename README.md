# Small-Business Loan Portfolio Analysis

**Capstone Presentation Video:** [Watch my presentation on YouTube](https://www.youtube.com/watch?v=aqRe9TamyNI)

## Project Overview

This project analyzes a dataset containing 5,000 small-business loan records. The goal is to examine loan performance, identify patterns in borrower risk, and understand how profitability varies across different industries.

The analysis was completed using Python, pandas, and matplotlib.

## Dataset

The original dataset is `data/capstone_finance.csv`.

It contains information about:

- Loan ID
- Application date
- Industry
- Region
- Loan amount
- Interest rate
- Loan term
- Credit score
- Number of employees
- Loan status
- Profit

## Data Cleaning

The dataset was cleaned before analysis. The cleaning process included:

- Standardizing column names.
- Removing records with missing or invalid application dates.
- Converting loan amounts and profits into numeric values.
- Removing invalid loan amounts and impossible employee counts.
- Filling missing credit scores with the median.
- Replacing missing regions with "Unknown".
- Correcting inconsistent industry names and formatting.
- Removing duplicate records.

After cleaning, the dataset contained **4,856 records**.

## Business Questions

### Question 1: How does credit score affect loan default rates?

Borrowers were divided into credit score groups, and the default rate was calculated for each group.

**Finding:** Borrowers with credit scores below 600 had a default rate of 27.80%, compared to 3.23% for borrowers with scores between 750 and 850.

Chart: `charts/question1_default_rate.png`

### Question 2: Which industries generate the highest and lowest profits?

Total and average profit were calculated for each industry.

**Finding:** Technology generated the highest total profit at $1,916,837.68, while Restaurants recorded the largest total loss at $4,511,950.03.

Chart: `charts/question2_industry_profit.png`

### Question 3: How are interest rates and profitability related across credit score groups?

Average interest rates and average profit were compared across credit score groups.

**Finding:** Borrowers with credit scores below 600 paid an average interest rate of 14.38% but generated an average loss of $5,725.67 per loan. Borrowers with scores between 750 and 850 paid an average interest rate of 7.19% and generated an average profit of $2,007.50 per loan.

Chart: `charts/question3_interest_vs_profit.png`

## Project Files

- `capstone_tanush.py` - Main Python analysis script.
- `explore_data.py` - Initial dataset exploration.
- `data/capstone_finance.csv` - Original dataset.
- `data/clean_data.csv` - Cleaned dataset.
- `charts/` - Visualizations created from the analysis.
- `capstone_report.pdf` - Final project report.

## How to Run the Project

1. Make sure Python is installed.

2. Install the required libraries:

   ```bash
   pip install pandas matplotlib
   ```

3. Open a terminal in the project folder.

4. Run the main script:

   ```bash
   python capstone_tanush.py
   ```

The script performs the data cleaning and analysis, generates the charts, and saves the cleaned dataset.

## Conclusion

The analysis shows that credit scores are strongly associated with loan default rates and profitability. It also reveals significant differences in profitability across industries. These findings can help illustrate the importance of evaluating borrower risk and understanding industry performance when analyzing a small-business loan portfolio.
