import numpy as np


class LinearRegression:

    def __init__(self):
        self.w = 0
        self.b = 0
        self.mean = 0
        self.std = 1

    def predict(self, X):
        X_scaled = (X - self.mean) / self.std
        return self.w * X_scaled + self.b

    def train(self, X, y, learning_rate=0.01, epochs=5000):

        self.mean = np.mean(X)
        self.std = np.std(X)

        X_scaled = (X - self.mean) / self.std

        n = len(X)

        for i in range(epochs):

            y_predicted = self.w * X_scaled + self.b

            dw = (-2 / n) * np.sum(
                X_scaled * (y - y_predicted)
            )

            db = (-2 / n) * np.sum(y - y_predicted)

            self.w -= learning_rate * dw
            self.b -= learning_rate * db