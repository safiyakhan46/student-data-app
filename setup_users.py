"""Create the demo user accounts (run once).

Passwords are stored as salted hashes only.
"""
from auth import create_user, save_users

users = {}
create_user(users, "admin", "Admin@2026", "admin")
create_user(users, "lecturer1", "Teach@2026", "lecturer")
create_user(users, "s003", "Student@2026", "student", "S003")
save_users(users)
print(f"Created {len(users)} demo users in data/users.csv")
