import pandas as pd
import matplotlib
matplotlib.use('Agg')  # allows saving without display
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'outputs'
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

def create_visualizations():
    df = pd.read_csv(DATA_DIR / 'cleaned_sales_data.csv', parse_dates=['Date'])

    # 1. Monthly Sales Trend
    monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=monthly_sales, x='Month', y='Sales', marker='o', color='royalblue')
    plt.title('Monthly Sales Trend', fontsize=14)
    plt.xlabel('Month')
    plt.ylabel('Total Sales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'monthly_sales_trend.png', dpi=150)
    plt.close()

    # 2. Sales by Region
    region_sales = df.groupby('Region')['Sales'].sum().reset_index().sort_values('Sales', ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=region_sales, x='Region', y='Sales', palette='viridis')
    plt.title('Total Sales by Region', fontsize=14)
    plt.xlabel('Region')
    plt.ylabel('Total Sales ($)')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'sales_by_region.png', dpi=150)
    plt.close()

    # 3. Profit by Product
    product_profit = df.groupby('Product')['Profit'].sum().reset_index().sort_values('Profit', ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=product_profit, x='Product', y='Profit', palette='rocket')
    plt.title('Total Profit by Product', fontsize=14)
    plt.xlabel('Product')
    plt.ylabel('Total Profit ($)')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'profit_by_product.png', dpi=150)
    plt.close()

    # 4. Sales vs Profit Scatter
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x='Sales', y='Profit', hue='Product', size='Quantity', alpha=0.7, palette='deep')
    plt.title('Sales vs Profit Relationship', fontsize=14)
    plt.xlabel('Sales ($)')
    plt.ylabel('Profit ($)')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'sales_vs_profit.png', dpi=150)
    plt.close()

    print("Visualizations saved to", OUTPUT_DIR)

if __name__ == '__main__':
    create_visualizations()