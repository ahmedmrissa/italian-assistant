#!/usr/bin/env python3
"""
Test script to verify that the Italian Teacher Assistant deployment on Render is working correctly.
This script is specifically designed for testing the Render deployment with separate services.
"""

import requests
import time
import os

def test_rasa_server(url):
    """Test if the Rasa server is responding"""
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(f"✓ Rasa server at {url} is running and responding")
            return True
        else:
            print(f"✗ Rasa server at {url} returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"✗ Could not connect to Rasa server at {url}")
        return False
    except Exception as e:
        print(f"✗ Error connecting to Rasa server at {url}: {str(e)}")
        return False

def test_action_server(url):
    """Test if the action server is responding"""
    try:
        # Try to access the webhook endpoint
        response = requests.post(f"{url}/webhook", 
                                json={"test": "test"})
        if response.status_code in [200, 400, 403]:
            print(f"✓ Action server at {url} is running and responding")
            return True
        else:
            print(f"✗ Action server at {url} returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"✗ Could not connect to action server at {url}")
        return False
    except Exception as e:
        print(f"✗ Error connecting to action server at {url}: {str(e)}")
        return False

def test_chatbot_response(rasa_url):
    """Test if the chatbot responds to a simple message"""
    try:
        response = requests.post(f"{rasa_url}/webhooks/rest/webhook", 
                                json={"sender": "test", "message": "Ciao"})
        if response.status_code == 200:
            data = response.json()
            if data and len(data) > 0:
                print("✓ Chatbot responded to 'Ciao' message")
                print("  Response:", data[0].get('text', 'No text response'))
                return True
            else:
                print("✗ Chatbot returned empty response")
                return False
        else:
            print("✗ Chatbot returned status code:", response.status_code)
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Could not send message to chatbot")
        return False
    except Exception as e:
        print("✗ Error sending message to chatbot:", str(e))
        return False

def main():
    """Main test function"""
    print("Testing Italian Teacher Assistant deployment on Render...")
    print("=" * 60)
    
    # Get URLs from environment variables or use defaults
    rasa_url = os.getenv("RASA_URL", "https://your-rasa-service.onrender.com")
    action_url = os.getenv("ACTION_URL", "https://your-action-service.onrender.com")
    
    # Test Rasa server
    rasa_ok = test_rasa_server(rasa_url)
    time.sleep(1)
    
    # Test action server
    action_ok = test_action_server(action_url)
    time.sleep(1)
    
    # Test chatbot response
    chatbot_ok = False
    if rasa_ok:
        chatbot_ok = test_chatbot_response(rasa_url)
    
    print("=" * 60)
    if rasa_ok and action_ok and chatbot_ok:
        print("✓ All tests passed! Render deployment is working correctly.")
    else:
        print("✗ Some tests failed. Please check the Render deployment.")
        
        if not rasa_ok:
            print("  - Rasa server is not running or not accessible")
        if not action_ok:
            print("  - Action server is not running or not accessible")
        if not chatbot_ok:
            print("  - Chatbot is not responding to messages")

if __name__ == "__main__":
    main()