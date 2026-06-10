ROLE_PERMISSIONS: dict[str, set[str]] = {
    "admin": {"users:read", "users:write", "tenant:manage"},
    "manager": {"users:read", "tenant:read"},
    "viewer": {"users:read"},
}


def has_permission(role: str, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, set())