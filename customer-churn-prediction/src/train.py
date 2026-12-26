from load_data import load_customer_data
from preprocess import preprocess_data
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score
from evaluate import evaluate_model
from retention import generate_retention_recommendation
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from visualize import (
     plot_feature_importance, plot_confusion_matrix, plot_model_comparison)
from retention import classify_churn_risk
import pandas as pd


# Load dataset
df = load_customer_data()

# Preprocess dataset
processed_df = preprocess_data(df)

# Separate features and target
X = processed_df.drop(columns=["Churn_Yes"])
y = processed_df["Churn_Yes"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create Logistic Regression pipeline
model = Pipeline([
    ("imputer",
SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Create Random Forest model
rf_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))
])

# Train Random Forest
rf_model.fit(X_train, y_train)

# Make predictions
rf_pred = rf_model.predict(X_test)
rf_probabilities = rf_model.predict_proba(X_test)

risk_levels = [
    classify_churn_risk(probability)
    for probability in rf_probabilities[:, 1]
]

print("\nCustomer Churn Risk Distribution:")
print(pd.Series(risk_levels).value_counts())

sample_probability = rf_probabilities[0][1]

risk_level = classify_churn_risk(sample_probability)

print("\nCustomer Churn Risk Analysis:")
print("Churn Probability:", round(sample_probability * 100, 2), "%")
print("Risk Level:", risk_level)
print("\nCustomer Retention Recommendations:")

sample_customer = X_test.iloc[0]

recommendations = generate_retention_recommendation(
    sample_customer
)

for recommendation in recommendations:
    print("-", recommendation)
evaluate_model(y_test, rf_pred, "Random Forest")
plot_confusion_matrix(y_test, rf_pred)

# Evaluate Random Forest
print("\nRandom Forest Model Results:")

print("\nAccuracy:")
print(accuracy_score(y_test, rf_pred))

print("\nClassification Report:")
print(classification_report(y_test, rf_pred))

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)
evaluate_model(y_test, y_pred, "Logistic Regression")

# Evaluate model
print("\nModel Training Completed!")

print("\nAccuracy:")
print(accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Feature Importance Analysis
feature_importance = rf_model.named_steps["classifier"].feature_importances_

importance = sorted(
    zip(X.columns, feature_importance),
    key=lambda x: x[1],
    reverse=True
)

print("\nTop 10 Important Features:")

for feature, score in importance[:10]:
    print(f"{feature}: {score:.4f}")

    # Model Comparison Results
results = {
    "Logistic Regression": {
        "accuracy": accuracy_score(y_test, y_pred),
        "f1_score": f1_score(y_test, y_pred)
    },
    "Random Forest": {
        "accuracy": accuracy_score(y_test, rf_pred),
        "f1_score": f1_score(y_test, rf_pred)
    }
}

# Plot Model Comparison
plot_model_comparison(results)
plot_feature_importance(importance)