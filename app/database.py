from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
import os


MONGO_URI = os.getenv("MONGO_URI")
MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASSWORD = os.getenv("MONGO_PASSWORD")



class Database:
    client: Optional[AsyncIOMotorClient] = None
    
    db = Database()

    async def connect_db():
        """Connect to MongoDB"""
        db.client = AsyncIOMotorClient(MONGO_URI, username=MONGO_USER, password=MONGO_PASSWORD)
        print("✅ Connected to MongoDB")

    async def close_db():
        """Close the connection with MongoDB"""
        if db.client:
            db.client.close()
            print("❌ Disconnected from MongoDB")

    def get_database():
        """Return the database instance"""
        return db.client["my_database"]