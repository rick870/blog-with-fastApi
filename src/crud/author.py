from sqlalchemy.orm import Session
from src.models.author import Author
from src.schemas.author import AuthorCreate, AuthorUpdate

def get_author(db: Session, author_id: int):
    return db.query(Author).filter(Author.id == author_id).first()

def get_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Author).order_by(Author.id).offset(skip).limit(limit).all()

# 🌟 NUEVA FUNCIÓN: Buscar autor por email
def get_author_by_email(db: Session, email: str):
    return db.query(Author).filter(Author.email == email).first()

def create_author(db: Session, author: AuthorCreate):
    # 🌟 Verificamos si el email ya existe
    db_author = get_author_by_email(db, email=author.email)
    if db_author:
        return None  # Devolvemos None para que la ruta maneje el error
    
    db_author = Author(name=author.name, email=author.email)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author

def update_author(db: Session, author_id: int, author: AuthorUpdate):
    db_author = get_author(db, author_id)
    if db_author:
        update_data = author.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_author, key, value)
        db.commit()
        db.refresh(db_author)
    return db_author

def delete_author(db: Session, author_id: int):
    db_author = get_author(db, author_id)
    if db_author:
        db.delete(db_author)
        db.commit()
    return db_author