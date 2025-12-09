import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
import os

import json

# Check if default app is already initialized to avoid errors on reload
if not firebase_admin._apps:
    # 1. Check for environment variable (for Vercel/Production)
    firebase_creds = os.environ.get("FIREBASE_CREDENTIALS")
    
    if firebase_creds:
        try:
            # Parse the JSON string from env var
            cred_dict = json.loads(firebase_creds)
            cred = credentials.Certificate(cred_dict)
            firebase_admin.initialize_app(cred)
        except Exception as e:
            print(f"Error loading Firebase credentials from env: {e}")
            
    # 2. Fallback to local file (for Development)
    else:
        cred_path = "serviceAccountKey.json"
        if os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
        else:
            print(f"Warning: {cred_path} not found and FIREBASE_CREDENTIALS not set. Firebase not initialized.")

def get_db():
    if firebase_admin._apps:
        return firestore.client()
    return None

def add_user(data: dict):
    db = get_db()
    if db:
        # Add a new document with auto-generated ID
        db.collection("users").add(data)
        return True
    return False

def get_all_users():
    db = get_db()
    users = []
    if db:
        docs = db.collection("users").stream()
        for doc in docs:
            user = doc.to_dict()
            # user['id'] = doc.id # Optional: include ID if needed
            users.append(user)
    return users
