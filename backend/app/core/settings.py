import os


def get_auth_secret() -> str:
    """Retourne le secret JWT principal selon l'environnement."""
    secret = os.getenv("AUTH_SECRET")
    app_env = os.getenv("APP_ENV", "dev").lower()

    if secret:
        return secret

    if app_env in {"prod", "production"}:
        raise RuntimeError("AUTH_SECRET est obligatoire en production")

    return "dev-secret-change-me"


def get_auth_secret_rotation() -> list[str]:
    """Retourne les secrets utilises pour la verification (rotation)."""
    current = get_auth_secret()
    previous = os.getenv("AUTH_SECRET_PREVIOUS", "")
    previous_list = [s.strip() for s in previous.split(",") if s.strip()]
    return [current, *previous_list]