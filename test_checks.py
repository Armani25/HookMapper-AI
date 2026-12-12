
from checks import validate_mapping

# Made-up original webhook
original_payload = {
    "buyer_mail": "rahul@gmail.com",
    "txn_amount": -2499,
    "curr": "INR"
}

# Simulated incorrect output from Gemini
mapped_event = {
    "event_name": "Purchase",
    "customer": {
        "email": "rahul@gmail.com"
    },
    "event_properties": {
        "value": -2499,
        "currency": "INR"
    },
    "field_mappings": [
        {
            "source_field": "buyer_mail",
            "target_field": "customer.email",
            "confidence": 0.99
        },
        {
            "source_field": "txn_amount",
            "target_field": "value",
            "confidence": 0.95
        },
        {
            # Deliberately incorrect source field
            "source_field": "wrong_transaction_field",
            "target_field": "transaction_id",
            "confidence": 0.98
        }
    ]
}

# Run code-based validation
errors, warnings = validate_mapping(
    original_payload,
    mapped_event
)

print("VALIDATION ERRORS:")

for error in errors:
    print("-", error)

print("\nVALIDATION WARNINGS:")

for warning in warnings:
    print("-", warning)

if errors:
    print("\nTEST PASSED: Incorrect AI mapping was caught!")
else:
    print("\nTEST FAILED: No incorrect mapping was detected.")
