import os
from supabase import create_client, Client
from typing import Dict, Any, Optional

# Initialize Supabase client
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
supabase: Client = None

if supabase_url and supabase_key:
    supabase = create_client(supabase_url, supabase_key)

def supabase_login(email: str, password: str) -> Optional[Dict[str, Any]]:
    """
    Authenticate user with Supabase
    """
    try:
        if supabase:
            response = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            return response.dict()
        else:
            print("Supabase client not initialized")
            return None
    except Exception as e:
        print(f"Supabase login error: {e}")
        return None

def supabase_register(email: str, password: str, full_name: str) -> Optional[Dict[str, Any]]:
    """
    Register new user with Supabase
    """
    try:
        if supabase:
            response = supabase.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": {
                        "full_name": full_name
                    }
                }
            })
            return response.dict()
        else:
            print("Supabase client not initialized")
            return None
    except Exception as e:
        print(f"Supabase registration error: {e}")
        return None

def save_progress(user_id: str, skill_area: str, level: str, correct_answers: int, total_attempts: int) -> bool:
    """
    Save user progress to Supabase
    """
    try:
        if supabase:
            progress_data = {
                "user_id": user_id,
                "skill_area": skill_area,
                "level": level,
                "correct_answers": correct_answers,
                "total_attempts": total_attempts
            }
            
            response = supabase.table("progress").upsert(progress_data).execute()
            return response is not None
        else:
            print("Supabase client not initialized")
            return False
    except Exception as e:
        print(f"Supabase save progress error: {e}")
        return False

def load_progress(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Load user progress from Supabase
    """
    try:
        if supabase:
            response = supabase.table("progress").select("*").eq("user_id", user_id).execute()
            
            if response.data:
                # Return the most recent progress entry
                return response.data[-1]
            else:
                return None
        else:
            print("Supabase client not initialized")
            return None
    except Exception as e:
        print(f"Supabase load progress error: {e}")
        return None

def save_conversation(user_id: str, difficulty_level: str, topics_discussed: list) -> bool:
    """
    Save conversation history to Supabase
    """
    try:
        if supabase:
            conversation_data = {
                "user_id": user_id,
                "difficulty_level": difficulty_level,
                "topics_discussed": topics_discussed
            }
            
            response = supabase.table("conversations").insert(conversation_data).execute()
            return response is not None
        else:
            print("Supabase client not initialized")
            return False
    except Exception as e:
        print(f"Supabase save conversation error: {e}")
        return False

# Example usage
if __name__ == "__main__":
    # This is just for testing purposes
    print("Supabase integration module loaded successfully")
    
    # Example of how to use the functions:
    # user_data = supabase_login("user@example.com", "password123")
    # if user_data:
    #     print(f"User logged in: {user_data['user']['email']}")
    #     
    #     # Save progress
    #     success = save_progress(
    #         user_data['user']['id'], 
    #         "italian", 
    #         "A2", 
    #         10, 
    #         15
    #     )
    #     if success:
    #         print("Progress saved successfully")
    #     
    #     # Load progress
    #     progress = load_progress(user_data['user']['id'])
    #     if progress:
    #         print(f"Loaded progress: {progress}")