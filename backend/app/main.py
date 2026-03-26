from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.api import api_router
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.database import init_db

# Models
from app.models.post import Post

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Iniciando aplicacion y configurando base de datos...")
    await init_db()
    yield
    print("Apagando aplicacion...")

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL.rstrip("/")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas de la aplicacion
app.include_router(api_router)

@app.get("/db-check")
async def db_check():
    """Ruta para verificar el estado de la base de datos"""
    from sqlalchemy import text
    from app.db.database import AsyncSessionLocal
    
    try:
        async with AsyncSessionLocal() as session:
            await session.execute(text("SELECT 1"))
        return {"status": "ok", "message": "Conexion a la base de datos exitosa"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI backend"}
