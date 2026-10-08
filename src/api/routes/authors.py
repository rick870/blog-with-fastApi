from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src.api.routes.deps import get_db
from src.schemas.author import AuthorCreate, AuthorUpdate, AuthorResponse
from src.crud import author as crud_author

router = APIRouter()

@router.get("/", response_model=List[AuthorResponse])
def read_authors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_author.get_authors(db, skip=skip, limit=limit)

@router.post("/", response_model=AuthorResponse)
def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    # 🌟 Verificamos si el CRUD devolvió None (email duplicado)
    db_author = crud_author.create_author(db=db, author=author)
    if db_author is None:
        raise HTTPException(
            status_code=400, 
            detail="El email ya está registrado"
        )
    return db_author

@router.get("/{author_id}", response_model=AuthorResponse)
def read_author(author_id: int, db: Session = Depends(get_db)):
    db_author = crud_author.get_author(db, author_id=author_id)
    if not db_author:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return db_author

@router.put("/{author_id}", response_model=AuthorResponse)
def update_author(author_id: int, author: AuthorUpdate, db: Session = Depends(get_db)):
    db_author = crud_author.get_author(db, author_id=author_id)
    if not db_author:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return crud_author.update_author(db=db, author_id=author_id, author=author)

@router.delete("/{author_id}", response_model=AuthorResponse)
def delete_author(author_id: int, db: Session = Depends(get_db)):
    db_author = crud_author.get_author(db, author_id=author_id)
    if not db_author:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return crud_author.delete_author(db=db, author_id=author_id)