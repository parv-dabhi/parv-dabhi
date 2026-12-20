# Linear Regression From Scratch

## Project Overview

This project implements a Linear Regression model from scratch using Python and NumPy.

The model predicts house prices based on house area (square feet).

## Technologies Used

- Python
- NumPy
- Matplotlib

## Project Structure

```text
linear-regression-from-scratch/
│
├── data/
│   └── house_data.csv
│
├── src/
│   ├── load_data.py
│   ├── linear_regression.py
│   ├── train.py
│   ├── evaluate.py
│   └── visualize.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Machine Learning Concepts

- Linear Regression
- Gradient Descent
- Feature Scaling
- Model Training
- Model Prediction
- Mean Absolute Error (MAE)

## Installation

**Step 1:** Clone the repository.

**Step 2:** Install the required libraries.

```bash
pip install -r requirements.txt
```

## Run the Project

Run this command in your terminal:

```bash
python src/train.py
```

## Dataset

The dataset contains house areas and their corresponding prices.

- **Input Feature:** House Area (sqft)
- **Target Variable:** House Price (Lakh)

Note: This is a synthetic dataset created for educational purposes.

## Model Evaluation

The model is evaluated using **Mean Absolute Error (MAE)**.

## Visualization

The project visualizes:

- Actual house prices
- Predicted house prices
- Regression line

## Results

![Linear Regression Results](images/linear-regression-result.png)

## Author

**Parv Dabhi**

## Project Status

Completed - Initial Version