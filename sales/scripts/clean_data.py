import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'data'

def clean_data():
    input_path = DATA_DIR / 'sales_data.csv'
    output_path = DATA_DIR / 'cleaned_sales_data.csv'

    df = pd.read_csv(input_path, parse_dates=['Date'])
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    # Add month and year columns
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    df['Year'] = df['Date'].dt.year

    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")
    return df

if __name__ == '__main__':
    clean_data()