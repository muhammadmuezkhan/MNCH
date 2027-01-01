import json
import urllib.request

url = "http://127.0.0.1:8000/api/chat"
data = json.dumps({
    "message": "hello",
    "session_id": "test123"
}).encode("utf-8")

req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

try:
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode("utf-8"))
        print("SUCCESS! API is working.")
        print(f"Response: {result.get('response', '')}")
        print(f"Session: {result.get('session_id', '')}")
        print(f"Follow-up needed: {result.get('requires_follow_up', False)}")
        print(f"Follow-up question: {result.get('follow_up_question', '')}")
except Exception as e:
    print(f"ERROR: {e}")