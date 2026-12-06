
"""
ISM2411 Capstone — Small-Business Loan Portfolio Analysis
Author: Tanush Gangadhara
Date: December 6, 2026

Business Questions:
  1. How does the default rate change as credit scores fall?
  2. Which industries make the bank money, and which lose it?
  3. Do riskier borrowers pay enough extra interest to cover the losses?

AI Disclosure: ChatGPT was used for Python syntax assistance
and code troubleshooting.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ── 1. LOAD ───────────────────────────────────────────────────

DATA_FILE = "data/capstone_finance.csv"

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())

df.info()

print(df.isnull().sum())


# ── 2. CLEAN ──────────────────────────────────────────────────

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("Standardized columns:")
print(df.columns.tolist())


# Drop rows missing essential identifiers
# Reason: application dates are necessary for time-based loan analysis

df = df.dropna(subset=["application_date"])


# Parse application_date — coerce bad dates to NaT
df["application_date"] = pd.to_datetime(
    df["application_date"], errors="coerce"
)

# Remove dates that could not be parsed
# Reason: invalid dates cannot be used for time-based analysis

df = df.dropna(subset=["application_date"])


# Fix loan_amount: strip "$" and ",", convert to float

df["loan_amount"] = df["loan_amount"].str.replace(
    "$", "", regex=False
)

df["loan_amount"] = df["loan_amount"].str.replace(
    ",", "", regex=False
).astype(float)


# Fix profit: strip "$" and ",", convert to float

df["profit"] = df["profit"].str.replace(
    "$", "", regex=False
)

df["profit"] = df["profit"].str.replace(
    ",", "", regex=False
).astype(float)


# Exclude negative loan amounts
# Reason: loan amounts represent money borrowed and cannot be negative

df = df[df["loan_amount"] >= 0]


# Keep negative profits
# Reason: negative profits represent financial losses associated with defaults


# Remove impossible values that describe() reveals
# Reason: 9999 appears to be an invalid employee-count placeholder

df = df[df["employees"] != 9999]


# Fill missing credit scores with the median
# Reason: retaining these loans is useful, and the median limits
# the influence of unusually high or low scores

df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)


# Fill missing regions with Unknown
# Reason: keeping these loans preserves financial information
# without incorrectly guessing their geographic region

df["region"] = df["region"].fillna("Unknown")


# Fix industry formatting: remove extra spaces and standardize capitalization

df["industry"] = df["industry"].str.strip().str.title()
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

print("\nIndustry categories to inspect:")
print(df["industry"].value_counts())


# Standardize region and loan status formatting

df["region"] = df["region"].str.strip().str.title()

df["loan_status"] = df["loan_status"].str.strip().str.title()


# Remove exact duplicate rows
# Reason: duplicate records would cause loans and profits to be counted twice

duplicates = df.duplicated().sum()

print("\nDuplicate rows found:", duplicates)

df = df.drop_duplicates()

print("Clean shape:", df.shape)


# ── 3. DERIVED COLUMNS ────────────────────────────────────────

# Extract month and quarter from application_date

df["month"] = df["application_date"].dt.month

df["quarter"] = df["application_date"].dt.quarter


# Group borrowers into credit score ranges

df["credit_score_group"] = pd.cut(
    df["credit_score"],
    bins=[0, 599, 649, 699, 749, 850],
    labels=[
        "Below 600",
        "600-649",
        "650-699",
        "700-749",
        "750-850"
    ]
)


# ── 4. DESCRIPTIVE SUMMARY ────────────────────────────────────

print("\nDescriptive statistics (clean):")

print(df.describe())


print("\nProfit by region:")

print(
    df.groupby("region")["profit"]
    .sum()
    .sort_values(ascending=False)
)


print("\nLoan status distribution:")

print(df["loan_status"].value_counts())


print("\nCredit score group distribution:")

print(df["credit_score_group"].value_counts().sort_index())


# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────

# How does the default rate change as credit scores fall?

default_by_score = (
    df.groupby("credit_score_group", observed=False)["loan_status"]
    .apply(lambda x: (x == "Default").mean() * 100)
    .reset_index(name="default_rate")
)

print("\nDefault rate by credit score group:")

print(default_by_score)


# Create bar chart

plt.figure(figsize=(9, 5))

sns.barplot(
    data=default_by_score,
    x="credit_score_group",
    y="default_rate"
)

plt.title("Loan Default Rate by Credit Score")
plt.xlabel("Credit Score Group")
plt.ylabel("Default Rate (%)")

plt.tight_layout()

plt.savefig(
    "charts/question1_default_rate.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

# # Finding:
# The analysis shows that borrowers with lower credit scores
# have significantly higher default rates. Borrowers with
# credit scores below 600 had a default rate of 27.80%,
# compared to only 3.23% for borrowers with scores between
# 750 and 850. This is a difference of 24.57 percentage
# points, suggesting that lower credit scores are associated
# with a much greater risk of loan default.


# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────

# Which industries make the bank money, and which lose it?

profit_by_industry = (
    df.groupby("industry")["profit"]
    .agg(["sum", "mean"])
    .sort_values(by="sum", ascending=False)
)

print("\nProfitability by industry:")

print(profit_by_industry)


# Create bar chart

plt.figure(figsize=(10, 6))

sns.barplot(
    data=profit_by_industry.reset_index(),
    x="industry",
    y="sum"
)

plt.title("Total Bank Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Total Profit ($)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "charts/question2_industry_profit.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

# Finding:
# Technology generated the highest total profit at $1,916,837.68,
# followed by Professional Services at $1,605,913.47.
# Restaurants recorded the largest total loss at $4,511,950.03.
# This suggests that profitability varies significantly by industry.


# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────

# Do riskier borrowers pay enough extra interest to cover the losses?

risk_summary = (
    df.groupby("credit_score_group", observed=False)
    .agg(
        average_interest_rate=("interest_rate", "mean"),
        average_profit=("profit", "mean"),
        default_rate=(
            "loan_status",
            lambda x: (x == "Default").mean() * 100
        )
    )
    .reset_index()
)

print("\nInterest rates and profitability by credit score group:")

print(risk_summary)


# Create scatter plot

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=risk_summary,
    x="average_interest_rate",
    y="average_profit",
    hue="credit_score_group",
    s=150
)

plt.axhline(0, linestyle="--", linewidth=1)

plt.title("Average Interest Rate vs Average Profit by Credit Score")
plt.xlabel("Average Interest Rate (%)")
plt.ylabel("Average Profit per Loan ($)")

plt.tight_layout()

plt.savefig(
    "charts/question3_interest_vs_profit.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

# # Finding:
# The analysis shows that borrowers with lower credit scores
# pay higher interest rates but generate lower average profits.
# Borrowers with credit scores below 600 paid an average
# interest rate of 14.38%, but generated an average loss of
# $5,725.67 per loan. In comparison, borrowers with scores
# between 750 and 850 paid an average interest rate of 7.19%
# and generated an average profit of $2,007.50 per loan.
# This suggests that higher interest rates are not enough
# to offset the losses associated with riskier borrowers.


# ── 8. SAVE CLEAN DATA ────────────────────────────────────────

df.to_csv("data/clean_data.csv", index=False)

print("\nCapstone complete. Clean data saved to data/clean_data.csv")
