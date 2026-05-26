import camelot

def extract_tables(pdf_path):
    tables = camelot.read_pdf(
        pdf_path,
        pages='all',
        flavor='stream'
    )

    return tables

from app.ingestion.table_extractor import extract_tables

tables = extract_tables("data/raw/dataset.pdf")

print(tables[0].df)