import requests
import json

# Test the chat endpoint
def test_chat_endpoint():
    url = "http://127.0.0.1:8000/api/chat"
    
    # Sample request payload
    payload = {
        "message": "Hello, how are you?",
        "conversation_id": None
    }
    
    # Headers (we'll need to get a valid token for the test)
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("SUCCESS: Chat endpoint returned 200 OK!")
        else:
            print(f"FAILED: Chat endpoint returned {response.status_code}")
            
    except Exception as e:
        print(f"ERROR: {str(e)}")

if __name__ == "__main__":
    print("Testing the chat endpoint...")
    test_chat_endpoint()