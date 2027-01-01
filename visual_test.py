"""
Visual test of the MNCH AI Assistant follow-up question fix.
"""
import json
import urllib.request
import sys
import time

BASE_URL = "http://127.0.0.1:8000"

def send_message(message, session_id="visual", prev_follow_up="", prev_requires_follow=False):
    """Send message and return response."""
    data = json.dumps({
        "message": message,
        "session_id": session_id,
        "previous_follow_up_question": prev_follow_up,
        "previous_requires_follow_up": prev_requires_follow,
    }).encode("utf-8")
    
    req = urllib.request.Request(
        f"{BASE_URL}/api/chat",
        data=data,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception as e:
        return {"error": str(e)}

print("=" * 70)
print(" MNCH AI ASSISTANT - FOLLOW-UP QUESTION FIX VISUAL TEST")
print("=" * 70)
print()
print(" Connecting to backend at http://127.0.0.1:8000")
print()

# TEST 1: New conversation
print(" TEST 1: New conversation")
print("   User says: I have a headache")
result1 = send_message("I have a headache", "visual1", "", False)
print("   Bot response: " + result1.get('response', 'ERROR'))
print("   Requires follow-up: " + str(result1.get('requires_follow_up', 'N/A')))
print("   Follow-up question: " + result1.get('follow_up_question', 'N/A'))
print()

# TEST 2: User responds with symptoms (THE KEY TEST)
print(" TEST 2: User responds with symptoms (KEY FIX TEST)")
print("   User says: I have a severe headache that won't go away")
print("   (This carries the follow-up state from TEST 1)")
result2 = send_message(
    "I have a severe headache that won't go away",
    "visual1",
    result1.get('follow_up_question', ''),
    result1.get('requires_follow_up', False)
)
print("   Bot response: " + result2.get('response', 'ERROR'))
print("   Requires follow-up: " + str(result2.get('requires_follow_up', 'N/A')))
print("   Follow-up question: " + result2.get('follow_up_question', 'N/A'))
print()

# Determine if fix worked
fix_worked_2 = (
    result2.get('requires_follow_up') == False and
    "Could you tell me more" not in result2.get('response', '') and
    "Thank you for sharing" in result2.get('response', '')
)

if fix_worked_2:
    print("   FIX WORKING: Bot did NOT repeat the follow-up question!")
    print("   Instead, bot acknowledged the user's response")
else:
    print("   FIX NOT WORKING: Bot still repeats the question")

print()

# TEST 3: User responds vaguely
print(" TEST 3: User responds vaguely")
print("   User says: I don't know")
result3 = send_message(
    "I don't know",
    "visual1",
    result2.get('follow_up_question', ''),
    result2.get('requires_follow_up', False)
)
print("   Bot response: " + result3.get('response', 'ERROR'))
print("   Requires follow-up: " + str(result3.get('requires_follow_up', 'N/A')))
print("   Follow-up question: " + result3.get('follow_up_question', 'N/A'))
print()

print("=" * 70)
print(" TEST SUMMARY")
print("=" * 70)
print()

all_pass = True

# Test 1 check
t1_ok = result1.get('requires_follow_up') == True and "Could you tell me more" in result1.get('follow_up_question', '')
status1 = "PASS" if t1_ok else "FAIL"
print("  TEST 1 - New conversation: " + status1)
all_pass = all_pass and t1_ok

# Test 2 check (the key fix)
t2_ok = fix_worked_2
status2 = "PASS - FIX WORKS!" if t2_ok else "FAIL - Bot repeats"
print("  TEST 2 - User responds with symptoms: " + status2)
all_pass = all_pass and t2_ok

# Test 3 check
t3_ok = result3.get('requires_follow_up') == True and "Could you tell me more" in result3.get('follow_up_question', '')
status3 = "PASS" if t3_ok else "FAIL"
print("  TEST 3 - User responds vaguely: " + status3)
all_pass = all_pass and t3_ok

print()
if all_pass:
    print(" ALL TESTS PASSED!")
    print(" The follow-up question fix is working correctly.")
else:
    print(" SOME TESTS FAILED.")
    print(" The backend may need to be restarted with the latest code.")

print("=" * 70)