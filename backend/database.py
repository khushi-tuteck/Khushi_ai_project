import chromadb
from sentence_transformers import SentenceTransformer
from functools import lru_cache

# ✅ Use PersistentClient for disk storage
client = chromadb.PersistentClient(path="vector_store/chroma")

# ✅ Create or load collection
collection = client.get_or_create_collection(name="company_policies")

# ✅ Load embedding model
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# ---------- Add Documents ----------
def add_data_to_chroma(docs, ids):
    """Add company data to ChromaDB with embeddings"""
    embeddings = embedder.encode(docs).tolist()
    collection.add(documents=docs, ids=ids, embeddings=embeddings)
    print("✅ Data added to Chroma successfully!")


# ---------- Query Documents ----------
@lru_cache(maxsize=50)
def query_chroma(query, n_results=2):
    """Semantic search using embeddings"""
    query_embedding = embedder.encode([query]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=n_results)

    if "documents" in results and results["documents"]:
        return results["documents"][0]
    else:
        return []
