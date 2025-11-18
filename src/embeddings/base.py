from typing import List

class EmbeddingsBase:
    def embed_text(self, text: str) -> List[float]:
        raise NotImplementedError
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        return [self.embed_text(t) for t in texts]
