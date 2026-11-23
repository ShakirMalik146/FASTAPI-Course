from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

text_posts = {
    1: {"id": 1, "title": "Backend Tip", "content": "Keep API routes thin and put business logic inside service functions."},
    2: {"id": 2, "title": "Database Rule", "content": "Index columns you frequently filter or join on in PostgreSQL."},
    3: {"id": 3, "title": "Memory Guard", "content": "Validate facts before writing them into shared agent memory."},
    4: {"id": 4, "title": "Quote", "content": "Simplicity is prerequisite for reliability."},
    5: {"id": 5, "title": "Testing Habit", "content": "Write a pytest check for every bug you fix so it stays fixed."},
    6: {"id": 6, "title": "Token Budget", "content": "Cap max steps per agent loop to prevent runaway API costs."},
    7: {"id": 7, "title": "Game Dev Note", "content": "Use delta time for movement so physics stay frame-rate independent."},
    8: {"id": 8, "title": "Git Workflow", "content": "Commit small, clear changes often with descriptive messages."},
    9: {"id": 9, "title": "Question", "content": "Do you prefer FastAPI or Django for your first project?"},
    10: {"id": 10, "title": "Mini Announcement", "content": "Starting clean, modular Python code in VS Code today."},
}

@app.get("/posts")
def get_all_posts(limit: int):
    posts = list(text_posts.values())
    if limit:
        return posts[:limit]
    return posts


@app.get("/posts/{id}")
def get_post(id: int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not Found")
    return text_posts[id]

@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post         
