from fastapi import HTTPException
from samawellness.app.models.user_model import UserModel
from samawellness.app.utiles.passwordHash import verify_password, hash_password
from samawellness.app.utiles.jwt_handler import create_access_token



class UserController:

    # ---------------------------
    # REGISTER USER
    # ---------------------------
    @staticmethod
    async def register_user(data):
        # Check if email already exists
        existing = await UserModel.find_by_email(data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")

        # Convert Pydantic model → dict
        user_dict = data.dict()

        # Hash password
        user_dict["password"] = hash_password(user_dict["password"])

        # Save user
        new_user = await UserModel.create(user_dict)

        return {
            "message": "User registered successfully",
            "user": new_user
        }

    # ---------------------------
    # LOGIN USER
    # ---------------------------
    @staticmethod
    async def login_user(email: str, password: str):

        # 1. Find user by email
        user = await UserModel.find_by_email(email)
        if not user:
            raise HTTPException(status_code=400, detail="Invalid email or password")

        # 2. Verify password
        if not verify_password(password, user["password"]):
            raise HTTPException(status_code=400, detail="Invalid email or password")

        # 3. OPTIONAL — Check email verification
        # if not user.get("is_verified"):
        #     raise HTTPException(status_code=401, detail="Email not verified")

        # 4. Create JWT token
        token = create_access_token({
            "user_id": str(user["id"]),
            "email": user["email"]
        })

        # 5. Return response
        return {
            "message": "Login successful",
            "access_token": token,
            "token_type": "bearer"
        }

    # ---------------------------
    # GET ALL USERS
    # ---------------------------
    @staticmethod
    async def get_users():
        return await UserModel.get_all()
