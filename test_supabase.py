import os
from supabase_integration import *

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

def test_supabase_connection():
    """
    Test the Supabase connection and basic functionality
    """
    print("Testing Supabase integration...")
    
    # Check if Supabase client is initialized
    if supabase:
        print("✓ Supabase client initialized successfully")
    else:
        print("✗ Supabase client not initialized")
        print("Please check your SUPABASE_URL and SUPABASE_KEY environment variables")
        return
    
    # Test connection by trying to fetch data from users table
    try:
        # This will test the connection
        response = supabase.table("users").select("*").limit(1).execute()
        print("✓ Supabase connection test successful")
        print(f"  Connected to Supabase project: {os.getenv('SUPABASE_URL')}")
    except Exception as e:
        print(f"✗ Supabase connection test failed: {e}")
        return
    
    print("\nSupabase integration is ready for use!")
    print("You can now use the following functions:")
    print("  - supabase_login(email, password)")
    print("  - supabase_register(email, password, full_name)")
    print("  - save_progress(user_id, skill_area, level, correct_answers, total_attempts)")
    print("  - load_progress(user_id)")
    print("  - save_conversation(user_id, difficulty_level, topics_discussed)")

if __name__ == "__main__":
    test_supabase_connection()