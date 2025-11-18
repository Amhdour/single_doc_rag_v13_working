from fastapi import FastAPI, UploadFile, File, HTTPException, Request, Depends
from pydantic import BaseModel
from src.ingest.pipeline import ingest_bytes, init_store, VECTORSTORE
from src.embeddings.openai_adapter import OpenAIEmbeddings
from src.qa.reader import Reader
from src.utils.auth import require_api_key
import os

app = FastAPI(title='Single-Document QA RAG v13 - Working')

EMB = OpenAIEmbeddings()

class QueryRequest(BaseModel):
    question: str
    top_k: int = 3

@app.get('/health')
async def health():
    return {'status':'ok'}

@app.post('/ingest', dependencies=[Depends(require_api_key)])
async def ingest(file: UploadFile = File(...)):
    content = await file.read()
    try:
        count = ingest_bytes(content, filename=file.filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {'filename': file.filename, 'chunks_indexed': count}

@app.post('/query', dependencies=[Depends(require_api_key)])
async def query(req: QueryRequest):
    qvec = EMB.embed_text(req.question)
    store = init_store()
    results = store.search(qvec, top_k=req.top_k)
    contexts = [m.get('text','') for _, m in results]
    reader = Reader()
    answer = reader.answer(req.question, contexts)
    return {'answer': answer, 'sources': [m for _, m in results]}
