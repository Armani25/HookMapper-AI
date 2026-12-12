
# Project Notes - HookMapper AI

## 1. Where the AI could get things wrong

The AI may misunderstand unfamiliar webhook field names, assign an incorrect event name, or map a field to the wrong marketing property.

It may also return invalid or incomplete structured data.

## 2. How incorrect output is caught

I added Pydantic validation to check the structure of the AI-generated marketing event.

I also added deterministic checks in checks.py to verify source fields, validate monetary values, check currency formats, and flag low-confidence mappings.

During testing, a negative transaction amount was rejected by the code-based validation instead of being accepted as a valid event.

## 3. What I deliberately left out

- Live integrations with external commerce platforms.
- Database storage and historical mapping reports.
- Automatic deployment of generated tracking code.
- Advanced user authentication.

The application uses synthetic sample payloads and does not intentionally store submitted webhook data.

## 4. What I would improve with one more day

- Add stronger shared rate limiting.
- Improve handling of ambiguous field mappings.
- Add more sample payloads from different webhook formats.
- Expand automated tests for malformed and incomplete AI responses.
- Improve monitoring and error reporting.

## 5. AI assistance disclosure

- Gemini: Used for webhook payload analysis and marketing event mapping.
- ChatGPT: Used for development assistance, debugging, documentation, and deployment guidance.

All final validation checks are implemented in application code.
