"""Shared pytest fixtures: temporary copies of the data and scripted input."""
import shutil
from pathlib import Path

import pytest

from auth import create_user, save_users

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@pytest.fixture
def data_file(tmp_path):
    """A temporary copy of students.csv, so tests never change real data."""
    path = tmp_path / "students.csv"
    shutil.copy(DATA_DIR / "students.csv", path)
    return path


@pytest.fixture
def users_file(tmp_path):
    """A temporary users file holding one account for each role."""
    users = {}
    create_user(users, "admin", "Admin@2026", "admin")
    create_user(users, "lecturer1", "Teach@2026", "lecturer")
    create_user(users, "s003", "Student@2026", "student", "S003")
    path = tmp_path / "users.csv"
    save_users(users, path)
    return path


@pytest.fixture
def type_in(monkeypatch):
    """Replace input() and getpass() with a scripted list of answers."""
    def _type_in(*answers):
        replies = iter(answers)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
        monkeypatch.setattr("main.getpass", lambda prompt="": next(replies))
    return _type_in
