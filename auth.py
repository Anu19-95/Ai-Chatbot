import hashlib

# In-memory user store; replace with database for production
users = {}
profiles = {}

def authenticate(username, password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return users.get(username) == hashed

def register_user(username, password):
    if username in users:
        return False
    users[username] = hashlib.sha256(password.encode()).hexdigest()
    profiles[username] = {"persona": "Friendly Assistant"}
    return True

def get_profile(username):
    return profiles.get(username, {"persona": "Friendly Assistant"})