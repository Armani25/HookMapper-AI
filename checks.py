
import re
from decimal import Decimal, InvalidOperation
from datetime import datetime


def get_nested_value(data, field):
    """Find a field in a nested webhook payload."""

    if field in data:
        return data[field]

    for value in data.values():
        if isinstance(value, dict):
            result = get_nested_value(value, field)

            if result is not None:
                return result

    return None


def validate_mapping(original_payload, mapped_event):

    errors = []
    warnings = []

    mappings = mapped_event.get("field_mappings", [])

    # Check 1: Verify that mapped source fields exist
    for mapping in mappings:

        source = mapping["source_field"]

        value = get_nested_value(original_payload, source)

        if value is None:
            errors.append(
                f"Source field '{source}' does not exist in the original webhook."
            )

        # Check 2: Validate monetary values
        target = mapping["target_field"].split(".")[-1]

        if target in ["value", "amount", "price", "discount"] and value is not None:

            try:
                number = Decimal(str(value))

                if not number.is_finite() or number < 0:
                    raise ValueError()

            except (InvalidOperation, ValueError):
                errors.append(
                    f"'{source}' should contain a valid non-negative number."
                )

        # Check 3: Validate currency format
        if target == "currency" and value is not None:

            if not re.fullmatch(r"[A-Z]{3}", str(value)):
                errors.append(
                    f"'{source}' should contain a three-letter uppercase currency code."
                )

        # Check 4: Flag low-confidence mappings
        confidence = mapping.get("confidence", 0)

        if confidence < 0.70:
            warnings.append(
                f"Low confidence mapping: '{source}' -> '{mapping['target_field']}'."
            )

    # Check 5: Validate customer email
    email = mapped_event.get("customer", {}).get("email")

    if email:
        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            str(email)
        ):
            errors.append("The mapped customer email format is invalid.")

    # Check 6: Validate timestamps in event properties
    properties = mapped_event.get("event_properties", {})

    timestamp = properties.get("timestamp")

    if timestamp:

        try:
            datetime.fromisoformat(
                str(timestamp).replace("Z", "+00:00")
            )

        except ValueError:
            errors.append("The event timestamp is not in a valid ISO format.")

    return errors, warnings
