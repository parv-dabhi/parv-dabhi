from load_data import load_data
from linear_regression import LinearRegression
from evaluate import mean_absolute_error
from visualize import plot_regression

# Load Dataset
X, y = load_data()


# Create Model
model = LinearRegression()


# Train Model
model.train(X, y)


# Make Predictions
predictions = model.predict(X)
mae = mean_absolute_error(y, predictions)

# Display Results
print("Weight:", model.w)
print("Bias:", model.b)

print("\nActual Prices:", y)
print("Predicted Prices:", predictions)
print("\nMean Absolute Error:", mae)
plot_regression(X, y, predictions)