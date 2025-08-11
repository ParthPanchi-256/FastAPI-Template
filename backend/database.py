from pymongo import MongoClient
from pydantic import BaseModel
from typing import Optional

class Todo(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "Todo"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]