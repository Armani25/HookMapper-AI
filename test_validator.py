
from validator import validate_json


# Test 1: Valid JSON
payload1 = '{"email": "customer@gmail.com"}'

# Test 2: Invalid JSON
payload2 = '{"email": "customer@gmail.com"'

# Test 3: Empty JSON
payload3 = '{}'

# Test 4: Empty input
payload4 = ''


# Run all tests
test_cases = [
    payload1,
    payload2,
    payload3,
    payload4
]

for i, payload in enumerate(test_cases, start=1):

    is_valid, result = validate_json(payload)

    print(f"\nTest {i}")

    if is_valid:
        print("Status: Valid")
        print("Data:", result)

    else:
        print("Status: Invalid")
        print("Reason:", result)
