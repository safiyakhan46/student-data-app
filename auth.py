"""User accounts and login for the Student Management System.

Passwords are never stored in plain text: each one is hashed with PBKDF2-SHA256
and a random salt, and only the salt and hash are saved in users.csv.
"""
import csv
import hashlib
import hmac
import os

USERS_FILE = "data/users.csv"
MAX_ATTEMPTS = 3
ROLES = ("admin", "lecturer", "student")
HASH_ITERATIONS = 100_000


def hash_password(password, salt=None):
    """Return (salt, hash) for a password; a new salt is made if none given."""
    if salt is None:
        salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(),
                                 bytes.fromhex(salt), HASH_ITERATIONS)
    return salt, digest.hex()


def load_users(path=USERS_FILE):
    """Return a dict of user records keyed by username."""
    with open(path, newline="") as csv_file:
        return {row["username"]: row for row in csv.DictReader(csv_file)}


def save_users(users, path=USERS_FILE):
    """Write all user records (salt and hash only) to the CSV file."""
    fields = ["username", "salt", "password_hash", "role", "student_id"]
    with open(path, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields,
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(users.values())


def create_user(users, username, password, role, student_id=""):
    """Add a user with a hashed password. Raises ValueError for bad roles."""
    if role not in ROLES:
        raise ValueError(f"Role must be one of {ROLES}")
    salt, digest = hash_password(password)
    users[username] = {"username": username, "salt": salt,
                       "password_hash": digest, "role": role,
                       "student_id": student_id}


def verify_login(users, username, password):
    """Return the user record if the password matches, otherwise None."""
    user = users.get(username)
    if user is None:
        return None
    _, digest = hash_password(password, user["salt"])
    if hmac.compare_digest(digest, user["password_hash"]):
        return user
    return None
