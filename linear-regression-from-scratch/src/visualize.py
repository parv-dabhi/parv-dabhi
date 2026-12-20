import matplotlib.pyplot as plt


def plot_regression(X, y, predictions):

    plt.scatter(X, y, color="blue", label="Actual Prices")

    plt.plot(X, predictions, color="red", label="Predicted Prices")

    plt.xlabel("House Area (sqft)")
    plt.ylabel("House Price (Lakh)")

    plt.title("Linear Regression - House Price Prediction")

    plt.legend()
    plt.grid(True)

    plt.show()