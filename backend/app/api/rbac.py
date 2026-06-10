from fastapi import APIRouter
from pydantic import BaseModel

from app.core.permissions import ROLE_PERMISSIONS, has_permission

router = APIRouter()


class PermissionCheckRequest(BaseModel):
    role: str
    permission: str


@router.get("/roles")
def list_roles() -> dict[str, list[str]]:
    return {k: sorted(v) for k, v in ROLE_PERMISSIONS.items()}


@router.post("/check")
def check_permission(payload: PermissionCheckRequest) -> dict[str, bool]:
    return {"allowed": has_permission(payload.role, payload.permission)}