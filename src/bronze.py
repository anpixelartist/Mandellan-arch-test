import json
import os

def extract_to_bronze(output_path="data/bronze/raw_news.json"):
    # Simulate API payload
    raw_payload = [
        {"id": "1", "raw_text": "<b>Breaking:</b> New transformer architecture released!", "category": "AI", "timestamp": "2026-06-01T10:00:00"},
        {"id": "2", "raw_text": "Market drops 200 points today.", "category": "Finance", "timestamp": "2026-06-01T11:00:00"}
    ]
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(raw_payload, f)
    print(f"[Bronze] Raw data landed at {output_path}")