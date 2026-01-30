import pytest
from src.data.user_payloads import valid_user_payload
from src.clients.user_client import UserClient
from src.validators.common_validators import (
    validate_status,
    validate_field_exists
)
from src.validators.schema_validator import validate_schema
from src.utils.allure_helper import attach_request_response


@pytest.mark.smoke
@pytest.mark.regression
def test_create_user():
    client = UserClient()

    payload = valid_user_payload()
    response = client.create_user(payload)

    attach_request_response(response, "Create User")

    validate_status(response, 201)
    validate_schema(response, "schemas/create_post_schema.json")
    validate_field_exists(response, "id")

    user_id = response.json()["id"]

    # Cleanup (important)
    client.delete_user(user_id)
