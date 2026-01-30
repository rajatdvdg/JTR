def validate_status(response, expected_status):
    assert response.status_code == expected_status, (
        f"Expected status {expected_status}, "
        f"got {response.status_code}. "
        f"Response: {response.text}"
    )

def validate_field_exists(response, field):
    body = response.json()
    assert field in body, f"Field '{field}' missing in response: {body}"

def validate_field_value(response, field, expected):
    body = response.json()
    assert body.get(field) == expected, (
        f"Expected '{field}' to be '{expected}', "
        f"got '{body.get(field)}'"
    )
