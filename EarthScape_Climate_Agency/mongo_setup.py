import pymongo
from pymongo import MongoClient
from datetime import datetime, timezone

def setup_mongodb():
    print("Connecting to MongoDB...")
    # Connect to local MongoDB instance. Adjust URI for production if needed.
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        # Check connection
        client.admin.command('ping')
        print("Connected successfully!")
    except Exception as e:
        print(f"Could not connect to MongoDB: {e}")
        return
        
    # Create or connect to the EarthScape database
    db = client["EarthScape"]
    
    # Access the Users collection
    users_collection = db["Users"]
    
    # Define initial roles as per our Database Schema
    initial_users = [
        {
            "username": "admin_master",
            "email": "admin@earthscape.org",
            "password_hash": "hashed_string_admin",  # In reality, use bcrypt/argon2
            "role": "Admin",
            "organization": "Global Climate Institute",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_login": None,
            "permissions": ["all"]
        },
        {
            "username": "researcher_01",
            "email": "researcher_01@earthscape.org",
            "password_hash": "hashed_string_analyst",
            "role": "Analyst",
            "organization": "Global Climate Institute",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_login": None,
            "permissions": ["read_weather_data", "run_analytics", "export_reports"]
        }
    ]

    print("Inserting user roles into MongoDB...")
    # Clear existing data for idempotency during setup
    users_collection.delete_many({}) 
    result = users_collection.insert_many(initial_users)
    
    print(f"Successfully inserted {len(result.inserted_ids)} users.")
    
    # Print the documents to verify
    for user in users_collection.find():
        print(f"Inserted User: {user['username']} | Role: {user['role']}")

if __name__ == "__main__":
    setup_mongodb()
