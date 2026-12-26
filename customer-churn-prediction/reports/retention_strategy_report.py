import pandas as pd
from pathlib import Path

strategy_data = {
    "Risk Level": ["High Risk", "Medium Risk", "Low Risk"],
    "Priority": ["Immediate", "Preventive", "Monitoring"],
    "Business Action": [
        "Personalized discounts and direct retention outreach",
        "Offer loyalty benefits and contract upgrades",
        "Maintain engagement through regular communication"
    ]
}

df = pd.DataFrame(strategy_data)

project_dir = Path(__file__).resolve().parent.parent

report_path = (
    project_dir / "reports" / "retention_strategy_report.csv"
)

df.to_csv(report_path, index=False)

print("Retention Strategy Report Generated!")
print(df)
print("\nReport saved at:", report_path)