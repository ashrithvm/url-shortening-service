from sqlalchemy.orm import Session
from . import models, schemas

def create_url(db: Session, url: schemas.URLCreate, short_code: str) -> models.URL:
    db_url = models.URL(url=str(url.url), short_url=short_code)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url

def get_url_by_short_code(db: Session, short_code: str) -> models.URL | None:
    return db.query(models.URL).filter(models.URL.short_url == short_code).first()

def update_url(db: Session, short_code: str, url_update: schemas.URLUpdate) -> models.URL:
    db_url = get_url_by_short_code(db, short_code)

    if db_url:
        db_url.url = str(url_update.url)
        db.commit()
        db.refresh(db_url)
    return db_url

def increment_access_count(db: Session, short_code: str) -> None:
    db_url = get_url_by_short_code(db, short_code)
    if db_url:
        db_url.access_count += 1
        db.commit()
        db.refresh(db_url)
    return db_url

def delete_url(db: Session, short_code: str) -> None:
    db_url = get_url_by_short_code(db, short_code)
    if db_url:
        db.delete(db_url)
        db.commit()
        return True
    return False    