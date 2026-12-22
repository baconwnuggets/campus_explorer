import requests

API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users(url: str = API_URL, timeout: int = 10) -> list:
    """Retrieve fictional user records from the JSONPlaceholder API."""
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "The request timed out. Please check your internet connection and try again."
        ) from exc
    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Could not connect to the API. Please check if you are online."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        raise RuntimeError(
            f"API returned an error status: {exc.response.status_code}."
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Failed to retrieve user data: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("The API response was not valid JSON.") from exc

    if not isinstance(data, list):
        raise RuntimeError("Unexpected API response format: expected a list of users.")

    if not all(isinstance(user, dict) for user in data):
        raise RuntimeError("Unexpected API response format: each user must be an object.")

    return data