Customer Churn Prediction & Retention Intelligence System

1. Project Overview

An end-to-end Machine Learning project that predicts customer churn, identifies customers at risk of leaving, and generates data-driven retention recommendations.

The system helps businesses understand customer behavior and prioritize retention efforts using predictive analytics.

2. Business Problem

Customer churn directly impacts business revenue and long-term growth.

This project addresses the problem by:

- Predicting whether a customer is likely to leave.
- Identifying important factors associated with churn.
- Classifying customers into Low, Medium, and High churn-risk groups.
- Generating actionable customer retention recommendations.

3. Dataset

- Dataset: IBM Telco Customer Churn
- Total Records: 7,043
- Original Features: 21
- Target Variable: "Churn"

The dataset contains customer demographics, subscribed services, contract information, payment methods, and billing details.

4. Data Preprocessing

- Removed duplicate records.
- Removed the customer ID column.
- Converted "TotalCharges" into numeric format.
- Handled missing values using median imputation.
- Applied categorical encoding using Pandas.
- Prepared features for Machine Learning models.

5. Machine Learning Models

Two classification models were implemented:

- Logistic Regression
- Random Forest Classifier

A Scikit-learn Pipeline was used for preprocessing and model training.

6. Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Random Forest achieved approximately 75.44% accuracy and 0.62 F1-score in the current evaluation.

7. Customer Churn Risk Classification

Customers are classified into three risk categories based on predicted churn probability:

Risk Level| Probability
Low Risk| Below 30%
Medium Risk| 30% to below 60%
High Risk| 60% or above

Current test-set distribution:

Risk Level| Customers
Low Risk| 647
Medium Risk| 433
High Risk| 329
Total| 1,409

8. Customer Retention Intelligence

The system generates retention recommendations based on customer characteristics.

Example business actions include:

- Personalized pricing offers.
- Long-term contract incentives.
- Technical support and service-package offers.

9. Visualizations

### Feature Importance

![Feature Importance](images/feature_importance.png)

### Confusion Matrix

![Confusion Matrix](images/confusion_matrix.png)

### Model Comparison

![Model Comparison](images/model_comparison.png)

The project generates the following visual reports:

- Feature Importance
- Confusion Matrix
- Model Comparison

Images are stored in the "images/" directory.

10. Project Structure

customer-churn-prediction/
│
├── data/
│   └── Telco-Customer-Churn.csv
│
├── images/
│   ├── feature_importance.png
│   ├── confusion_matrix.png
│   └── model_comparison.png
│
reports/
├── customer_risk_report.py
├── customer_risk_distribution.csv
├── retention_strategy_report.py
└── retention_strategy_report.csv
│
├── src/
│   ├── load_data.py
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   ├── visualize.py
│   └── retention.py
│
├── .gitignore
├── requirements.txt
└── README.md

11. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

12. How to Run

Clone the repository:

git clone
https://github.com/parv-dabhi/customer-churn-prediction.git

Install dependencies:

pip install -r requirements.txt

Run the model:

python src/train.py

Generate customer risk report:

python reports/customer_risk_report.py

Generate retention strategy report:

python reports/retention_strategy_report.py

13. Project Status

Core model training, evaluation, risk classification, retention recommendations, and CSV report generation have been implemented.

Further validation and improvements are planned.

14. Author

Parv Dabhi

GitHub: "parv-dabhi" (https://github.com/parv-dabhi)