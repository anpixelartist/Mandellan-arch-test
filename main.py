from src.bronze import extract_to_bronze
from src.silver import clean_to_silver
from src.gold import aggregate_to_gold

if __name__ == "__main__":
    print("Starting Medallion Pipeline...\n")
    extract_to_bronze()
    clean_to_silver()
    aggregate_to_gold()
    print("\nPipeline execution complete!")