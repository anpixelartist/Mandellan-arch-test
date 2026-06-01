import pandas as pd
import os

def clean_to_silver(input_path="data/bronze/raw_news.json", output_path="data/silver/clean_news.parquet"):
    df = pd.read_json(input_path)
    df = df.drop_duplicates(subset=['id']).dropna(subset=['raw_text'])
    df['clean_text'] = df['raw_text'].str.replace('<[^<]+?>', '', regex=True)
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    
    df = df[['id', 'clean_text', 'category', 'date']]
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_parquet(output_path)
    print(f"[Silver] Clean data saved to {output_path}")