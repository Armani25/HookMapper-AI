
from ai_mapper import map_unfamiliar_payload


sample_data = {
    "buyer_mail": "rahul@gmail.com",
    "txn_ref": "TXN90876",
    "txn_amount": 2499,
    "pay_state": "completed",
    "curr": "INR",
    "purchase_timestamp": "2026-12-12"
}


try:

    result = map_unfamiliar_payload(sample_data)

    print("\n--- AI GENERATED MARKETING EVENT ---")

    print(result)

    print("\n--- PYDANTIC VALIDATION ---")

    print("Validation successful!")

except ValueError as error:

    print("\n--- VALIDATION FAILED ---")

    print(error)
