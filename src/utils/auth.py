from fastapi import Header, HTTPException
import os, jwt
from typing import Optional

def require_api_key(x_api_key: Optional[str] = Header(None)):
    expected = os.getenv('API_KEY')
    if expected and x_api_key != expected:
        raise HTTPException(status_code=401, detail='Invalid API Key')
    return True
