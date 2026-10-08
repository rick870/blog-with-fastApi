from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# --- Importamos los schemas que vamos a anidar ---
from src.schemas.author import AuthorResponse
from src.schemas.tag import Tag


# --- Base ---
class PostBase(BaseModel):
    title: str
    content: str
    published: bool = False
    author_id: int


# --- Crear ---
class PostCreate(PostBase):
    tag_ids: Optional[List[int]] = []


# --- Actualizar ---
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None
    author_id: Optional[int] = None
    tag_ids: Optional[List[int]] = None


# --- Respuesta ---
class PostResponse(PostBase):
    id: int
    created_at: datetime
    published_at: Optional[datetime] = None
    
    # 🌟 Aquí está la magia: Anidamos los schemas
    author: AuthorResponse  # <-- Devuelve el objeto completo del autor
    tags: List[Tag] = []     # <-- Devuelve la lista completa de etiquetas

    class Config:
        from_attributes = True  # <-- Sin coma al final, es un booleano