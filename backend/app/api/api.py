from fastapi import APIRouter
from app.api.routes import posts

api_router = APIRouter(prefix='/api')

api_router.include_router(posts.post_router)