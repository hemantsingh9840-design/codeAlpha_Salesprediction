# CodeAlpha_SalesPrediction 📈

## Data Science Internship — CodeAlpha
**Task 4: Sales Prediction using Python**

A regression model that predicts sales based on advertising spend across
TV, Radio, and Newspaper channels, and analyzes which channel drives the
most impact.

## Dataset
`advertising.csv` — 200 samples with `TV`, `Radio`, `Newspaper` spend
(in $ thousands) and resulting `Sales` (in thousands of units). Generated
by `generate_dataset.py` so the project is fully self-contained and
reproducible (no external download needed). The relationship mirrors the
classic "Advertising" dataset used in intro regression tutorials, with
realistic noise added.

## What the Script Does
1. Loads the dataset (auto-generates it if missing)
2. Cleans the data (checks for missing values / duplicates)
3. Explores relationships: correlation heatmap, spend-vs-sales scatter plots
4. Trains a `LinearRegression` model (80/20 train-test split)
5. Evaluates the model: MAE, RMSE, R² score
6. Analyzes each channel's impact on sales (coefficients)
7. Predicts sales for a sample marketing budget scenario

## Results
- **R² Score: 0.91** — the model explains ~91% of the variance in sales
- **Radio** has the strongest impact per dollar spent, followed by TV, then
  Newspaper (which has a near-zero/negligible effect)
- Business takeaway: shifting budget toward Radio and TV yields better
  returns than Newspaper spend

## Key Concepts Used
- pandas, numpy, matplotlib, seaborn
- Data cleaning & exploratory data analysis (EDA)
- scikit-learn: `train_test_split`, `LinearRegression`
- Regression evaluation metrics (MAE, RMSE, R²)

## How to Run
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
python3 generate_dataset.py   # creates advertising.csv
python3 sales_prediction.py
```

Generates four chart images in the same folder:
- `sales_correlation_heatmap.png`
- `sales_scatter_plots.png`
- `sales_actual_vs_predicted.png`
- `sales_channel_impact.png`

## Author
Submitted as part of the CodeAlpha Data Science Internship.

## About CodeAlpha
CodeAlpha is a software development company offering internship programs in
Data Science, Python, Web Development, and more.
[www.codealpha.tech](https://www.codealpha.tech)
