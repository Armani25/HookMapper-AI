
import json


def validate_json(payload):

    # Check whether input is empty
    if not payload.strip():
        return False, "Please enter a webhook payload."

    try:

        # Convert JSON string into Python dictionary
        data = json.loads(payload)

        # Check whether the input is a JSON object
        if not isinstance(data, dict):
            return False, "Payload must be a JSON object."

        # Check whether the dictionary is empty
        if not data:
            return False, "Webhook payload cannot be empty."

        return True, data

    except json.JSONDecodeError as error:
        return False, f"Invalid JSON: {error.msg}"
