import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("💰 Personal Expense Tracker Dashboard")
st.markdown("Analyze your spending habits and financial trends.")

# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("data/expenses.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%Y-%m")
    return df

df = load_data()

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("Filter Data")

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

selected_payment = st.sidebar.multiselect(
    "Select Payment Method",
    options=df["Payment_Method"].unique(),
    default=df["Payment_Method"].unique()
)

# FILTER DATA
filtered_df = df[
    (df["Category"].isin(selected_category)) &
    (df["Payment_Method"].isin(selected_payment))
]

# -----------------------------------
# KPI METRICS
# -----------------------------------

total_spending = filtered_df["Amount"].sum()
average_spending = filtered_df["Amount"].mean()

highest_category = (
    filtered_df.groupby("Category")["Amount"]
    .sum()
    .idxmax()
)

highest_amount = (
    filtered_df.groupby("Category")["Amount"]
    .sum()
    .max()
)

# KPI CARDS
col1, col2, col3 = st.columns(3)

col1.metric("Total Spending", f"₹{total_spending}")
col2.metric("Average Expense", f"₹{average_spending:.2f}")
col3.metric("Highest Category", highest_category)

st.markdown("---")

# -----------------------------------
# CATEGORY-WISE ANALYSIS
# -----------------------------------

st.subheader("📊 Category-wise Spending")

category_expense = (
    filtered_df.groupby("Category")["Amount"]
    .sum()
    .sort_values()
)

fig1, ax1 = plt.subplots(figsize=(8, 5))
category_expense.plot(kind="bar", ax=ax1)

ax1.set_ylabel("Amount")
ax1.set_title("Category-wise Spending")

st.pyplot(fig1)

# -----------------------------------
# MONTHLY TREND
# -----------------------------------

st.subheader("📈 Monthly Spending Trend")

monthly_expense = (
    filtered_df.groupby("Month")["Amount"]
    .sum()
)

fig2, ax2 = plt.subplots(figsize=(8, 5))

monthly_expense.plot(
    marker="o",
    linewidth=3,
    ax=ax2
)

ax2.set_ylabel("Amount")
ax2.set_title("Monthly Spending Trend")

st.pyplot(fig2)

# -----------------------------------
# PAYMENT METHOD PIE CHART
# -----------------------------------

st.subheader("💳 Payment Method Distribution")

payment_analysis = (
    filtered_df.groupby("Payment_Method")["Amount"]
    .sum()
)

fig3, ax3 = plt.subplots(figsize=(6, 6))

payment_analysis.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax3
)

ax3.set_ylabel("")

st.pyplot(fig3)

# -----------------------------------
# DAILY SPENDING TREND
# -----------------------------------

st.subheader("📅 Daily Spending Trend")

daily_spending = (
    filtered_df.groupby("Date")["Amount"]
    .sum()
)

fig4, ax4 = plt.subplots(figsize=(10, 5))

daily_spending.plot(
    marker="o",
    ax=ax4
)

ax4.set_ylabel("Amount")
ax4.set_title("Daily Expense Trend")

st.pyplot(fig4)

# -----------------------------------
# SHOW DATASET
# -----------------------------------

st.subheader("📄 Expense Dataset")

st.dataframe(filtered_df)

# -----------------------------------
# DOWNLOAD REPORT
# -----------------------------------

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Report",
    data=csv,
    file_name="expense_report.csv",
    mime="text/csv"
)

# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown("---")
st.markdown("Built with Python, Pandas, Matplotlib, Seaborn, and Streamlit 🚀")