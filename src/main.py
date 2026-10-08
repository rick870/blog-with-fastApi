from sqlite3.dbapi2 import version
from fastapi import FastAPI
from src.core.config import settings
from src.models.author import Author
from src.models.post import Post
from src.models.tag import Tag
from src.api.routes import authors, posts, tags  # <-- Importas los 3 módulos

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

# --- Inclusión de routers con sus prefijos y tags ---

# Router de Tags (Etiquetas)
app.include_router(tags.router, prefix="/tags", tags=["Etiquetas (tags)"])

# Router de Authors (Autores)
app.include_router(authors.router, prefix="/authors", tags=["Autores"])

# Router de Posts (Publicaciones)
app.include_router(posts.router, prefix="/posts", tags=["Posts"]) 
