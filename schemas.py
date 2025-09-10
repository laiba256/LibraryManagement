# schemas.py
from pydantic import BaseModel
from typing import Optional

class BookCreate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    year: Optional[int] = None
