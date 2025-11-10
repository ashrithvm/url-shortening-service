from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud, utils
from .database import engine, get_db
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Shortening Service", version="1.0.0", description="A simple URL shortening service API.")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.post("/shorten", response_model=schemas.URLResponse, status_code=status.HTTP_201_CREATED)
def create_short_url(url_data: schemas.URLCreate, db: Session = Depends(get_db)):
    short_code = utils.generate_unique_short_code(db)
    return crud.create_url(db, url_data, short_code)

@app.get("/shorten/{short_code}", response_model=schemas.URLResponse)
def get_url(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_short_code(db, short_code)
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    crud.increment_access_count(db, short_code)
    return db_url

@app.put("/shorten/{short_code}", response_model=schemas.URLResponse)
def update_url(short_code: str, url_update: schemas.URLUpdate, db: Session = Depends(get_db)):
    db_url = crud.update_url(db, short_code, url_update)
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return db_url

@app.delete("/shorten/{short_code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_url(short_code: str, db: Session = Depends(get_db)):
    success = crud.delete_url(db, short_code)
    if not success:
        raise HTTPException(status_code=404, detail="URL not found")
    return None

@app.get("/shorten/{short_code}/stats", response_model=schemas.URLStats)
def get_url_stats(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_short_code(db, short_code)
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return db_url

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    db_url = crud.increment_access_count(db, short_code)
    
    if not db_url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )
    
    return RedirectResponse(url=db_url.url)