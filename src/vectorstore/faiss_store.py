import os, pickle
import faiss, numpy as np
from typing import List, Dict, Any, Tuple
from .base import VectorStoreBase

class FaissVectorStore(VectorStoreBase):
    def __init__(self, dim: int = 1536, path: str = './vectors/faiss.index'):
        self.dim = dim
        self.path = path
        self.metadatas = []
        if os.path.exists(path):
            self.index = faiss.read_index(path)
            md_path = path + '.meta.pkl'
            if os.path.exists(md_path):
                with open(md_path,'rb') as f:
                    self.metadatas = pickle.load(f)
        else:
            # use IndexFlatIP and store normalized vectors
            self.index = faiss.IndexFlatIP(dim)

    def add_vectors(self, vectors: List[List[float]], metadatas: List[Dict[str,Any]] = None):
        arr = np.array(vectors).astype('float32')
        faiss.normalize_L2(arr)
        self.index.add(arr)
        if metadatas:
            self.metadatas.extend(metadatas)

    def search(self, query_vector: List[float], top_k: int = 5) -> List[Tuple[float, Dict[str,Any]]]:
        if self.index.ntotal==0:
            return []
        q = np.array(query_vector).astype('float32')
        faiss.normalize_L2(q.reshape(1,-1))
        D, I = self.index.search(q.reshape(1,-1), top_k)
        results = []
        for score, idx in zip(D[0], I[0]):
            if idx < len(self.metadatas):
                results.append((float(score), self.metadatas[idx]))
        return results

    def persist(self, path: str = None):
        p = path or self.path
        faiss.write_index(self.index, p)
        with open(p + '.meta.pkl','wb') as f:
            pickle.dump(self.metadatas, f)
