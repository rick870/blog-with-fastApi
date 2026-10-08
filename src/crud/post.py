from sqlalchemy.orm import Session
from src.models.post import Post
from src.models.tag import Tag
from src.schemas.post import PostCreate, PostUpdate


# Obtener un post por ID
def get_post(db: Session, post_id: int):
    return db.query(Post).filter(Post.id == post_id).first()


# Obtener todos los posts (con paginación)
def get_posts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Post).order_by(Post.id).offset(skip).limit(limit).all()


# Crear un post (con sus etiquetas)
def create_post(db: Session, post: PostCreate):
    # 1. Separamos los tag_ids del resto de los datos
    post_data = post.model_dump(exclude={"tag_ids"})
    
    # 2. Creamos el post con los datos básicos
    db_post = Post(**post_data)
    
    # 3. Si vienen tag_ids, buscamos las etiquetas y las asociamos
    if post.tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(post.tag_ids)).all()
        db_post.tags = tags
    
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


# Actualizar un post (con sus etiquetas)
def update_post(db: Session, post_id: int, post: PostUpdate):
    db_post = get_post(db, post_id)
    if db_post:
        # 1. Actualizamos solo los campos que vienen en el schema (excluyendo tag_ids)
        update_data = post.model_dump(exclude_unset=True, exclude={"tag_ids"})
        for key, value in update_data.items():
            setattr(db_post, key, value)
        
        # 2. 🌟 Solo actualizamos tags si el usuario los envió explícitamente
        if post.tag_ids is not None:
            tags = db.query(Tag).filter(Tag.id.in_(post.tag_ids)).all()
            db_post.tags = tags
        
        db.commit()
        db.refresh(db_post)
    return db_post


from sqlalchemy import text  # <-- IMPORTANTE: Agrega este import al inicio del archivo

def delete_post(db: Session, post_id: int):
    db_post = get_post(db, post_id)
    if db_post:
        # 1. Borramos manualmente las filas de la tabla intermedia
        db.execute(
            text("DELETE FROM posts_tags WHERE post_id = :post_id"),
            {"post_id": post_id}
        )
        db.commit()
        
        # 2. Ahora sí, borramos el post
        db.delete(db_post)
        db.commit()
    return db_post