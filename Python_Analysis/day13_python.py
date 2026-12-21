# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.read_csv("European_Bank_Cleaned.csv")

# # print("DATA OVERVIEW")
# # print(df.shape)

# # print("STATISTICAL SUMMARY")
# # print(df.describe())

# # # print("DATA TYPES")
# # # print(df.dtypes)
# # print ("CUSTOMER CHRIN DISTRIBUTION")
# # chrun_counts = df["Exited"].value_counts().sort_index()
# # plt.bar(["Retained","Exited"],chrun_counts.values)
# # plt.title("Chrun Contribution")
# # plt.xlabel("Customer Series")
# # plt.ylabel("Number of Custoers")
# # # plt.show()
# # geo_churn = df.groupby("Geography")["Exited"].sum()

# # plt.bar(
# #     geo_churn.index,
# #     geo_churn.values
# # )

# # plt.title("Geography-wise Churned Customers")
# # plt.xlabel("Geography")
# # plt.ylabel("Number of Churned Customers")

# # # plt.show()
# # geo_churn_rate = df.groupby("Geography")["Exited"].mean() * 100

# # plt.bar(
# #     geo_churn_rate.index,
# #     geo_churn_rate.values
# # )

# # plt.title("Geography-wise Churn Rate")
# # plt.xlabel("Geography")
# # plt.ylabel("Churn Rate (%)")

# # # plt.show()
# # # AGE GROUP ANALYSIS

# # df["Age_Group"] = pd.cut(
# #     df["Age"],
# #     bins=[-float("inf"), 30, 46, 60, float("inf")],
# #     labels=["Under 30", "30-45", "46-59", "60+"],
# #     right=False
# # )

# # age_churn_rate = df.groupby(
# #     "Age_Group",
# #     observed=False
# # )["Exited"].mean() * 100

# # print("AGE GROUP CHURN RATE")
# # print(age_churn_rate.round(2))

# # plt.bar(
# #     age_churn_rate.index.astype(str),
# #     age_churn_rate.values
# # )

# # plt.title("Age Group-wise Churn Rate")
# # plt.xlabel("Age Group")
# # plt.ylabel("Churn Rate (%)")

# # plt.show()
# print("CORRELATION ANALYSIS")

# correlation = df[
#     ["CreditScore", "Age", "Tenure",
#      "Balance", "NumOfProducts",
#      "EstimatedSalary", "Exited"]
# ].corr()

# print(correlation.round(2))

# plt.figure(figsize=(10, 6))

# plt.imshow(correlation, cmap="coolwarm", interpolation="nearest")

# plt.colorbar()

# plt.xticks(range(len(correlation.columns)),
#            correlation.columns, rotation=45)

# plt.yticks(range(len(correlation.columns)),
#            correlation.columns)

# plt.title("Correlation Matrix of Banking Variables")

# plt.tight_layout()

# plt.show()
# print("CORRELATION WITH CUSTOMER EXIT")

# exit_correlation = correlation["Exited"].drop("Exited")

# print(exit_correlation.sort_values(ascending=False).round(3))