# HookMapper AI

**Turn unfamiliar webhooks into structured marketing events using AI.**

HookMapper AI helps marketing and technical teams translate webhook payloads from payment, store, and shipping platforms into standardized marketing events. It also generates a JavaScript integration snippet for sending the event to a tracking REST API.

## The problem

Brands receive webhook data from multiple platforms, and each platform uses different field names and payload structures.

For example, one payment provider might send `buyer_mail`, while another uses `customer_email`. This makes it harder to maintain consistent customer and event tracking.

HookMapper AI uses Gemini to interpret unfamiliar JSON payloads and map their fields into a consistent event structure.

## What it does

1. Accepts a webhook JSON payload.
2. Checks that the input is valid JSON.
3. Enforces a maximum payload size of 100 KB.
4. Uses Gemini to identify the marketing event and map its fields.
5. Validates the AI-generated structure using Pydantic and code-based mapping checks.
6. Displays customer identifiers, event properties, field mappings, confidence, and unmapped fields.
7. Generates a JavaScript snippet for a generic tracking REST API.
8. Applies in-memory AI request limits.

## Built-in examples

- **Clean Payment Webhook:** a sample payment payload that should be processed successfully.
- **Invalid Payment Webhook:** a sample with a negative transaction amount to demonstrate validation.

You can also paste your own made-up JSON payload.

## Technology

- Python
- Streamlit
- Google Gemini API
- Pydantic
- JavaScript (generated integration snippet)

## Run locally

### 1. Clone the repository

```bash
git clone YOUR_PUBLIC_GITHUB_REPOSITORY_URL
cd HookMapper-AI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose your API key.

### 4. Start the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually `http://localhost:8501`.

## Project structure

```text
HookMapper-AI/
│
├── app.py
├── ai_mapper.py
├── checks.py
├── quota.py
├── schemas.py
├── validator.py
├── requirements.txt
├── README.md
├── NOTES.md
├── LICENSE
├── .gitignore
└── samples/
```

## Configuration and safety

- The Gemini API key is loaded from an environment variable.
- Empty input and invalid JSON are rejected.
- Payloads larger than 100 KB are rejected before AI processing.
- AI-generated output is validated before tracking code is generated.
- The current request limits are in-memory: five AI requests per browser session and 100 requests per running application process. They reset when the application restarts and are not a substitute for persistent production rate limiting.
- The generated JavaScript is a code template. It does not send events until configured with a real destination API URL and token.
- Use synthetic data only. Do not paste real customer information.

## Limitations

AI-generated mappings can still be semantically incorrect even when they pass structural validation. Field mappings and confidence scores should be reviewed before using them in a production integration.

The generated tracking code uses a generic REST API format. The destination platform's actual endpoint, authentication, and payload requirements may differ.

## AI usage

Google Gemini is used to interpret unfamiliar webhook fields and propose standardized marketing event mappings. Pydantic and custom Python validation checks are used to validate the generated output. AI-generated results are not treated as automatically correct.

## License

This project is released under the MIT License. See `LICENSE` for details.

---

Built as a solution engineering assignment for Contlo.