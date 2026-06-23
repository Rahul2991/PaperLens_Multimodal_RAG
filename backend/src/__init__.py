from fastapi import FastAPI
from routes import auth, chat, admin, user
from src.auth.routes import auth_router

version = "v1"

description = """A Backend for interacting with a chatbot service."""

version_prefix = f"/api/{version}"

app = FastAPI(
    title="Paperlens Multimodal RAG",
    description=description,
    version=version,
)

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
app.include_router(user.router, prefix="/user", tags=["user"])

app.include_router(auth_router, prefix=f"{version_prefix}/auth", tags=["auth"])
