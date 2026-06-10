from fastapi import FastAPI

app = FastAPI(title="crm-pme API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
from app.api.auth import router as auth_router
app.include_router(auth_router, prefix="/auth", tags=["auth"])
from app.api.rbac import router as rbac_router
app.include_router(rbac_router, prefix="/rbac", tags=["rbac"])
