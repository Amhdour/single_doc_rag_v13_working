from typing import List, Dict

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200):
    if not text:
        return []
    chunks = []
    start = 0
    length = len(text)
    chunk_id = 0
    while start < length:
        end = min(start + chunk_size, length)
        chunk = text[start:end]
        metadata = {'chunk_id': chunk_id, 'start': start, 'end': end}
        chunks.append((chunk, metadata))
        chunk_id += 1
        start = max(end - overlap, end)
    return chunks
