from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime

class URLCreate(BaseModel):
    url: HttpUrl

class URLUpdate(BaseModel):
    url: HttpUrl

class URLResponse(BaseModel):
    id: int
    url: str
    short_code: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class URLStats(URLResponse):
    access_count: int

    class Config:
        from_attributes = True