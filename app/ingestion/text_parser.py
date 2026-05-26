from app.ingestion.table_extractor import extract_tables

tables = extract_tables("data/raw/dataset.pdf")

print(tables[0].df)