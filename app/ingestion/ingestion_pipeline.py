from app.ingestion.table_extractor import extract_tables
from app.ingestion.serialiser import serialize_company
from app.ingestion.chunker import create_chunks
from app.retrieval.vectorstore import store_chunks

def run_ingestion(pdf_path):

    tables = extract_tables(pdf_path)

    companies = []

    table = tables[0].df

    for i in range(1, len(table)):

        row = table.iloc[i]

        company = serialize_company(row)

        companies.append(company)

    chunks = create_chunks(companies)

    store_chunks(chunks)

    print("Ingestion completed successfully.")