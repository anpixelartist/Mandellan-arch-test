import pandas as pd
import os

def aggregate_to_gold(input_path="data/silver/clean_news.parquet", output_path="data/gold/daily_metrics.csv"):
    df = pd.read_parquet(input_path)
    df_gold = df.groupby(['date', 'category']).size().reset_index(name='article_count')
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_gold.to_csv(output_path, index=False)
    print(f"[Gold] Aggregated metrics saved to {output_path}")