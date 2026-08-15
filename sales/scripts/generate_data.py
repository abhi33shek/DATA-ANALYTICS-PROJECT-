import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)
n = 1000

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)

start_date = pd.Timestamp('2023-01-01')
dates = [start_date + pd.Timedelta(days=np.random.randint(0, 365)) for _ in range(n)]

regions = np.random.choice(['North', 'South', 'East', 'West'], n, p=[0.3, 0.25, 0.25, 0.2])
products = np.random.choice(['Laptop', 'Phone', 'Tablet', 'Monitor'], n, p=[0.4, 0.3, 0.2, 0.1])
quantity = np.random.randint(1, 5, n)

unit_prices = {'Laptop': 1000, 'Phone': 800, 'Tablet': 300, 'Monitor': 200}
price = np.array([unit_prices[p] for p in products])

sales = quantity * price * np.random.uniform(0.9, 1.1, n)
profit = sales * np.random.uniform(0.1, 0.3, n)

df = pd.DataFrame({
    'Date': dates,
    'Region': regions,
    'Product': products,
    'Quantity': quantity,
    'Sales': sales.round(2),
    'Profit': profit.round(2)
})

df.to_csv(DATA_DIR / 'sales_data.csv', index=False)
print(f"Sample data saved to {DATA_DIR / 'sales_data.csv'}")
print(df.head())