# FASTAPI-Course

A small social media app I built while learning FastAPI. Think of it as a tiny Instagram clone — you can sign up, log in, upload images or videos with a caption, see everyone's posts in a feed, and delete your own posts.

I mostly built this to get comfortable with things like async database access, JWT authentication, and file uploads. The frontend is a simple Streamlit app that talks to the API, so the focus stays on the backend.

## What it does

- **User accounts** — register, login, logout, password reset, all handled with JWT tokens (via `fastapi-users`)
- **Uploads** — upload an image or video with a caption; files get stored on ImageKit, not on disk
- **Feed** — shows everyone's posts, newest first, with the author's email
- **Delete your own posts** — you can only delete posts that belong to you (the API checks)

## Tech stack

- **FastAPI** + **Uvicorn** for the API
- **SQLAlchemy 2.0** (async) with **SQLite** via aiosqlite — no database server needed
- **fastapi-users** for the auth side of things
- **ImageKit** for image/video storage
- **Streamlit** for the frontend
- **uv** for managing dependencies and the virtualenv

## Running it locally

You'll need Python 3.14+ and [uv](https://docs.astral.sh/uv/) installed.

```bash
# clone and install dependencies
git clone https://github.com/ShakirMalik146/FASTAPI-Course.git
cd FASTAPI-Course
uv sync
```

Create a `.env` file in the project root with your ImageKit credentials:

```env
IMAGEKIT_PRIVATE_KEY=your_private_key
IMAGEKIT_PUBLIC_KEY=your_public_key
IMAGEKIT_URL_ENDPOINT=your_endpoint_url
```

(You can get these for free from [imagekit.io](https://imagekit.io).)

Then run the backend:

```bash
python main.py
# API will be at http://localhost:8000 — docs at http://localhost:8000/docs
```

And in a second terminal, the frontend:

```bash
uv run streamlit run app/frontend.py
```

## API at a glance

| Method | Endpoint        | What it does                     |
|--------|-----------------|----------------------------------|
| POST   | `/auth/register`| Create an account                |
| POST   | `/auth/jwt/login` | Log in, returns a JWT          |
| POST   | `/upload`       | Upload an image/video (auth)     |
| GET    | `/feed`         | Get all posts (auth)             |
| DELETE | `/posts/{id}`   | Delete one of your posts (auth)  |

Full interactive docs are auto-generated at `/docs` when the server is running.

## Notes

- This is a learning project, so the code favors clarity over cleverness.
- Database is just a local SQLite file — created automatically on startup.
- Not production-ready by any means, but it works and it was fun to build.
