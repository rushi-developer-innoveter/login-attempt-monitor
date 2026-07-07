def record_failed_attempts(attempts, username):
    if username not in attempts:
        attempts[username] = 1
    else:
        attempts[username] += 1
    return attempts

def is_locked(attempts, username, limits=3):
    if attempts[username] < 4:
        return username,True
    else:
        return username,False


login_log = ["rushi", "priya", "rushi", "rushi", "priya", "aman", "rushi"]

attempts = {}

for user in login_log:
    attempts = record_failed_attempts(attempts,user)
    user_name, check_lock = is_locked(attempts,user)
    if not check_lock:
        print(f"{user_name}: Locked, Attempts: {attempts[user_name]}")

print("========== SUMMARY ==========")
print(f"Username: Attempts")
for key,value in attempts.items():
    print(f"{key}: {value}")






