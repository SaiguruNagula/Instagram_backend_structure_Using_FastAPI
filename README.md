# FastAPI Blog API

A simple FastAPI application with PostgreSQL persistence, user registration, and token-based login. The project includes endpoints for posts and users, with JWT authentication for login.

## Features

- Create, read, update, and delete posts
- Register new users with password hashing
- User login using OAuth2 password flow
- SQLAlchemy models and PostgreSQL database integration
- Modular router structure under `app/routers`

## Project Structure

- `app/main.py` — FastAPI app entrypoint and router registration
- `app/database.py` — SQLAlchemy database setup and session management
- `app/model.py` — SQLAlchemy models for `Post` and `user`
- `app/schemas.py` — Pydantic request/response schemas
- `app/utils.py` — password hashing and verification helpers
- `app/oauth2.py` — JWT access token creation
- `app/routers/post.py` — post CRUD endpoints
- `app/routers/user.py` — user registration and retrieval
- `app/routers/auth.py` — login endpoint

## Requirements

- Python 3.13+
- PostgreSQL database
- Virtual environment (recommended)

## Dependencies

Install required packages in your virtual environment:

```powershell
python -m pip install fastapi uvicorn sqlalchemy psycopg[binary] passlib[bcrypt] python-jose
```

## Database Setup

The application expects a PostgreSQL database connection matching the credentials in `app/database.py`:

```python
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg://postgres:root@localhost/fastapi"
```

Update this string if your database name, user, password, or host differ.

Create the database before running the app:

```powershell
createdb fastapi
```

or use your preferred PostgreSQL client.

## Run the App

From the project root:

```powershell
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Endpoints

### Root

- `GET /`
- Returns a welcome message.

### Posts

- `GET /post/` — list all posts
- `POST /post/` — create a post
- `GET /post/{id}` — retrieve a single post
- `PUT /post/{id}` — update a post
- `DELETE /post/{id}` — delete a post

Example create payload:

```json
{
  "Title": "My first post",
  "content": "This is the content of the post",
  "published": true
}
```

### Users

- `POST /user/` — register a new user
- `GET /user/{id}` — retrieve a user by id

Example register payload:

```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```

### Authentication

- `POST /login` — request an access token

This endpoint expects form data with `username` and `password`. The `username` field should contain the user email.

Example form fields:

- `username`: `user@example.com`
- `password`: `strongpassword`

Response example:

```json
{
  "Token": "<jwt_token>",
  "token_type": "bearer"
}
```

## Notes

- Passwords are hashed using `bcrypt`.
- JWT tokens are created with a fixed secret in `app/oauth2.py`.
- If you want to use environment variables, update `app/database.py` and `app/oauth2.py` accordingly.
