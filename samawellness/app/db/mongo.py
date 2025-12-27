from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env

MONGO_URL = os.getenv("MONGO_URL")

if not MONGO_URL:
    raise Exception("❌ MONGO_URL not found in .env!")

client = AsyncIOMotorClient(MONGO_URL)

# Choose database name
db = client["mydatabase"]

print("🚀 Connected to MongoDB cluster:", MONGO_URL)
print("📌 Using database:", db.name)
