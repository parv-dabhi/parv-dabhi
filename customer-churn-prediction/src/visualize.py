import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def plot_feature_importance(importance):

    features = [item[0] for item in importance[:10]]
    scores = [item[1] for item in importance[:10]]

    plt.figure(figsize=(10, 6))

    plt.barh(features[::-1], scores[::-1])

    plt.xlabel("Importance Score")
    plt.ylabel("Features")
    plt.title("Top 10 Customer Churn Features")

    plt.tight_layout()

    project_dir = Path(__file__).resolve().parent.parent
    image_path = project_dir / "images" / "feature_importance.png"

    plt.savefig(image_path, dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nFeature importance chart saved at: {image_path}")

    import seaborn as sns
from sklearn.metrics import confusion_matrix


def plot_confusion_matrix(y_test, y_pred):

    cm = confusion_matrix(y_test, y_pred)

    plt.figure(figsize=(7, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["No Churn", "Churn"],
        yticklabels=["No Churn", "Churn"]
    )

    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.title("Customer Churn Confusion Matrix")

    plt.tight_layout()

    project_dir = Path(__file__).resolve().parent.parent
    image_path = project_dir / "images" / "confusion_matrix.png"

    plt.savefig(image_path, dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nConfusion matrix saved at: {image_path}")

def plot_model_comparison(results):

    models = list(results.keys())
    accuracies = [results[m]["accuracy"] for m in models]
    f1_scores = [results[m]["f1_score"] for m in models]

    x = range(len(models))
    width = 0.35

    plt.figure(figsize=(8, 5))

    plt.bar(
    [i - width / 2 for i in x],
    accuracies,
    width,
    label="Accuracy"
    )

    plt.bar(
    [i + width / 2 for i in x],
    f1_scores,
    width,
    label="F1-score"
    )

    plt.xticks(list(x), models)
    plt.ylabel("Score")
    plt.title("Model Performance Comparison")
    plt.ylim(0, 1)
    plt.legend()

    plt.tight_layout()

    project_dir = Path(__file__).resolve().parent.parent
    image_path = project_dir / "images" / "model_comparison.png"

    plt.savefig(image_path, dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nModel comparison chart saved at: {image_path}")