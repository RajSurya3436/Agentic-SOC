import chromadb
from chromadb.utils import embedding_functions

# Set up ChromaDB locally
client = chromadb.PersistentClient(path="./soc_memory")

# Use sentence-transformers for embeddings
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create or load collection
collection = client.get_or_create_collection(
    name="incidents",
    embedding_function=ef
)

def is_duplicate(alert_id):
    results = collection.get(ids=[alert_id])
    return len(results["ids"]) > 0

def store_incident(alert_id, severity, summary, action):
    collection.add(
        ids=[alert_id],
        documents=[summary],
        metadatas=[{"severity": severity, "action": action}]
    )
    print(f"Stored {alert_id} in memory.")

if __name__ == "__main__":
    # Quick test
    store_incident("ALT001", "HIGH", "Multiple failed SSH logins from 192.168.1.10", "Block IP")
    print("Is duplicate?", is_duplicate("ALT001"))
    print("Is duplicate?", is_duplicate("ALT002"))