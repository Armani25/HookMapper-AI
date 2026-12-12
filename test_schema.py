
from schemas import MarketingEvent


# Sample AI-generated marketing event
sample_event = {
    "event_name": "Purchase",

    "customer": {
        "email": "rahul@gmail.com",
        "phone": None
    },

    "event_properties": {
        "transaction_id": "TXN90876",
        "transaction_amount": 2499,
        "currency": "INR",
        "payment_status": "completed"
    },

    "field_mappings": [
        {
            "source_field": "buyer_mail",
            "target_field": "customer.email",
            "confidence": 0.99
        },
        {
            "source_field": "txn_amount",
            "target_field": "event_properties.transaction_amount",
            "confidence": 0.95
        }
    ],

    "unmapped_fields": [],

    "overall_confidence": 1.5
}


# Validate the event
try:

    validated_event = MarketingEvent.model_validate(sample_event)

    print("\n--- VALIDATION SUCCESSFUL ---")

    print(validated_event.model_dump())

except Exception as error:

    print("\n--- VALIDATION FAILED ---")

    print(error)
