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
    """Hash a password with PBKDF2-SHA256 and a random salt.

    Args:
        password (str): The plain-text password.
        salt (str, optional): A hex salt to reuse when checking a login.
            A new 16-byte salt is generated when it is None.

    Returns:
        tuple[str, str]: The salt and the hash, both as hex strings.
    """
    if salt is None:
        salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(),
                                 bytes.fromhex(salt), HASH_ITERATIONS)
    return salt, digest.hex()


def load_users(path=USERS_FILE):
    """Read the user accounts from a CSV file.

    Args:
        path (str or Path): The users file (default ``data/users.csv``).

    Returns:
        dict: User records keyed by username.

    Raises:
        FileNotFoundError: If the users file does not exist.
    """
    with open(path, newline="") as csv_file:
        return {row["username"]: row for row in csv.DictReader(csv_file)}


def save_users(users, path=USERS_FILE):
    """Write all user accounts to a CSV file (salt and hash only).

    Args:
        users (dict): User records keyed by username.
        path (str or Path): The file to write (default ``data/users.csv``).
    """
    fields = ["username", "salt", "password_hash", "role", "student_id"]
    with open(path, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields,
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(users.values())


def create_user(users, username, password, role, student_id=""):
    """Add a user account with a hashed password.

    Args:
        users (dict): The accounts dictionary to add to.
        username (str): The login name.
        password (str): The plain-text password (only its hash is kept).
        role (str): One of ``admin``, ``lecturer`` or ``student``.
        student_id (str, optional): Links a student account to a record.

    Raises:
        ValueError: If the role is not one of ``ROLES``.
    """
    if role not in ROLES:
        raise ValueError(f"Role must be one of {ROLES}")
    salt, digest = hash_password(password)
    users[username] = {"username": username, "salt": salt,
                       "password_hash": digest, "role": role,
                       "student_id": student_id}


def verify_login(users, username, password):
    """Check a username and password.

    Args:
        users (dict): User records keyed by username.
        username (str): The name typed at the login prompt.
        password (str): The password typed at the login prompt.

    Returns:
        dict or None: The user record if the password matches, else None.
    """
    user = users.get(username)
    if user is None:
        return None
    _, digest = hash_password(password, user["salt"])
    if hmac.compare_digest(digest, user["password_hash"]):
        return user
    return None
