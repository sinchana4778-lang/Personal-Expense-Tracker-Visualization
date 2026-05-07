import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Create folders
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -----------------------------------
# STEP 1: CREATE SYNTHETIC DATASET
# -----------------------------------

data = {
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-05", "2026-01-08", "2026-01-10",
        "2026-02-01", "2026-02-04", "2026-02-10",
        "2026-02-15"
    ],
    "Category": [
        "Food", "Travel", "Shopping",
        "Bills", "Food", "Entertainment",
        "Travel", "Food", "Bills", "Shopping"
    ],
    "Amount": [
        250, 500, 1200,
        3000, 450, 800,
        600, 350, 2800, 1500
    ],
    "Payment_Method": [
        "UPI", "Cash", "Card",
        "UPI", "UPI", "Card",
        "Cash", "UPI", "Card", "UPI"
    ],
    "Description": [
        "Lunch", "Bus Ticket", "Clothes",
        "Electricity Bill", "Dinner", "Movie",
        "Cab", "Breakfast", "Internet Bill", "Shoes"
    ]
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/expenses.csv", index=False)

print("Synthetic expense dataset created!")

# -----------------------------------
# STEP 2: LOAD DATA
# -----------------------------------

df = pd.read_csv("data/expenses.csv")

print("\nDataset Preview:")
print(df.head())

# -----------------------------------
# STEP 3: DATA CLEANING
# -----------------------------------

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------------
# STEP 4: FEATURE ENGINEERING
# -----------------------------------

df["Month"] = df["Date"].dt.strftime("%Y-%m")
df["Day"] = df["Date"].dt.day

# -----------------------------------
# STEP 5: CATEGORY-WISE ANALYSIS
# -----------------------------------

category_expense = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Spending:")
print(category_expense)

# Highest spending category
highest_category = category_expense.idxmax()
highest_amount = category_expense.max()

print(f"\nHighest Spending Category: {highest_category}")
print(f"Amount Spent: ₹{highest_amount}")

# -----------------------------------
# STEP 6: MONTHLY ANALYSIS
# -----------------------------------

monthly_expense = df.groupby("Month")["Amount"].sum()

print("\nMonthly Spending:")
print(monthly_expense)

# -----------------------------------
# STEP 7: PAYMENT METHOD ANALYSIS
# -----------------------------------

payment_analysis = df.groupby("Payment_Method")["Amount"].sum()

print("\nPayment Method Analysis:")
print(payment_analysis)

# -----------------------------------
# STEP 8: DAILY AVERAGE SPENDING
# -----------------------------------

average_daily = df["Amount"].mean()

print(f"\nAverage Daily Spending: ₹{average_daily:.2f}")

# -----------------------------------
# STEP 9: VISUALIZATIONS
# -----------------------------------

sns.set(style="whitegrid")

# CATEGORY BAR CHART
plt.figure(figsize=(8, 5))
category_expense.plot(kind="bar")
plt.title("Category-wise Spending")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/category_chart.png")
plt.close()

# MONTHLY LINE CHART
plt.figure(figsize=(8, 5))
monthly_expense.plot(marker="o")
plt.title("Monthly Spending Trend")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("outputs/monthly_chart.png")
plt.close()

# PAYMENT METHOD PIE CHART
plt.figure(figsize=(6, 6))
payment_analysis.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/payment_chart.png")
plt.close()

# DAILY SPENDING TREND
daily_spending = df.groupby("Date")["Amount"].sum()

plt.figure(figsize=(10, 5))
daily_spending.plot(marker="o")
plt.title("Daily Spending Trend")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("outputs/daily_trend_chart.png")
plt.close()

print("\nCharts generated successfully!")

# -----------------------------------
# STEP 10: REPORT GENERATION
# -----------------------------------

report = pd.DataFrame({
    "Category": category_expense.index,
    "Total_Spending": category_expense.values
})

report.to_csv("reports/monthly_report.csv", index=False)

print("\nReport generated successfully!")

print("\nPROJECT EXECUTED SUCCESSFULLY!")