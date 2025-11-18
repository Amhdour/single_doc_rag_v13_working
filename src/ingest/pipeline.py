import os, json
from .loader import load_text, load_bytes
from .chunker import chunk_text
from src.embeddings.openai_adapter import OpenAIEmbeddings
from src.vectorstore.faiss_store import FaissVectorStore
from src.vectorstore.memory import MemoryVectorStore
from src.utils.pii import redact
from src.db import init_db, SessionLocal, Document, Chunk

init_db()

VECTORSTORE = None
EMB = OpenAIEmbeddings()

def init_store():
    global VECTORSTORE
    if VECTORSTORE is not None:
        return VECTORSTORE
    typ = os.getenv('VECTORSTORE_TYPE','memory')
    if typ == 'faiss':
        VECTORSTORE = FaissVectorStore(path=os.getenv('VECTORSTORE_PATH','./vectors/faiss.index'))
    else:
        VECTORSTORE = MemoryVectorStore()
    return VECTORSTORE

def ingest_file(path: str) -> int:
    text = load_text(path)
    return ingest_text(text, source=path)

def ingest_bytes(content: bytes, filename: str = '<bytes>') -> int:
    text = load_bytes(content)
    return ingest_text(text, source=filename)

def ingest_text(text: str, source: str = '<text>') -> int:
    store = init_store()
    text = redact(text)
    chunks = chunk_text(text)
    texts = [c for c,_ in chunks]
    metadatas = []
    # persist document and chunks into DB
    db = SessionLocal()
    doc = Document(title=None, source=source)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    for (c,m) in chunks:
        md = {'source': source, 'chunk_id': m['chunk_id']}
        metadatas.append({'source': source, 'chunk_id': m['chunk_id'], 'text': c})
        chunk = Chunk(document_id=doc.id, chunk_id=m['chunk_id'], text=c, metadata=json.dumps(md))
        db.add(chunk)
    db.commit()
    db.close()
    vectors = EMB.embed_texts(texts)
    store.add_vectors(vectors, metadatas=metadatas)
    # persist faiss if used
    try:
        store.persist()
    except Exception:
        pass
    return len(chunks)

def reindex_all():
    # placeholder: in prod, scan storage, re-embed, upsert
    return 0
