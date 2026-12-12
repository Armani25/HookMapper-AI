
from ai_mapper import map_shopify_order


# Sample Shopify webhook data
sample_data = {
    "id": 10245,
    "email": "customer@gmail.com",
    "total_price": "2499",
    "currency": "INR",
    "financial_status": "paid",
    "customer": {
        "first_name": "Rahul",
        "last_name": "Sharma",
        "phone": "9876543210"
    }
}


# Call the mapping function
mapped_event, missing_fields = map_shopify_order(sample_data)


# Display results
print("\n--- MAPPED MARKETING EVENT ---")
print(mapped_event)

print("\n--- MISSING FIELDS ---")
print(missing_fields)
