from fastapi import Request
from fastapi.responses import JSONResponse
from app.utiles.jwt_handler import verify_access_token

# routes that do NOT require JWT
SKIP_PATHS = [
    "/auth/login",
    "/auth/register",
    "/docs",
    "/redoc",
    "/openapi.json"
]
async def jwt_middleware(request: Request, call_next):

    path = request.url.path

    # 1️⃣ Skip validation for login + register
    if path in SKIP_PATHS:
        return await call_next(request)

    # 2️⃣ Read Authorization header
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return JSONResponse(
            status_code=401,
            content={"error": "Authorization header missing"}
        )

    if not auth_header.startswith("Bearer "):
        return JSONResponse(
            status_code=401,
            content={"error": "Invalid token format. Expected: Bearer <token>"}
        )

    token = auth_header.replace("Bearer ", "").strip()

    # 3️⃣ Validate JWT
    payload = verify_access_token(token)

    if payload is None:
        return JSONResponse(
            status_code=403,
            content={"error": "Invalid or expired token"}
        )

    # 4️⃣ Attach user id to request (optional)
    request.state.user_id = payload.get("user_id")

    # 5️⃣ Continue to controller
    return await call_next(request)
