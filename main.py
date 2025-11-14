from fastapi import FastAPI, HTTPException
from models.user_model import User
from Database.connection import user_collection
from pymongo import MongoClient

app = FastAPI()

# MongoDB connection
client = MongoClient("mongodb://localhost:27017")
db = client["Mangement"]
collection = db["student"]

@app.post("/signup")
async def signup(user: User):
    # Check if user already exists
    if collection.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Store user directly without hashing
    user_dict = user.dict()
    collection.insert_one(user_dict)
    return {"message": "User registered successfully", "user": {"username": user.username, "email": user.email}}

@app.post("/login")
async def login(user: User):
    # Find user by email
    db_user = collection.find_one({"email": user.email})
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Check password directly
    if user.password != db_user["password"]:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    return {"message": "Login successful", "user": {"username": db_user["username"], "email": db_user["email"]}}
