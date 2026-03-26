from fastapi import APIRouter, HTTPException
from app.schemas.post import CreatePostRequest, PostResponse

post_router = APIRouter(prefix='/posts', tags=['posts'])


text_posts = {
    "1": {
        "title": "Post 1",
        "content": "Content 1"
    },
    "2": {
        "title": "Post 2",
        "content": "Content 2"
    }
}

@post_router.get("/")
def get_all_posts():
    return text_posts

@post_router.get("/{post_id}")
def get_post(post_id: str):
    if post_id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts.get(post_id)

@post_router.post("/", response_model=PostResponse)
def create_post(post: CreatePostRequest):
    pass    

@post_router.delete("/{post_id}")
def delete_post(post_id: str):
    if post_id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    del text_posts[post_id]
    return {"message": "Post deleted successfully"}