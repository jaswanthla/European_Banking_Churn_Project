import pandas as pd
df = pd.read_csv("European_Bank_Cleaned.csv")
# # print(df.shape)
# print("HIGH VALUE CUSTOMER ANALYSIS")

balance_threshold = df["Balance"].quantile(0.75)

print("75th Percentile Balance:", balance_threshold)
df["Customer_Segment"] = df["Balance"].apply(
    lambda x: "High Balance" if x >= balance_threshold else "Other Customers"
)

print(df["Customer_Segment"].value_counts())
high_value_churn = df.groupby("Customer_Segment")["Exited"].agg(
    Total_Customers="count",
    Churned_Customers="sum",
    Churn_Rate="mean"
)

high_value_churn["Churn_Rate"] = high_value_churn["Churn_Rate"] * 100

print(high_value_churn.round(2))