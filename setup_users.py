"""Create the demo user accounts (run once).

Passwords are stored as salted hashes only. If accounts already exist, the
script asks before replacing them.
"""
import os

from auth import USERS_FILE, create_user, save_users


def build_demo_users():
    """Create the three demo accounts.

    Returns:
        dict: Accounts for ``admin``, ``lecturer1`` and student ``s003``.
    """
    users = {}
    create_user(users, "admin", "Admin@2026", "admin")
    create_user(users, "lecturer1", "Teach@2026", "lecturer")
    create_user(users, "s003", "Student@2026", "student", "S003")
    return users


def main(path=USERS_FILE):
    """Write the demo accounts, asking before overwriting a file.

    Args:
        path (str or Path): The users file to create.

    Returns:
        bool: True if the accounts were written, False if the user
        chose to keep the existing file.
    """
    if os.path.exists(path):
        answer = input(f"{path} already exists. Replace it? (y/n): ")
        if answer.strip().lower() != "y":
            print("No changes made.")
            return False
    users = build_demo_users()
    save_users(users, path)
    print(f"Created {len(users)} demo users in {path}")
    return True


if __name__ == "__main__":
    main()
