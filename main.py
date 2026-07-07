def record_failed_attempts(attempts, username):
    if username not in attempts:
        attempts[username] = 1
    else:
        attempts[username] += 1
    return attempts



login_log = ["rushi", "priya", "rushi", "rushi", "priya", "aman", "rushi"]

attempts = {}

for user in login_log:
    attempts = record_failed_attempts(attempts,user)





