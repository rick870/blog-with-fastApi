from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .deps import get_db  # ✅ Un solo punto porque deps.py está en la misma carpeta
from src.schemas.post import PostCreate, PostUpdate, PostResponse
from src.crud import post as crud_post

router = APIRouter()

@router.get("/", response_model=List[PostResponse])
def read_posts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_post.get_posts(db, skip=skip, limit=limit)

@router.post("/", response_model=PostResponse)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    return crud_post.create_post(db=db, post=post)

@router.get("/{post_id}", response_model=PostResponse)
def read_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud_post.get_post(db, post_id=post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    return db_post

@router.put("/{post_id}", response_model=PostResponse)
def update_post(post_id: int, post: PostUpdate, db: Session = Depends(get_db)):
    db_post = crud_post.get_post(db, post_id=post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    return crud_post.update_post(db=db, post_id=post_id, post=post)

@router.delete("/{post_id}", response_model=dict)  # <-- Cambia a dict
def delete_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud_post.get_post(db, post_id=post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    
    crud_post.delete_post(db=db, post_id=post_id)
    
    return {"message": "Post eliminado correctamente", "post_id": post_id}  # <-- Devuelve un mensaje simple