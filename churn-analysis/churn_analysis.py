# Customer Churn Analysis (Telco dataset)
# Dataset: "Telco Customer Churn" (Kaggle) -> save as data/Telco-Customer-Churn.csv
# Tip: Jupyter Notebook / VS Code mein har "# %%" wale hisse ko ek alag cell bana lein.

# %% 1. Libraries
import os
import sys
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg") if "ipykernel" not in sys.modules else None
import matplotlib.pyplot as plt

SHOW = "ipykernel" in sys.modules  # plt.show() if SHOW else plt.close() sirf notebook mein

os.makedirs("images", exist_ok=True)
DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else "data/Telco_customer_churn.xlsx"

# %% 2. Data load aur pehli nazar
# Excel (.xlsx) aur CSV dono chalte hain
if DATA_PATH.lower().endswith((".xlsx", ".xls")):
    df = pd.read_excel(DATA_PATH)
else:
    df = pd.read_csv(DATA_PATH)

# Column naam saaf karo: spaces hatao, aur IBM Excel version ke naam standard karo
df.columns = [c.strip().replace(" ", "") for c in df.columns]
df = df.rename(columns={
    "TenureMonths": "tenure", "TenureinMonths": "tenure",   # tenure ke alag naam
    "ChurnLabel": "Churn",
    "MonthlyCharge": "MonthlyCharges",
})

# Zaroori columns check karo; kuch na mile to saaf message do
needed = ["tenure", "Contract", "MonthlyCharges", "TotalCharges", "Churn"]
missing = [c for c in needed if c not in df.columns]
if missing:
    sys.exit(f"Ye columns nahi mile: {missing}\nAapki file ke columns: {list(df.columns)}")
print(df.shape)
print(df.head())
df.info()

# %% 3. Data cleaning
# TotalCharges kai baar text hota hai (blank spaces ki wajah se) -> number banao
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])

# Missing TotalCharges aam taur par naye customers (tenure = 0) ke hote hain
df = df.dropna(subset=["TotalCharges"]).drop_duplicates()

# Churn ko 1/0 mein badlo (analysis aasan hoga)
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

# %% 4. Overall churn rate
churn_rate = df["ChurnFlag"].mean() * 100
print(f"Overall churn rate: {churn_rate:.1f}%")

# %% 5. Churn by Contract type
by_contract = df.groupby("Contract")["ChurnFlag"].mean().mul(100).round(1)
print(by_contract)
by_contract.plot(kind="bar", color="#4C78A8")
plt.title("Churn Rate by Contract Type (%)")
plt.ylabel("Churn %")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/churn_by_contract.png", dpi=150)
plt.show() if SHOW else plt.close()

# %% 6. Churn by tenure group
df["TenureGroup"] = pd.cut(
    df["tenure"], bins=[-1, 12, 24, 48, 72],
    labels=["0-12 m", "13-24 m", "25-48 m", "49-72 m"],
)
by_tenure = df.groupby("TenureGroup", observed=True)["ChurnFlag"].mean().mul(100).round(1)
print(by_tenure)
by_tenure.plot(kind="bar", color="#F58518")
plt.title("Churn Rate by Tenure (%)")
plt.ylabel("Churn %")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/churn_by_tenure.png", dpi=150)
plt.show() if SHOW else plt.close()

# %% 7. Monthly charges: churn vs non-churn
df.boxplot(column="MonthlyCharges", by="Churn")
plt.title("Monthly Charges by Churn")
plt.suptitle("")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.savefig("images/monthly_charges_vs_churn.png", dpi=150)
plt.show() if SHOW else plt.close()

# %% 8. Churn by Internet service aur Payment method
for col in ["InternetService", "PaymentMethod"]:
    if col in df.columns:
        print(df.groupby(col)["ChurnFlag"].mean().mul(100).round(1).sort_values(ascending=False))

# %% 9. Revenue at risk
lost_monthly = df.loc[df["ChurnFlag"] == 1, "MonthlyCharges"].sum()
total_monthly = df["MonthlyCharges"].sum()
print(f"Monthly revenue lost to churn: {lost_monthly:,.0f} "
      f"({lost_monthly / total_monthly * 100:.1f}% of total monthly revenue)")

# %% 10. Insights (yahan apne actual numbers se apne words mein likhein)
# 1. Month-to-month contract customers ka churn sabse zyada hai -> long contracts pe discount do.
# 2. Pehle 12 mahine sabse risky hain -> onboarding/early follow-up improve karo.
# 3. Zyada MonthlyCharges wale customers zyada churn karte hain -> pricing/value review karo.
