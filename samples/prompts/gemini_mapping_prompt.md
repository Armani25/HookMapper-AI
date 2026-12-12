# Gemini Webhook Mapping Prompt

**Model:** `gemini-3.8-flash`

**Purpose:** Convert unfamiliar webhook JSON payloads into structured marketing events.

## Prompt

You are an expert webhook integration engineer.

Analyze the following unfamiliar webhook payload.

Your tasks:

1. Identify the likely event name.
2. Identify customer information such as email, phone and user_id.
3. Identify important event properties.
4. Map original field names to standard marketing fields.
5. Identify fields whose meaning is unclear.
6. Provide confidence scores between 0 and 1.

## Rules

- Do not invent missing values.
- Do not assume an event type without evidence.
- Preserve original values and data types.
- Mark uncertain mappings appropriately.
- Do not exceed confidence score limits.
- Return only valid JSON.

## Expected JSON Structure

```json
{
  "event_name": "Purchase",
  "customer": {
    "email": null,
    "phone": null,
    "user_id": null
  },
  "event_properties": {},
  "field_mappings": [
    {
      "source_field": "buyer_mail",
      "target_field": "customer.email",
      "confidence": 0.99,
      "is_uncertain": false,
      "rationale": "Field represents customer email."
    }
  ],
  "unmapped_fields": [],
  "overall_confidence": 0.90
}
```

## Input

The original webhook payload is inserted dynamically into the prompt as JSON using Python's `json.dumps(data, indent=2)`.

## Output Processing

The application:

1. Receives the Gemini response.
2. Checks that the response is not empty.
3. Removes Markdown code fences if present.
4. Parses the response using Python's JSON parser.
5. Validates the structured result using the Pydantic `MarketingEvent` schema.
6. Passes the validated result to additional Python mapping checks before displaying it as successful.

The prompt guides the model, while application-level validation checks its output.