from fastapi.testclient import TestClient
from src.api.server import app
import io, os

client = TestClient(app)

def test_ingest_and_query_cycle():
    # Use API key header as in .env.example
    headers = {'x-api-key': os.getenv('API_KEY','changeme')}
    r = client.post('/ingest', files={'file': ('doc.md', io.BytesIO(b'Hello world from integration test'))}, headers=headers)
    assert r.status_code == 200
    q = {'question': 'Hello world', 'top_k': 1}
    r2 = client.post('/query', json=q, headers=headers)
    assert r2.status_code == 200
    j = r2.json()
    assert 'answer' in j
