from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings
from app.models.base import Base

from sqlalchemy.engine.url import make_url

# Crear el motor asincrono
engine = create_async_engine(settings.DATABASE_URL, echo=True)

# Crear la fabrica de sesiones
AsyncSessionLocal = async_sessionmaker(
    bind=engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# Funcion para obtener la sesion (u dependencia de FastAPI)
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session

# Funcion para inicializar las tablas
async def init_db():
    from sqlalchemy import text
    url = make_url(settings.DATABASE_URL)
    print(f"DEBUG: Config DATABASE_URL: {url.database} en host: {url.host}")
    
    async with engine.begin() as conn:
        # Consultar informacion de la base de datos real
        res = await conn.execute(text("SELECT current_database(), current_user, version()"))
        db_info = res.fetchone()
        print(f"DEBUG: CONEXION REAL ESTABLECIDA CON: {db_info}")
        
        print(f"DEBUG: Tablas registradas en Metadata: {Base.metadata.tables.keys()}")
        # Esto crea todas las tablas definidas en los modelos que heredan de Base
        await conn.run_sync(Base.metadata.create_all)
        
        # Verificar si la tabla 'posts' existe en el esquema publico ahora
        res_tables = await conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
        tables = res_tables.fetchall()
        print(f"DEBUG: Tablas en esquema 'public': {[t[0] for t in tables]}")

    print("DEBUG: Finalizada inicializacion de BD")