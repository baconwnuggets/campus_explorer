import json
from pathlib import Path

from services import normalize_users, filter_users

FIXTURE = Path(__file__).parent / "fixtures" / "users.json"


def load_users():
    with open(FIXTURE, encoding="utf-8") as f:
        return normalize_users(json.load(f))


def test_filter_ignores_case():
    users = load_users()
    first = users[0]
    assert first in filter_users(users, first["name"].upper())


def test_filter_no_match_or_empty():
    users = load_users()
    assert filter_users(users, "zzzz-no-match") == []
    assert filter_users(users, "   ") == users