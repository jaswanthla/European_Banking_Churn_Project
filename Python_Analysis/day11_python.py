import pandas as pd
df= pd.read_csv("European_Bank_Cleaned.csv")
print (df.shape)
# BALANCE SEGMENTATION
df["Balance_Group"]=pd.cut(df["Balance"],bins=[-float("inf"),0,50000,100000,float("inf")],
labels=["Zero Balance","Lower balance","Medium Balance","Higher Balance"],
right=True
)
# print("Balance Group Distribution")
# print(df["Balance_Group"].value_counts())
# print("Misssing Balance Group")
# print(df["Balance_Group"].isnull().sum())
# # print("BALANCE GROUP CHURN ANALYSIS")
# balance_churn = df.groupby("Balance_Group", observed=False)["Exited"].agg(
#     Total_Customers="count",
#     Churned_Customers="sum",
#     Churn_Rate="mean"
# )

# balance_churn["Churn_Rate"] = balance_churn["Churn_Rate"] * 100

# # print(balance_churn)
# print("Financial PROFILE COMPARISION")
# financial_profile=df.groupby("Exited")[["Balance","EstimatedSalary"]].mean().round(2)
# print(financial_profile)
print("PRODUCT-WISE CHURN ANALYSIS")

# product_churn = df.groupby("NumOfProducts")["Exited"].agg(
#     Total_Customers="count",
#     Churned_Customers="sum",
#     Churn_Rate="mean"
# )

# product_churn["Churn_Rate"] = product_churn["Churn_Rate"] * 100

# # print(product_churn.round(2))
# print("CREDIT CARD CHURN ANALYSIS")

# card_churn = df.groupby("HasCrCard")["Exited"].agg(
#     Total_Customers="count",
#     Churned_Customers="sum",
#     Churn_Rate="mean"
# )

# card_churn["Churn_Rate"] = card_churn["Churn_Rate"] * 100

# print(card_churn.round(2))
print("ACTIVE MEMBER CHURN ANALYSIS")

active_churn = df.groupby("IsActiveMember")["Exited"].agg(
    Total_Customers="count",
    Churned_Customers="sum",
    Churn_Rate="mean"
)

active_churn["Churn_Rate"] = active_churn["Churn_Rate"] * 100

print(active_churn.round(2))