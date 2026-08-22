# Machine Learning Model Evaluation & Selection Pipeline

## Overview
This repository contains the Week 5 Module 1 internship project focused on implementing, evaluating, and selecting machine learning regression models using standardized evaluation metrics.

## Evaluation Metrics Summary
* **$R^2$ Score (Coefficient of Determination):** Measures the proportion of variance explained by the model. Higher is better.
* **MSE (Mean Squared Error):** Penalizes larger errors by squaring residual values.
* **RMSE (Root Mean Squared Error):** Keeps error metrics in the original target variable units.
* **MAE (Mean Absolute Error):** Measures average absolute deviation, robust against outliers.

## Target Results Framework

| Model | R2 Score | MSE | RMSE | MAE |
| :--- | :--- | :--- | :--- | :--- |
| **Gradient Boosting** | **0.7871** | **0.2789** | **0.5281** | **0.3685** |
| Random Forest | 0.7715 | 0.2993 | 0.5471 | 0.3802 |
| Ridge Regression | 0.5758 | 0.5558 | 0.7455 | 0.5332 |
| Linear Regression | 0.5758 | 0.5558 | 0.7455 | 0.5332 |
| Decision Tree | 0.6120 | 0.5083 | 0.7129 | 0.4981 |

---

## Model Selection Rationale

### Selection: Gradient Boosting Regressor
1. **Superior Explained Variance:** Achieves the highest $R^2$ score (~0.787), significantly outperforming baseline linear methods (~0.576).
2. **Reduced Error Margin:** Attains the lowest RMSE (~0.528) and MAE (~0.368), indicating stronger generalization across out-of-sample data points.
3. **Handling Non-Linearities:** Outperforms single Decision Trees by iteratively boosting weak learners, minimizing high variance without over-smoothing decision boundaries.

---

## Quick Start

### 1. Clone & Set Up Environment
```bash
git clone [https://github.com/your-username/ml-model-evaluation.git](https://github.com/your-username/ml-model-evaluation.git)
cd ml-model-evaluation
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt