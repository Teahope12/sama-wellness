import datetime
import bcrypt
from bson import ObjectId

from samawellness.app.db.mongo import db
from samawellness.app.utiles.mongodb_helper import convert_objectid


class UserModel:
    collection = db["users"]

    # --------------------------------------
    # PASSWORD HELPERS
    # --------------------------------------
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash plain text password."""
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """Verify password matches hashed stored password."""
        return bcrypt.checkpw(password.encode(), hashed_password.encode())

    # --------------------------------------
    # CREATE USER
    # --------------------------------------
    @staticmethod
    async def create(user_dict: dict):
        # Hash password before saving
        if "password" in user_dict:
            user_dict["password"] = UserModel.hash_password(user_dict["password"])

        user_dict["created_at"] = datetime.datetime.utcnow()
        user_dict["updated_at"] = datetime.datetime.utcnow()

        result = await UserModel.collection.insert_one(user_dict)
        new_user = await UserModel.collection.find_one({"_id": result.inserted_id})
        return convert_objectid(new_user)

    # --------------------------------------
    # FIND USER METHODS
    # --------------------------------------
    @staticmethod
    async def get_all():
        docs = []
        async for doc in UserModel.collection.find():
            docs.append(convert_objectid(doc))
        return docs

    @staticmethod
    async def find_by_email(email: str):
        doc = await UserModel.collection.find_one({"email": email})
        return convert_objectid(doc) if doc else None

    @staticmethod
    async def find_by_verification_token(token: str):
        doc = await UserModel.collection.find_one({"verification_token": token})
        return convert_objectid(doc) if doc else None

    @staticmethod
    async def find_by_magic_link_token(token: str):
        doc = await UserModel.collection.find_one({"magic_link_token": token})
        return convert_objectid(doc) if doc else None

    # --------------------------------------
    # UPDATE USER
    # --------------------------------------
    @staticmethod
    async def update_user(user_id: str, update_dict: dict):
        update_dict["updated_at"] = datetime.datetime.utcnow()

        await UserModel.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": update_dict}
        )

        doc = await UserModel.collection.find_one({"_id": ObjectId(user_id)})
        return convert_objectid(doc)
