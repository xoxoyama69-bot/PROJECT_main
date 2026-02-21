import inspect
try:
    from letta_client import Letta
except ImportError:
    print("letta_client not installed.")
    exit(1)

client = Letta(base_url="http://localhost:8283")

print("--- Listing Embedding Models ---")
try:
    if hasattr(client.models, 'embeddings'):
        embeddings = client.models.embeddings.list()
        print(f"Embeddings: {embeddings}")
except Exception as e:
    print(f"Error: {e}")
