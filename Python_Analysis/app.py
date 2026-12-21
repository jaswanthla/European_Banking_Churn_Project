
import streamlit as st
import pandas as pd

# Dashboard title
st.title("European Banking Analytics")
st.header("Customer Segmentation and Churn Analysis")

# Load dataset
df = pd.read_csv("European_Bank_Cleaned.csv")

# Calculate Overall KPIs

total_customers = len(df)

exited_customers = df["Exited"].sum()

retained_customers = total_customers - exited_customers

churn_rate = (exited_customers / total_customers) * 100

retention_rate = (retained_customers / total_customers) * 100

# Display KPI cards
st.subheader("Customer Churn Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Exited Customers", exited_customers)

with col3:
    st.metric("Churn Rate", f"{churn_rate:.2f}%")

with col4:
    st.metric("Retention Rate", f"{retention_rate:.2f}%")
    
# Overall Customer Churn Chart
st.subheader("Overall Customer Churn Distribution")

churn_counts = df["Exited"].value_counts()

st.bar_chart({
    "Customer Count": {
        "Retained": churn_counts.get(0, 0),
        "Exited": churn_counts.get(1, 0)
    }
})

# Geography-wise Customer Churn Chart
st.subheader("Geography-wise Customer Churn Rate")

geo_churn = df.groupby("Geography")["Exited"].mean() * 100

st.bar_chart(geo_churn)

# Gender-wise Customer Churn Chart
st.subheader("Gender-wise Customer Churn Rate")

gender_churn = df.groupby("Gender")["Exited"].mean() * 100

st.bar_chart(gender_churn)


# Age-group-wise Customer Churn Chart
st.subheader("Age-group-wise Customer Churn Rate")

age_df = df.copy()

age_df["AgeGroup"] = pd.cut(
    age_df["Age"],
    bins=[0, 29, 45, 59, float("inf")],
    labels=["Under 30", "30-45", "46-59", "60+"]
)

age_churn = age_df.groupby(
    "AgeGroup", observed=False
)["Exited"].mean() * 100

st.bar_chart(age_churn)

# Product-wise Customer Churn Chart
st.subheader("Product-wise Customer Churn Rate")

product_churn = df.groupby(
    "NumOfProducts"
)["Exited"].mean() * 100

st.bar_chart(product_churn)

# Active Membership-wise Customer Churn Chart
st.subheader("Active Membership-wise Customer Churn Rate")

active_churn = df.groupby(
    "IsActiveMember"
)["Exited"].mean() * 100

active_churn.index = ["Inactive", "Active"]

st.bar_chart(active_churn)

# Account Balance-wise Customer Churn Chart
st.subheader("Account Balance-wise Customer Churn Rate")

balance_df = df.copy()

balance_df["BalanceCategory"] = pd.cut(
    balance_df["Balance"],
    bins=[float("-inf"), 0, 50000, 100000, float("inf")],
    labels=["Zero Balance", "Lower Balance",
            "Medium Balance", "Higher Balance"]
)

balance_churn = balance_df.groupby(
    "BalanceCategory", observed=False
)["Exited"].mean() * 100

st.bar_chart(balance_churn)

df["HighValueSegment"] = df["Balance"].apply(
    lambda x: "High Balance" if x >= 127644.24 else "Other Customers"
)

# High-Balance Customer Churn Chart
st.subheader("High-Balance Customer Churn Rate")

high_balance_churn = df.groupby(
    "HighValueSegment"
)["Exited"].mean() * 100

st.bar_chart(high_balance_churn)

# Display dataset
st.subheader("Customer Data")
st.dataframe(df.head(10))
selected_country = st.selectbox(
    "Select Geography",
    ["All Countries", "France", "Germany", "Spain"]
)

# Filter customer data
if selected_country == "All Countries":
    filtered_df = df
else:
    filtered_df = df[df["Geography"] == selected_country]

# Display filtered customer data
st.subheader("Filtered Customer Data")
st.write("Number of Customers:", len(filtered_df))
st.dataframe(filtered_df.head(10))
filtered_df = df[df["Geography"] == selected_country]
# Calculate dynamic KPIs
filtered_total = len(filtered_df)

filtered_exited = filtered_df["Exited"].sum()

filtered_retained = filtered_total - filtered_exited

filtered_churn_rate = (
    filtered_exited / filtered_total
) * 100

filtered_retention_rate = (
    filtered_retained / filtered_total
) * 100

# Display dynamic KPI cards
st.subheader("Geography-wise Customer Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", filtered_total)

with col2:
    st.metric("Exited Customers", filtered_exited)

with col3:
    st.metric("Churn Rate", f"{filtered_churn_rate:.2f}%")

with col4:
    st.metric("Retention Rate", f"{filtered_retention_rate:.2f}%")
    

df = pd.read_csv("European_Bank_Cleaned.csv")
# High-Value Customer Identification

balance_threshold = df["Balance"].quantile(0.75)

df["CustomerValueSegment"] = df["Balance"].apply(
    lambda x: "High Balance"
    if x >= balance_threshold
    else "Other Customers"
)
st.subheader("High-Value Customer Segmentation")

st.write("Balance Threshold:", balance_threshold)

st.write(
    df["CustomerValueSegment"].value_counts()
)
# High-Value Customer Churn Analysis

high_value_summary = df.groupby("CustomerValueSegment").agg(
    total_customers=("Exited", "count"),
    exited_customers=("Exited", "sum")
)

high_value_summary["churn_rate"] = (
    high_value_summary["exited_customers"] /
    high_value_summary["total_customers"]
) * 100

st.subheader("High-Value Customer Churn Analysis")

st.dataframe(high_value_summary)
# High-Value Customer Explorer

st.subheader("High-Value Customer Explorer")

selected_segment = st.selectbox(
    "Select Customer Segment",
    ["All Customers", "High Balance", "Other Customers"],
    key="high_value_explorer"
)

if selected_segment == "High Balance":
    explorer_df = df[
        df["CustomerValueSegment"] == "High Balance"
    ]

elif selected_segment == "Other Customers":
    explorer_df = df[
        df["CustomerValueSegment"] == "Other Customers"
    ]

else:
    explorer_df = df.copy()

st.write("Number of Customers:", len(explorer_df))


st.dataframe(
    explorer_df[
        ["CustomerId", "Geography", "Age",
         "Balance", "NumOfProducts", "Exited"]
    ].head(20)
)
# Geography-wise drill-down for selected segment

st.subheader("Geography-wise Drill-down")

geo_summary = explorer_df.groupby("Geography").agg(
    total_customers=("Exited", "count"),
    exited_customers=("Exited", "sum")
)

geo_summary["churn_rate"] = (
    geo_summary["exited_customers"] /
    geo_summary["total_customers"]
) * 100

st.dataframe(geo_summary)

st.bar_chart(geo_summary["churn_rate"])