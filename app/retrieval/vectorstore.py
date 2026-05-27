import chromadb

client = chromadb.PersistentClient(
    path='data/vectorstore'
)

collection = client.get_or_create_collection(
    name='placements'
)

def store_chunks(chunks):

    for idx, chunk in enumerate(chunks):

        collection.add(
            documents=[chunk["text"]],
            metadatas=[chunk["metadata"]],
            ids=[str(idx)]
        )