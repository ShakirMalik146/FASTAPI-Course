from contextlib import asynccontextmanager
import fastapi
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

if __package__:
    from .db import Post, create_db_and_tables, get_async_session
    from .schemas import PostCreate, PostResponse
else:
    from db import Post, create_db_and_tables, get_async_session
    from schemas import PostCreate, PostResponse


@asynccontextmanager
async def lifespan(_app: fastapi.FastAPI):
    del _app
    await create_db_and_tables()
    yield


app = fastapi.FastAPI(lifespan=lifespan)


async def _save_post(
    session: AsyncSession,
    *,
    caption: str,
    url: str,
    file_type: str,
    file_name: str,
) -> Post:
    post = Post(
        caption=caption,
        url=url,
        file_type=file_type,
        file_name=file_name,
    )
    session.add(post)
    await session.commit()
    await session.refresh(post)
    return post


@app.post("/upload")
async def upload_file(
    file: fastapi.UploadFile = fastapi.File(...),
    caption: str = fastapi.Form(""),
    session: AsyncSession = fastapi.Depends(get_async_session),
) -> PostResponse:
    return await _save_post(
        session,
        caption=caption,
        url="dummy url",
        file_type="photo",
        file_name=file.filename or "dummy name",
    )


@app.get("/feed")
async def get_feed(
    session: AsyncSession = fastapi.Depends(get_async_session),
) -> list[PostResponse]:
    result = await session.execute(select(Post).order_by(Post.created_at.desc()))
    return list(result.scalars().all())


@app.get("/posts")
async def get_all_posts(
    limit: int | None = None,
    session: AsyncSession = fastapi.Depends(get_async_session),
) -> list[PostResponse]:
    stmt = select(Post)
    if limit is not None:
        stmt = stmt.limit(limit)
    result = await session.execute(stmt)
    return list(result.scalars().all())


@app.get("/posts/{id}")
async def get_post(
    id: int,
    session: AsyncSession = fastapi.Depends(get_async_session),
) -> PostResponse:
    result = await session.execute(select(Post).where(Post.id == id))
    post = result.scalar_one_or_none()
    if not post:
        raise fastapi.HTTPException(status_code=404, detail="Post not found")
    return post


@app.post("/posts")
async def create_post(
    post: PostCreate,
    session: AsyncSession = fastapi.Depends(get_async_session),
) -> PostResponse:
    return await _save_post(
        session,
        caption=post.caption,
        url="dummy url",
        file_type="photo",
        file_name="dummy name",
    )