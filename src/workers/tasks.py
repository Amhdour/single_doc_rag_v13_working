from .celery_app import app
from src.ingest.pipeline import ingest_text

@app.task(bind=True, max_retries=3)
def ingest_document_task(self, text, source):
    try:
        return ingest_text(text, source=source)
    except Exception as e:
        raise self.retry(exc=e, countdown=10)
