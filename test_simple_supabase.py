import os
from simple_supabase import *

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

def test_supabase_connection():
    """
    Test the Supabase connection and basic functionality
    """
    print("Testing Simple Supabase integration...")
    
    # Check if Supabase configuration is available
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")
    
    if not supabase_url or not supabase_key:
        print("✗ Supabase configuration not found")
        print("Please set SUPABASE_URL and SUPABASE_KEY in your .env file")
        return
    
    print("✓ Supabase configuration found")
    print(f"  Supabase URL: {supabase_url}")
    
    # Test connection by trying to fetch data from users table
    try:
        import requests
        url = f"{supabase_url}/rest/v1/users?limit=1"
        headers = {
            "apikey": supabase_key,
            "Authorization": f"Bearer {supabase_key}"
        }
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            print("✓ Supabase connection test successful")
        else:
            print(f"⚠ Supabase connection test response: {response.status_code}")
            print(f"  Response: {response.text}")
    except Exception as e:
        print(f"✗ Supabase connection test failed: {e}")
        return
    
    print("\nSimple Supabase integration is ready for use!")
    print("You can now use the following functions:")
    print("  - supabase_login(email, password)")
    print("  - supabase_register(email, password, full_name)")
    print("  - save_progress(user_id, skill_area, level, correct_answers, total_attempts)")
    print("  - load_progress(user_id)")
    print("  - save_conversation(user_id, difficulty_level, topics_discussed)")

if __name__ == "__main__":
    test_supabase_connection()