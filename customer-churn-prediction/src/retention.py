def generate_retention_recommendation(row):

    recommendations = []

    if row["Contract_One year"] == 0 and  row["Contract_Two year"] == 0:
        recommendations.append(
            "Offer a long-term contract discount."
        )

    if row["OnlineSecurity_Yes"] == 0:
        recommendations.append(
            "Offer an Online Security package."
        )

    if row["TechSupport_Yes"] == 0:
        recommendations.append(
            "Offer a Tech Support package."
        )

    if row["MonthlyCharges"] > 70:
        recommendations.append(
            "Provide a personalized pricing offer."
        )

    if not recommendations:
        recommendations.append(
            "Maintain engagement with loyalty benefits."
        )

    return recommendations

def classify_churn_risk(probability):

    if probability < 0.30:
        return "Low Risk"

    elif probability < 0.60:
        return "Medium Risk"

    else:
        return "High Risk"