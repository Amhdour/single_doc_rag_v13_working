from .base import VectorStoreBase
from typing import List, Dict, Any, Tuple
import numpy as np

class MemoryVectorStore(VectorStoreBase):
    def __init__(self):
        self.vectors = []
        self.metadatas = []

    def add_vectors(self, vectors: List[List[float]], metadatas: List[Dict[str,Any]] = None):
        self.vectors.extend(vectors)
        if metadatas:
            self.metadatas.extend(metadatas)

    def search(self, query_vector: List[float], top_k: int = 5) -> List[Tuple[float, Dict[str,Any]]]:
        if not self.vectors:
            return []
        arr = np.array(self.vectors)
        q = np.array(query_vector)
        sims = (arr @ q) / (np.linalg.norm(arr, axis=1) * (np.linalg.norm(q) + 1e-12))
        idx = sims.argsort()[::-1][:top_k]
        return [(float(sims[i]), self.metadatas[i]) for i in idx]

    def persist(self, path: str):
        pass
