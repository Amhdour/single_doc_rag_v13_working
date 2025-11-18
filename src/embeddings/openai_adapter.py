import os
import openai
import numpy as np
from .base import EmbeddingsBase

class OpenAIEmbeddings(EmbeddingsBase):
    def __init__(self, api_key: str | None = None, model: str = 'text-embedding-3-small', dim: int = 1536):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.model = model
        self.dim = dim
        if self.api_key:
            openai.api_key = self.api_key

    def embed_text(self, text: str):
        if not self.api_key:
            # deterministic offline embedding
            h = abs(hash(text)) % (10**8)
            rng = np.random.default_rng(h)
            return rng.random(self.dim).tolist()
        resp = openai.Embedding.create(model=self.model, input=text)
        return resp['data'][0]['embedding']

    def embed_texts(self, texts):
        if not self.api_key:
            return [self.embed_text(t) for t in texts]
        # OpenAI supports batch embedding
        resp = openai.Embedding.create(model=self.model, input=texts)
        return [d['embedding'] for d in resp['data']]
