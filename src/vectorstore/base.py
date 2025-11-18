from typing import List, Dict, Any

class VectorStoreBase:
    def add_vectors(self, vectors: List[List[float]], metadatas: List[Dict[str,Any]] = None):
        raise NotImplementedError
    def search(self, query_vector: List[float], top_k: int = 5):
        raise NotImplementedError
    def persist(self, path: str):
        raise NotImplementedError
