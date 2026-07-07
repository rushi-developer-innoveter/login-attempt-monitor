# Login Attempt Monitor

A small Python tool that tracks failed login attempts per username and flags an account the moment it crosses a lockout threshold — a simplified model of the brute-force detection logic used in real authentication systems.

## How it works

- Every failed login attempt is recorded against a username in a dictionary (`{username: fail_count}`).
- Once a username's failed-attempt count reaches a configurable limit (default: 3), the account is flagged as locked.
- Each locked account is reported once, regardless of how many additional failed attempts follow.

## Functions

**`record_failed_attempts(attempts, username)`**
Increments the failed-attempt count for `username` in the `attempts` dictionary. Creates the entry with a count of 1 if it doesn't exist yet.

**`is_locked(attempts, username, limits=3)`**
Returns `True` if `attempts[username]` has reached or passed `limits`, otherwise `False`.

## Example

```python
login_log = ["rushi", "priya", "rushi", "rushi", "priya", "aman", "rushi", "priya", "priya", "aman"]
```

Output:
```
rushi: Locked, Attempts: 4
priya: Locked, Attempts: 4
========== SUMMARY ==========
rushi: 4
priya: 4
aman: 2
```

## Running it

```bash
python3 login_monitor.py
```

No external dependencies — standard library only.