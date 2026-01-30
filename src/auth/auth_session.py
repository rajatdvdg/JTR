import requests
from src.config.config import BASE_URL, USERNAME, PASSWORD

class AuthSession:
    _token = None

    @classmethod
    def get_token(cls):
        if cls._token is None:
            response = requests.post(
                f"{BASE_URL}/login",
                json={
                    "username": USERNAME,
                    "password": PASSWORD
                }
            )
            response.raise_for_status()
            cls._token = response.json().get("token")

            if not cls._token:
                raise Exception("Auth token not found in response")

        return cls._token
