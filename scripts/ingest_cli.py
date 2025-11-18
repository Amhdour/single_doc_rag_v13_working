#!/usr/bin/env python3
import typer
from pathlib import Path
from src.ingest.pipeline import ingest_file
app = typer.Typer()
@app.command()
def ingest(path: str):
    p = Path(path)
    if not p.exists():
        raise typer.Exit(code=1)
    n = ingest_file(str(p))
    print('Indexed', n)
if __name__=='__main__':
    app()
