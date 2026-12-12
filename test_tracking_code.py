
from ai_mapper import generate_tracking_code

sample_event = {
    "event_name": "Purchase",

    "customer": {
        "email": "rahul@gmail.com",
        "phone": None,
        "user_id": None
    },

    "event_properties": {
        "transaction_id": "TXN90876",
        "transaction_amount": 2499,
        "currency": "INR",
        "payment_status": "completed"
    },

    "field_mappings": [],
    "unmapped_fields": [],
    "overall_confidence": 0.96
}

try:

    javascript_code = generate_tracking_code(sample_event)

    print("\n--- GENERATED JAVASCRIPT CODE ---")

    print(javascript_code)

    # Save generated code into a JavaScript file
    with open("generated_tracking.js", "w", encoding="utf-8") as file:
        file.write(javascript_code)

    print("\nJavaScript file generated successfully!")

except ValueError as error:

    print("\nError:", error)
