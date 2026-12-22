import json
from pathlib import Path
from unittest.mock import Mock, patch

import pytest
import requests

from api_client import fetch_users


FIXTURE_PATH = Path(__file__).parent / "fixtures" / "users.json"


def load_fixture_users():
    with open(FIXTURE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def test_fetch_users_success():
    sample_users = load_fixture_users()
    mock_response = Mock()
    mock_response.json.return_value = sample_users
    mock_response.raise_for_status.return_value = None

    with patch("api_client.requests.get", return_value=mock_response) as mock_get:
        result = fetch_users()

    assert result == sample_users
    assert len(result) == 3
    mock_get.assert_called_once()


def test_fetch_users_timeout():
    with patch("api_client.requests.get", side_effect=requests.exceptions.Timeout):
        with pytest.raises(RuntimeError, match="timed out"):
            fetch_users()


def test_fetch_users_invalid_response_type():
    mock_response = Mock()
    mock_response.json.return_value = {"not": "a list"}
    mock_response.raise_for_status.return_value = None

    with patch("api_client.requests.get", return_value=mock_response):
        with pytest.raises(RuntimeError, match="expected a list"):
            fetch_users()