from sqlalchemy.orm import Session
from . import models, schemas

def create_url(db: Session, url: schemas.URLCreate, short_code: str) -> models.URL:
    db_url = models.URL(url=str(url.url), short_url=short_code)