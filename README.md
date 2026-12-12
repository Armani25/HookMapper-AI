# HookMapper AI 🔗

**AI-powered webhook to marketing event mapper.**

HookMapper AI converts unfamiliar webhook JSON payloads from e-commerce, payment and shipping platforms into standardized marketing events using Google's Gemini AI.

## Who is it for?

- Marketing teams integrating different platforms.
- Developers working with webhook integrations.
- Solution specialists troubleshooting event tracking and data mapping.

## Features

- Accepts webhook JSON payloads.
- Validates JSON structure and payload size.
- Uses Gemini AI to identify marketing events and map fields.
- Identifies customer information such as email, phone and user ID.
- Generates typed event properties.
- Displays source-to-target field mappings and AI confidence.
- Checks AI-generated mappings using Python validation rules.
- Identifies unmapped fields and potential mapping issues.
- Generates JavaScript code for a generic tracking REST API.
- Includes sample valid and invalid payment webhooks.
- Applies per-session and application-level AI request limits.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Pydantic
- JSON

## Project Structure

```text
HookMapper-AI/
├── app.py
├── ai_mapper.py
├── checks.py
├── validator.py
├── schemas.py
├── quota.py
├── requirements.txt
├── .env.example
├── prompts/
│   └── gemini_mapping_prompt.md
├── NOTES.md
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Armani25/HookMapper-AI.git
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

Open the local URL displayed in your terminal.

## How It Works

1. Paste a webhook JSON payload.
2. The application checks the input.
3. Gemini identifies the event and suggests field mappings.
4. Pydantic validates the structured AI response.
5. Additional Python checks inspect the mapping for errors and warnings.
6. The application displays the standardized event and generates JavaScript tracking code.

## Important Limitations

- AI-generated mappings can be incorrect and should be reviewed.
- Confidence scores are model estimates, not guarantees of correctness.
- Mapping validation checks known rules but cannot guarantee business meaning.
- The generated JavaScript is a template. It requires a real tracking endpoint and authentication configuration before it can send events.
- API request limits are in-memory and reset when the application restarts.

## Privacy

Webhook payloads are processed by the application and sent to the configured Gemini API for mapping. Do not paste real customer or sensitive production data into the demo. The application does not intentionally persist submitted payloads.

## AI Assistance

Google Gemini is used for webhook interpretation and field mapping. AI assistance was also used during development for code generation, debugging, documentation and testing.

## Licence

This project is licensed under the MIT License. See [LICENSE](LICENSE).
