import time
import requests
import json

# Wait a bit for the server to start
time.sleep(3)

BASE_URL = "http://127.0.0.1:8000"

def test_health():
    """Test if the server is running"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Server not accessible: {e}")
        return False

def test_full_flow():
    print("Testing the full flow: health check -> signup -> chat")
    
    # Step 0: Check if server is running
    if not test_health():
        print("Server is not accessible, stopping test.")
        return
    
    # Step 1: Signup a new user
    signup_url = f"{BASE_URL}/api/v1/auth/signup"
    signup_payload = {
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
    
    print("\nStep 1: Signing up user...")
    try:
        signup_response = requests.post(signup_url, json=signup_payload)
        print(f"Signup Status: {signup_response.status_code}")
        
        if signup_response.status_code == 201:
            signup_data = signup_response.json()
            access_token = signup_data.get("access_token")
            print(f"Access Token received: {'Yes' if access_token else 'No'}")
        else:
            print(f"Signup failed: {signup_response.text}")
            return
    except Exception as e:
        print(f"Signup error: {str(e)}")
        return
    
    # Step 2: Test the chat endpoint with the token
    chat_url = f"{BASE_URL}/api/chat"
    chat_payload = {
        "message": "Hello, how are you?",
        "conversation_id": None
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }
    
    print("\nStep 2: Testing chat endpoint...")
    try:
        chat_response = requests.post(chat_url, json=chat_payload, headers=headers)
        print(f"Chat Status: {chat_response.status_code}")
        print(f"Chat Response: {chat_response.text}")
        
        if chat_response.status_code == 200:
            print("\nSUCCESS: Chat endpoint returned 200 OK!")
            print("The 500 error has been fixed!")
        elif chat_response.status_code == 500:
            print(f"\nFAILED: Chat endpoint still returns 500 error")
            print("The fix may not be working correctly.")
        else:
            print(f"\nINFO: Chat endpoint returned {chat_response.status_code}")
            
    except Exception as e:
        print(f"Chat error: {str(e)}")

if __name__ == "__main__":
    test_full_flow()