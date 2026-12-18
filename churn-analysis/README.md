# Customer Churn Analysis

## Problem Statement
A telecom company is losing customers. Which customers churn, and what drives it? The goal is to find churn patterns and suggest ways to retain customers.

## Dataset
Telco Customer Churn (Kaggle / IBM) - about 7,000 customers, 21 columns (contract, tenure, charges, services, churn).

## Tools Used
Python, Pandas, NumPy, Matplotlib

## Approach
1. Data cleaning: fixed `TotalCharges` data type, removed missing rows and duplicates
2. Created a `ChurnFlag` column (1 = churned)
3. EDA: churn rate by contract, tenure, charges, internet service and payment method
4. Estimated monthly revenue lost to churn

## Key Insights
(Replace these with YOUR real numbers after running the code)
- Overall churn rate is **26.5%**
- Month-to-month customers churn at ** 45.8**, versus **2.5%** for two-year contracts
- Customers in their first 12 months are the highest risk
- Higher monthly charges are linked to higher churn
- Churned customers account for **30.5%** of monthly revenue

## Recommendations
- Offer discounts to move month-to-month customers to 1-2 year contracts
- Improve onboarding and follow-up in the first 12 months
- Review pricing and value for high-bill customers

## Screenshots
![Churn by contract](images/churn_by_contract.png)
![Churn by tenure](images/churn_by_tenure.png)

## How to Run
```
pip install pandas numpy matplotlib
python churn_analysis.py data/Telco-Customer-Churn.csv
```

## Folder Structure
```
churn-analysis/
├── README.md
├── churn_analysis.py
├── data/
└── images/
```
