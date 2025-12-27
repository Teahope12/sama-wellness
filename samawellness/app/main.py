from fastapi import FastAPI
from samawellness.app.routes.user_routes import router as user_router
from app.middleware.jwt_middleware import jwt_middleware
from dotenv import load_dotenv
load_dotenv()
app = FastAPI()
app.middleware("http")(jwt_middleware)
app.include_router(user_router)

@app.get("/")
def home():
    return {"message": "FastAPI + MongoDB working!"}
