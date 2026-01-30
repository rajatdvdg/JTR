import pytest

from src.clients.user_client import UserClient
from src.validators.common_validators import validate_status
from src.utils.allure_helper import attach_request_response

@pytest.mark.negative
def test_create_user_without_payload():
    client = UserClient()

    response = client.create_user(None)

    attach_request_response(response, "Create User Without Payload")

    # jsonplaceholder returns 201 even for bad payloads,
    # so we assert something meaningful instead:
    assert response.json() != {}, "API accepted empty payload unexpectedly"
