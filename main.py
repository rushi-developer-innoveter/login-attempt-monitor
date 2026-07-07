def record_failed_attempts(attempts, username):
    if username not in attempts:
        attempts[username] = 1
    else:
        attempts[username] += 1
    return attempts

def is_locked(attempts, username, limits=3):
    if attempts[username] >=limits:
        return True
    else:
        return False

login_log = ["rushi", "priya", "rushi", "rushi", "priya", "aman", "rushi", "priya", "priya", "aman"]

attempts = {}

locked_users = []

for user in login_log:
    attempts = record_failed_attempts(attempts,user)
    check_lock = is_locked(attempts,user)
    if check_lock:
        if user not in locked_users:
            locked_users.append(user)

for user in locked_users:
    print(f"{user}: Locked, Attempts: {attempts[user]}")

print("========== SUMMARY ==========")
print(f"Username: Attempts")
for key,value in attempts.items():
    print(f"{key}: {value}")