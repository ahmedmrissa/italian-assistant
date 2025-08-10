#!/usr/bin/env python3
"""
Test script to verify that the Italian Teacher Assistant deployment is working correctly.
"""

import requests
import time
import os

def test_rasa_server():
    """Test if the Rasa server is responding"""
    try:
        response = requests.get('http://localhost:5005')
        if response.status_code == 200:
            print("✓ Rasa server is running and responding")
            return True
        else:
            print("✗ Rasa server returned status code:", response.status_code)
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to Rasa server at http://localhost:5005")
        return False
    except Exception as e:
        print("✗ Error connecting to Rasa server:", str(e))
        return False

def test_action_server():
    """Test if the action server is responding"""
    try:
        # Try to access the health endpoint
        response = requests.get('http://localhost:5055/health')
        if response.status_code == 200:
            print("✓ Action server is running and responding")
            return True
        else:
            # Try accessing the webhook endpoint
            response = requests.post('http://localhost:5055/webhook', 
                                    json={"test": "test"})
            if response.status_code in [200, 400]:
                print("✓ Action server is running and responding")
                return True
            else:
                print("✗ Action server returned status code:", response.status_code)
                return False
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to action server at http://localhost:5055")
        return False
    except Exception as e:
        print("✗ Error connecting to action server:", str(e))
        return False

def test_chatbot_response():
    """Test if the chatbot responds to a simple message"""
    try:
        response = requests.post('http://localhost:5005/webhooks/rest/webhook', 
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
    print("Testing Italian Teacher Assistant deployment...")
    print("=" * 50)
    
    # Test Rasa server
    rasa_ok = test_rasa_server()
    time.sleep(1)
    
    # Test action server
    action_ok = test_action_server()
    time.sleep(1)
    
    # Test chatbot response
    chatbot_ok = False
    if rasa_ok:
        chatbot_ok = test_chatbot_response()
    
    print("=" * 50)
    if rasa_ok and action_ok and chatbot_ok:
        print("✓ All tests passed! Deployment is working correctly.")
    else:
        print("✗ Some tests failed. Please check the deployment.")
        
        if not rasa_ok:
            print("  - Rasa server is not running or not accessible")
        if not action_ok:
            print("  - Action server is not running or not accessible")
        if not chatbot_ok:
            print("  - Chatbot is not responding to messages")

if __name__ == "__main__":
    main()