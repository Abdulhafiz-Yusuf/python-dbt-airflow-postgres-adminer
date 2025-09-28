import numpy as np
import pandas as pd 
from sqlalchemy import create_engine
import os

output_dir = "/home/airflow/datasets"
os.makedirs(output_dir, exist_ok=True)


def generate_large_sales_data(output_dir):
    rows = 5_000_000  # 5 million rows
    categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']

    np.random.seed(42)

    df = pd.DataFrame({
        'sale_id': np.arange(1,rows+1),
        'sales_date': pd.date_range('2022-01-01', periods=rows, freq='T'),
        'category': np.random.choice(categories,size=rows),
        'price': np.random.uniform(5, 2000, size=rows),
        'quantity': np.random.randint(1, 10, size=rows),
        'customer_notes': np.random.choice(['None', 'VIP', 'Complaint', 'Follow-up'], size=rows)
    })
    df.info(memory_usage='deep')
    df.memory_usage('deep=')

    df.to_csv(f"{output_dir}/large_sales_data.csv", index=False)

    print('✅ large_sales_data.csv saved successfully')

def process_data(output_dir):
    # Steps:
    # Read in chunksize=100_000.
    chunk_size=100000
    processed_chunk=[]

    for chunk_df in pd.read_csv(f"{output_dir}/large_sales_data.csv", chunksize=chunk_size, parse_dates=['sales_date']):
        # Drop unused column (df['customer_notes']) early
        chunk_df = chunk_df.drop(columns=['customer_notes'])
        
        # Convert category to categorical
        chunk_df['category'] = chunk_df['category'].astype('category')
        
        # Convert category to categorical.
        chunk_df['sale_id'] = pd.to_numeric(chunk_df['sale_id'], downcast='integer')
        chunk_df['price'] = pd.to_numeric(chunk_df['price'], downcast='float')
        chunk_df['quantity'] = pd.to_numeric(chunk_df['quantity'], downcast='integer')

        # Filter for price > 500 using .query().
        chunk_df.query("price > 500")
        # Append all cleaned chunks into a final DataFrame.
        processed_chunk.append(chunk_df)
    final_df = pd.concat(processed_chunk,ignore_index=True)

    # Save as sales_cleaned.parquet.
    final_df.to_parquet(f"{output_dir}/cleaned_larged_sales_data.parquet", index=False)
    print(f"✅ cleaned_larged_sales_data saved with {len(final_df)} rows")

def serve_data(output_dir):
    engine = create_engine('postgresql://airflow:airflow@postgres:5432/airflow')

    df = pd.read_parquet(f"{output_dir}/cleaned_larged_sales_data.parquet")
    df.to_sql('large_sales', engine, if_exists='replace',index=False, schema='marts')

    print(f'✅ Large Sales data set of {len(df)} rows saved to postgres database')