import sqlite3
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.core.settings import get_auth_secret
from app.core.security import create_access_token, hash_password, verify_password

router = APIRouter()

_DB_PATH = Path(__file__).resolve().parents[1] / "db" / "auth.sqlite3"


def _get_connection() -> sqlite3.Connection:
    _DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(_DB_PATH, timeout=10, isolation_level=None)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            email TEXT PRIMARY KEY,
            password_hash TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def _normalize_email(email: str) -> str:
    candidate = email.strip().lower()
    if "@" not in candidate:
        raise HTTPException(status_code=422, detail="Email invalide")
    return candidate


class RegisterRequest(BaseModel):
    email: str
    password: str = Field(min_length=8)


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/register")
def register(payload: RegisterRequest) -> dict[str, str]:
    key = _normalize_email(payload.email)
    with _get_connection() as conn:
        conn.execute("BEGIN IMMEDIATE")
        existing = conn.execute("SELECT email FROM users WHERE email = ?", (key,)).fetchone()
        if existing is not None:
            raise HTTPException(status_code=409, detail="Utilisateur deja inscrit")

        conn.execute(
            "INSERT INTO users(email, password_hash) VALUES(?, ?)",
            (key, hash_password(payload.password)),
        )
        conn.commit()

    return {"message": "Utilisateur cree"}


@router.post("/login")
def login(payload: LoginRequest) -> dict[str, str]:
    key = _normalize_email(payload.email)
    with _get_connection() as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE email = ?",
            (key,),
        ).fetchone()

    if row is None or not verify_password(payload.password, row[0]):
        raise HTTPException(status_code=401, detail="Identifiants invalides")

    token = create_access_token(subject=key, secret=get_auth_secret())
    return {"access_token": token, "token_type": "bearer"}