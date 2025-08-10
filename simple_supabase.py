import os
import requests
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

def get_auth_headers():
    """Get authentication headers for Supabase requests"""
    return {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json"
    }

def supabase_login(email: str, password: str) -> Optional[Dict[str, Any]]:
    """
    Authenticate user with Supabase using REST API
    """
    try:
        url = f"{SUPABASE_URL}/auth/v1/token?grant_type=password"
        data = {
            "email": email,
            "password": password
        }
        
        response = requests.post(url, json=data, headers=get_auth_headers())
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Login failed: {response.text}")
            return None
    except Exception as e:
        print(f"Supabase login error: {e}")
        return None

def supabase_register(email: str, password: str, full_name: str) -> Optional[Dict[str, Any]]:
    """
    Register new user with Supabase using REST API
    """
    try:
        url = f"{SUPABASE_URL}/auth/v1/signup"
        data = {
            "email": email,
            "password": password,
            "data": {
                "full_name": full_name
            }
        }
        
        response = requests.post(url, json=data, headers=get_auth_headers())
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Registration failed: {response.text}")
            return None
    except Exception as e:
        print(f"Supabase registration error: {e}")
        return None

def save_progress(user_id: str, skill_area: str, level: str, correct_answers: int, total_attempts: int) -> bool:
    """
    Save user progress to Supabase using REST API
    """
    try:
        url = f"{SUPABASE_URL}/rest/v1/progress"
        data = {
            "user_id": user_id,
            "skill_area": skill_area,
            "level": level,
            "correct_answers": correct_answers,
            "total_attempts": total_attempts
        }
        
        response = requests.post(url, json=data, headers=get_auth_headers())
        
        return response.status_code == 201
    except Exception as e:
        print(f"Supabase save progress error: {e}")
        return False

def load_progress(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Load user progress from Supabase using REST API
    """
    try:
        url = f"{SUPABASE_URL}/rest/v1/progress?user_id=eq.{user_id}&order=last_practiced.desc"
        
        response = requests.get(url, headers=get_auth_headers())
        
        if response.status_code == 200 and response.json():
            return response.json()[0]  # Return most recent entry
        else:
            return None
    except Exception as e:
        print(f"Supabase load progress error: {e}")
        return None

def save_conversation(user_id: str, difficulty_level: str, topics_discussed: list) -> bool:
    """
    Save conversation history to Supabase using REST API
    """
    try:
        url = f"{SUPABASE_URL}/rest/v1/conversations"
        data = {
            "user_id": user_id,
            "difficulty_level": difficulty_level,
            "topics_discussed": topics_discussed
        }
        
        response = requests.post(url, json=data, headers=get_auth_headers())
        
        return response.status_code == 201
    except Exception as e:
        print(f"Supabase save conversation error: {e}")
        return False

# Example usage
if __name__ == "__main__":
    # This is just for testing purposes
    print("Simple Supabase integration module loaded successfully")
    print(f"Supabase URL: {SUPABASE_URL}")
    
    # Example of how to use the functions:
    # user_data = supabase_login("user@example.com", "password123")
    # if user_data:
    #     print(f"User logged in: {user_data['user']['email']}")