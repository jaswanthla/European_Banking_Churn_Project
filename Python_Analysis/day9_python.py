import pandas as pd
df= pd.read_csv("European_Bank_Cleaned.csv")
# print("DATASET INFORMATION")
# print(df.shape)
# print(df.head()
# # GEOGRAPHY SEGMENTATION
# geo_analysis=df.groupby("Geography").agg(
#     total_customers=("CustomerId","count"),
#     Churned_customers=("Exited","sum"),
#     Churn_Rate=("Exited","mean")
#         )
# geo_analysis["Churn_Rate"]=(
#     geo_analysis["Churn_Rate"]*100
# ).round(2)
# print("GEOGRAPHY_SEGMENTATION")
# print(geo_analysis)
# # GENDER SEGMENTATION
# gender_analysis=df.groupby("Gender").agg(
#     total_customers=("CustomerId","count"),
#     Churned_customers=("Exited","sum"),
#     Churn_Rate=("Exited","mean")
# )
# gender_analysis["Churn_Rate"]=( gender_analysis["Churn_Rate"]*100
# ).round(2)
# print("GENDER SEGMENTATION")
# print(gender_analysis)
# # COMBINE SEGMENTATION
# combine_analysis=df.groupby(["Geography","Gender"]).agg(
#     Total_customer=("CustomerId","count"),
#     Chruned_Customers=("Exited","sum"),
#     Chrun_Rate=("Exited","mean")
# )
# combine_analysis["Chrun_Rate"]=(combine_analysis["Chrun_Rate"]*100).round(2)
# print("COMBINE SEGMENTATION")
# print(combine_analysis)
# AGE SEGMENTATION

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[-float("inf"), 30, 46, 60, float("inf")],
    labels=["Under 30", "30-45", "46-59", "60+"],
    right=False
)