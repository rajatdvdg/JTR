import json
import allure

def attach_request_response(response, name="API Call"):
    # Handle request body
    request_body = response.request.body
    if isinstance(request_body, bytes):
        try:
            request_body = request_body.decode("utf-8")
        except Exception:
            request_body = str(request_body)

    # Handle response body
    try:
        response_body = response.json()
        response_body = json.dumps(response_body, indent=2)
    except Exception:
        response_body = response.text

    allure.attach(
        request_body if request_body else "No request body",
        name=f"{name} - Request",
        attachment_type=allure.attachment_type.JSON
    )

    allure.attach(
        response_body,
        name=f"{name} - Response",
        attachment_type=allure.attachment_type.JSON
    )

