import base64
import hashlib
import hmac
import uuid
import secrets
import time

import jwt


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000
    )
    return f"{salt}${base64.urlsafe_b64encode(digest).decode('utf-8')}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, encoded_digest = stored_hash.split("$", 1)
    except ValueError:
        return False

    computed = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000
    )
    current = base64.urlsafe_b64encode(computed).decode("utf-8")
    return hmac.compare_digest(current, encoded_digest)


def create_access_token(subject: str, secret: str, ttl_seconds: int = 3600) -> str:
    now = int(time.time())
    payload = {
        "sub": subject,
        "iss": "init-saas",
        "aud": "init-saas-api",
        "jti": str(uuid.uuid4()),
        "iat": now,
        "nbf": now,
        "exp": now + ttl_seconds,
    }
    return jwt.encode(payload, secret, algorithm="HS256")


def decode_access_token(token: str, secrets_rotation: list[str]) -> dict:
    last_error: Exception | None = None
    for secret in secrets_rotation:
        try:
            return jwt.decode(
                token,
                secret,
                algorithms=["HS256"],
                audience="init-saas-api",
                issuer="init-saas",
            )
        except jwt.InvalidTokenError as exc:
            last_error = exc

    if last_error is not None:
        raise last_error

    raise jwt.InvalidTokenError("Aucun secret JWT disponible")