import requests
from src.config.config import BASE_URL

class BaseClient:

    def _headers(self):
        return {
            "Content-Type": "application/json"
        }

    def get(self, endpoint, params=None):
        return requests.get(
            f"{BASE_URL}{endpoint}",
            headers=self._headers(),
            params=params
        )

    def post(self, endpoint, payload=None):
        return requests.post(
            f"{BASE_URL}{endpoint}",
            headers=self._headers(),
            json=payload
        )

    def put(self, endpoint, payload=None):
        return requests.put(
            f"{BASE_URL}{endpoint}",
            headers=self._headers(),
            json=payload
        )

    def delete(self, endpoint):
        return requests.delete(
            f"{BASE_URL}{endpoint}",
            headers=self._headers()
        )

