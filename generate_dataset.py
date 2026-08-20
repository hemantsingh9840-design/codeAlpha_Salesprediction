"""
Generates a small, realistic advertising/sales dataset and saves it as
advertising.csv, so the project is fully self-contained and reproducible
without needing to download anything externally.

Columns:
    TV          - advertising spend on TV (in $ thousands)
    Radio       - advertising spend on Radio (in $ thousands)
    Newspaper   - advertising spend on Newspaper (in $ thousands)
    Sales       - resulting sales (in $ thousands of units)

The relationship is modeled with realistic diminishing returns and noise,
similar in spirit to the classic "Advertising" dataset used in intro
regression tutorials.
"""

import numpy as np
import pandas as pd

np.random.seed(42)

n_samples = 200

tv = np.random.uniform(0, 300, n_samples)
radio = np.random.uniform(0, 50, n_samples)
newspaper = np.random.uniform(0, 100, n_samples)

# Sales driven mostly by TV and Radio, with a smaller Newspaper effect,
# a base level of sales, and random noise.
sales = (
    7
    + 0.045 * tv
    + 0.19 * radio
    + 0.01 * newspaper
    + np.random.normal(0, 1.8, n_samples)
)
sales = np.clip(sales, 1, None)

df = pd.DataFrame({
    "TV": tv.round(2),
    "Radio": radio.round(2),
    "Newspaper": newspaper.round(2),
    "Sales": sales.round(2),
})

df.to_csv("advertising.csv", index=False)
print(f"Generated advertising.csv with {len(df)} rows.")
print(df.head())
