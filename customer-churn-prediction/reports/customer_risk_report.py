from pathlib import Path
import pandas as pd

# Customer risk distribution
risk_data = {
    "Risk Level": ["Low Risk", "Medium Risk", "High Risk"],
    "Customer Count": [647, 433, 329]
}

df = pd.DataFrame(risk_data)

# Calculate percentage
df["Percentage"] = (
    df["Customer Count"] / df["Customer Count"].sum()
) * 100

# Save report
project_dir = Path(__file__).resolve().parent.parent
report_path = project_dir / "reports" / "customer_risk_distribution.csv"

df.to_csv(report_path, index=False)

print("Customer Risk Report Generated!")
print(df)
print("\nReport saved at:", report_path)