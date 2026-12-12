
import os
import json

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from schemas import MarketingEvent

# Load local environment variables
load_dotenv()


# ==========================================
# API KEY CONFIGURATION
# ==========================================

def get_gemini_api_key():

    # First check local environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    # If unavailable, check Streamlit Cloud secrets
    if not api_key:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "Gemini API key not found. "
            "Please configure GEMINI_API_KEY."
        )

    return api_key


# ==========================================
# 1. SHOPIFY ORDER MAPPING
# ==========================================

def map_shopify_order(data):

    customer = data.get("customer") or {}

    email = data.get("email") or customer.get("email")
    phone = customer.get("phone")

    order_id = data.get("id")
    order_value = data.get("total_price")
    currency = data.get("currency")
    payment_status = data.get("financial_status")

    mapped_event = {
        "event_name": "Order_Placed",

        "customer": {
            "email": email,
            "phone": phone
        },

        "event_properties": {
            "order_id": order_id,
            "order_value": order_value,
            "currency": currency,
            "payment_status": payment_status
        }
    }

    missing_fields = []

    if not email and not phone:
        missing_fields.append("Customer identifier")

    if not order_id:
        missing_fields.append("Order ID")

    if order_value is None:
        missing_fields.append("Order value")

    if not currency:
        missing_fields.append("Currency")

    if not payment_status:
        missing_fields.append("Payment status")

    return mapped_event, missing_fields


# ==========================================
# 2. AI-POWERED UNFAMILIAR PAYLOAD MAPPING
# ==========================================

def map_unfamiliar_payload(data):

    # Get API key from local environment or Streamlit secrets
    api_key = get_gemini_api_key()

    # Initialize Gemini client
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=2,
                attempts=5,
                exp_base=2,
                max_delay=30,
                http_status_codes=[408, 429, 500, 502, 503, 504]
            )
        )
    )

    # Prepare prompt
    prompt = f"""
    You are an expert webhook integration engineer.

    Analyze the following unfamiliar webhook payload.

    Your tasks:

    1. Identify the likely event name.
    2. Identify customer information such as email, phone and user_id.
    3. Identify important event properties.
    4. Map original field names to standard marketing fields.
    5. Identify fields whose meaning is unclear.
    6. Provide confidence scores between 0 and 1.

    Rules:

    - Do not invent missing values.
    - Do not assume an event type without evidence.
    - Preserve original values and data types.
    - Mark uncertain mappings appropriately.
    - Do not exceed confidence score limits.
    - Return only valid JSON.

    Expected JSON structure:

    {{
        "event_name": "Purchase",

        "customer": {{
            "email": null,
            "phone": null,
            "user_id": null
        }},

        "event_properties": {{}},

        "field_mappings": [
            {{
                "source_field": "buyer_mail",
                "target_field": "customer.email",
                "confidence": 0.99,
                "is_uncertain": false,
                "rationale": "Field represents customer email."
            }}
        ],

        "unmapped_fields": [],

        "overall_confidence": 0.90
    }}

    Webhook payload:

    {json.dumps(data, indent=2)}
    """

    # Send request to Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    # Check response
    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    result = response.text.strip()

    # Remove Markdown formatting
    if result.startswith("```"):
        result = result.replace("```json", "", 1)
        result = result.replace("```", "").strip()

    # Convert JSON into Python dictionary
    try:
        mapped_data = json.loads(result)

    except json.JSONDecodeError:
        raise ValueError("Gemini returned invalid JSON.")

    # ==========================================
    # 3. PYDANTIC VALIDATION
    # ==========================================

    try:

        validated_event = MarketingEvent.model_validate(
            mapped_data
        )

        return validated_event.model_dump()

    except ValidationError as error:

        raise ValueError(
            f"AI generated an invalid marketing event:\n{error}"
        )


# ==========================================
# 4. GENERIC REST API JAVASCRIPT GENERATION
# ==========================================

def generate_tracking_code(mapped_event):

    # Validate event before generating code
    try:

        validated_event = MarketingEvent.model_validate(
            mapped_event
        )

        validated_data = validated_event.model_dump()

    except ValidationError as error:

        raise ValueError(
            f"Cannot generate tracking code. Invalid event:\n{error}"
        )

    # Extract standardized event information
    event_name = validated_data.get("event_name")
    customer = validated_data.get("customer") or {}
    event_properties = validated_data.get("event_properties") or {}

    # Prepare tracking payload
    payload = {
        "event_name": event_name,
        "customer": customer,
        "event_properties": event_properties
    }

    # Convert Python dictionary into JSON
    javascript_payload = json.dumps(
        payload,
        indent=4,
        ensure_ascii=False,
        allow_nan=False
    )

    # Generate JavaScript code dynamically
    javascript_code = f'''
// ==========================================
// HOOKMAPPER AI
// GENERATED TRACKING API INTEGRATION
// Generic REST API - JavaScript
// Requires Node.js 18+
// ==========================================

const API_URL = process.env.TRACKING_API_URL;
const API_TOKEN = process.env.TRACKING_API_TOKEN;


// Check API configuration

if (!API_URL || !API_TOKEN) {{
    throw new Error("Tracking API configuration is missing.");
}}


// Standardized Marketing Event

const payload = {javascript_payload};


// Send event to tracking API

async function sendTrackingEvent() {{

    const controller = new AbortController();

    const timeout = setTimeout(() => {{
        controller.abort();
    }}, 15000);

    try {{

        const response = await fetch(API_URL, {{

            method: "POST",

            headers: {{
                "Content-Type": "application/json",
                "Authorization": `Bearer ${{API_TOKEN}}`
            }},

            body: JSON.stringify(payload),

            signal: controller.signal

        }});

        const responseBody = await response.text();

        if (!response.ok) {{

            throw new Error(
                `API Error: ${{response.status}} - ${{responseBody}}`
            );

        }}

        console.log("Event sent successfully!");

        console.log("Event Name:", payload.event_name);

        console.log("HTTP Status:", response.status);

        console.log("API Response:", responseBody);

    }} catch (error) {{

        if (error.name === "AbortError") {{

            console.error("Request timed out.");

        }} else {{

            console.error("Tracking API failed:", error.message);

        }}

        throw error;

    }} finally {{

        clearTimeout(timeout);

    }}

}}


// Execute tracking request

sendTrackingEvent().catch(() => {{

    process.exitCode = 1;

}});
'''

    # Return code instead of creating a physical file
    return javascript_code
