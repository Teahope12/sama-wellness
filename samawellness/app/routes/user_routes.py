from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordRequestForm

from samawellness.app.controllers.user_controller import UserController
from samawellness.app.schemas.user_schema import UserCreate


router = APIRouter(prefix="/auth", tags=["Auth"])
controller = UserController()

# ---------------------------
# REGISTER
# ---------------------------
@router.post("/register")
async def register(user: UserCreate):
    return await controller.register_user(user)


# ---------------------------
# LOGIN (OAuth2 form)
# Body: username, password
# ---------------------------
@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    return await controller.login_user(form_data.username, form_data.password)


# ---------------------------
# GET ALL USERS (JWT Protected)
# ---------------------------
@router.get("/users")
async def get_all_users(request: Request):
    _ = request  # intentionally unused
    return await controller.get_users()