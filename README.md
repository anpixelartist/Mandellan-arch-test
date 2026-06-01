# 🏅 Mini Medallion Pipeline

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Manipulation-150458?logo=pandas)
![Architecture](https://img.shields.io/badge/Architecture-Medallion-FFD700)

A lightweight, local implementation of the **Medallion Data Architecture** (Bronze, Silver, Gold) built entirely from scratch using Python, Pandas, and PyArrow. 

This project simulates an end-to-end news intelligence text-processing pipeline, demonstrating how to decouple data extraction, cleaning (NLP preprocessing), and business-level aggregation.

---

## 🏗️ Architecture Overview

The pipeline is divided into three distinct layers, ensuring data quality and preventing the loss of original payloads:

| Layer | State | Purpose in this Pipeline | Storage Format |
| :--- | :--- | :--- | :--- |
| **🥉 Bronze** | Raw | Ingests messy, raw JSON payloads (simulated scraping/API data) containing duplicates, nulls, and HTML tags. Append-only. | `.json` |
| **🥈 Silver** | Cleaned | Deduplicates records, drops corrupt data, strips HTML via Regex, and enforces schema/datatypes. | `.parquet` |
| **🥇 Gold** | Business-Ready | Aggregates the clean text data into usable metrics (e.g., daily article counts by category) for downstream BI/UI consumption. | `.csv` |

---

## 📂 Project Structure

A modular design separating data logic by layer:

```text
mini-medallion-pipeline/
├── data/                  # Local storage (Ignored by Git)
│   ├── bronze/            # 🥉 Raw payloads land here
│   ├── silver/            # 🥈 Clean tabular data
│   └── gold/              # 🥇 Aggregated metrics
├── src/                   # Core pipeline modules
│   ├── __init__.py
│   ├── bronze.py          # Extraction logic
│   ├── silver.py          # Transformation & NLP cleaning logic
│   └── gold.py            # Aggregation logic
├── main.py                # Pipeline orchestrator
├── requirements.txt       # Dependencies
└── .gitignore             # Version control rules