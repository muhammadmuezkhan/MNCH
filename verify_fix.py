"""
Verify the follow-up question fix is working.
"""
import json
import urllib.request

# TEST 1: New conversation
print("TEST 1: New conversation")
data = json.dumps({
    'message': 'I have a headache',
    'session_id': 't1',
    'previous_follow_up_question': '',
    'previous_requires_follow_up': False
}).encode("utf-8")
req = urllib.request.Request(
    'http://127.0.0.1:8000/api/chat',
    data=data,
    headers={'Content-Type': 'application/json'}
)
with urllib.request.urlopen(req) as response:
    result = json.loads(response.read().decode('utf-8'))
    print(f"  Bot: {result['response']}")
    print(f"  Follow-up needed: {result['requires_follow_up']}")
    print(f"  Follow-up question: {result['follow_up_question']}")
    t1_ok = (result['requires_follow_up'] == True and 
             "Could you tell me more" in result['follow_up_question'])
    status1 = "PASS" if t1_ok else "FAIL"
    print(f"  {status1}")
    print()

# TEST 2: User responds with symptoms (KEY TEST)
print("TEST 2: User responds with symptoms (KEY TEST)")
data2 = json.dumps({
    'message': 'I have a severe headache that won\'t go away',
    'session_id': 't1',
    # Carry forward the follow-up state from test 1
    'previous_follow_up_question': 'Could you tell me more about your symptoms?',
    'previous_requires_follow_up': True
}).encode("utf-8")
req2 = urllib.request.Request(
    'http://127.0.0.1:8000/api/chat',
    data=data2,
    headers={'Content-Type': 'application/json'}
)
with urllib.request.urlopen(req2) as response:
    result2 = json.loads(response.read().decode('utf-8'))
    print(f"  Bot: {result2['response']}")
    print(f"  Follow-up needed: {result2['requires_follow_up']}")
    print(f"  Follow-up question: {result2['follow_up_question']}")
    
    # Check if fix worked
    fix_worked = (
        result2['requires_follow_up'] == False and
        "Could you tell me more" not in result2['response'] and
        len(result2['response'].strip()) > 0
    )
    status2 = "PASS - FIX WORKED!" if fix_worked else "FAIL - Bot still repeats"
    print(f"  {status2}")
    print()

# TEST 3: User responds vaguely
print("TEST 3: User responds vaguely")
data3 = json.dumps({
    'message': "I don't know",
    'session_id': 't1',
    'previous_follow_up_question': 'Could you tell me more about your symptoms?',
    'previous_requires_follow_up': True
}).encode("utf-8")
req3 = urllib.request.Request(
    'http://127.0.0.1:8000/api/chat',
    data=data3,
    headers={'Content-Type': 'application/json'}
)
with urllib.request.urlopen(req3) as response:
    result3 = json.loads(response.read().decode('utf-8'))
    print(f"  Bot: {result3['response']}")
    print(f"  Follow-up needed: {result3['requires_follow_up']}")
    print(f"  Follow-up question: {result3['follow_up_question']}")
    t3_ok = (result3['requires_follow_up'] == True and 
             "Could you tell me more" in result3['follow_up_question'])
    status3 = "PASS" if t3_ok else "FAIL"
    print(f"  {status3}")