import streamlit as st

from validator import validate_json
from checks import validate_mapping
from quota import consume_request

from ai_mapper import (
    map_unfamiliar_payload,
    generate_tracking_code
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HookMapper AI",
    page_icon="🔗",
    layout="wide"
)


# ==========================================
# 2. APPLICATION HEADING
# ==========================================

st.title("🔗 HookMapper AI")

st.subheader("Webhook to Marketing Event Mapper")

st.write(
    "Convert unfamiliar webhook payloads into "
    "structured marketing events using AI."
)

st.divider()


# ==========================================
# 3. BUILT-IN SAMPLE PAYLOADS
# ==========================================

sample_payloads = {
    "Clean Payment Webhook": '''{
        "buyer_mail": "rahul@gmail.com",
        "txn_ref": "TXN90876",
        "txn_amount": 2499,
        "pay_state": "completed",
        "curr": "INR",
        "purchase_timestamp": "2026-12-12"
    }''',

    "Invalid Payment Webhook": '''{
        "buyer_mail": "rahul@gmail.com",
        "txn_ref": "TXN90876",
        "txn_amount": -2499,
        "pay_state": "completed",
        "curr": "INR"
    }'''
}

selected_sample = st.selectbox(
    "Try a sample webhook",
    list(sample_payloads.keys())
)

sample_payload = sample_payloads[selected_sample]


# ==========================================
# 4. WEBHOOK INPUT
# ==========================================

st.subheader("Step 1: Webhook Input")

st.write(
    "Paste a sample webhook payload from a "
    "store, payment or shipping platform."
)

payload = st.text_area(
    "Paste your webhook JSON",
    value=sample_payload,
    height=300,
    placeholder="Paste your JSON payload here..."
)


# ==========================================

# ==========================================
# 5. PROCESS WEBHOOK
# ==========================================

if st.button("Validate & Map Webhook", type="primary"):

    # Clear previous results
    st.session_state.pop("mapped_event", None)
    st.session_state.pop("tracking_code", None)

    # STEP 1: Check empty input
    if not payload.strip():
        st.error("Please enter a webhook JSON payload.")
        st.stop()

    # STEP 2: Check payload size (maximum 100 KB)
    MAX_PAYLOAD_SIZE = 100 * 1024

    if len(payload.encode("utf-8")) > MAX_PAYLOAD_SIZE:
        st.error(
            "Payload is too large. Maximum allowed size is 100 KB."
        )
        st.stop()

    # STEP 3: Validate JSON
    is_valid, result = validate_json(payload)

    if not is_valid:
        st.error(result)
        st.stop()

    st.success("Webhook JSON is valid!")

    with st.expander("View Original Webhook Payload"):
        st.json(result)

    try:

        # STEP 4: Check AI request quota
        session_requests = st.session_state.get(
            "ai_requests", 0
        )

        allowed, session_requests, message = consume_request(
            session_requests
        )

        if not allowed:
            st.error(message)
            st.stop()

        st.session_state["ai_requests"] = session_requests

        st.info(
            f"AI requests used: {session_requests}/5"
        )

        # STEP 5: AI mapping
        with st.spinner(
            "AI is analyzing and mapping your webhook..."
        ):
            mapped_event = map_unfamiliar_payload(result)

        # STEP 6: Validate AI-generated mappings
        with st.spinner("Checking AI-generated mappings..."):
            errors, warnings = validate_mapping(
                result,
                mapped_event
            )

        if errors:
            st.error("AI mapping validation failed!")

            for error in errors:
                st.write(f"- {error}")

            st.stop()

        st.success("All code-based mapping checks passed!")

        if warnings:
            st.warning("Some mappings need manual review:")

            for warning in warnings:
                st.write(f"- {warning}")

        # STEP 7: Generate tracking code
        with st.spinner(
            "Generating JavaScript tracking integration..."
        ):
            tracking_code = generate_tracking_code(
                mapped_event
            )

        # Store successful results
        st.session_state["mapped_event"] = mapped_event
        st.session_state["tracking_code"] = tracking_code

        st.success("Webhook successfully mapped!")

    except Exception as error:
        st.error(f"Unable to process webhook: {error}")



# ==========================================
# 6. DISPLAY MAPPED MARKETING EVENT
# ==========================================

if "mapped_event" in st.session_state:

    mapped_event = st.session_state["mapped_event"]

    st.divider()

    st.header("Step 2: Generated Marketing Event")

    # Event name
    st.subheader("Marketing Event Name")

    st.title(
        mapped_event.get("event_name", "Unknown Event")
    )

    # Customer information
    st.subheader("Customer Identification")

    customer = mapped_event.get("customer", {})

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Email",
            customer.get("email") or "Not identified"
        )

    with col2:

        st.metric(
            "Phone",
            customer.get("phone") or "Not identified"
        )

    with col3:

        st.metric(
            "User ID",
            customer.get("user_id") or "Not identified"
        )

    # Event properties
    st.subheader("Event Properties")

    event_properties = mapped_event.get(
        "event_properties", {}
    )

    st.json(event_properties)

    # Field mappings
    st.subheader("Field Mappings")

    field_mappings = mapped_event.get(
        "field_mappings", []
    )

    if field_mappings:

        # Hide is_uncertain from the displayed table
        display_mappings = [
            {
                "source_field": item["source_field"],
                "target_field": item["target_field"],
                "confidence": item["confidence"],
                "rationale": item.get("rationale", "")
            }
            for item in field_mappings
        ]

        st.dataframe(
            display_mappings,
            use_container_width=True
        )

    else:

        st.info("No field mappings available.")

    # Unmapped fields
    st.subheader("Unmapped Fields")

    unmapped_fields = mapped_event.get(
        "unmapped_fields", []
    )

    if unmapped_fields:

        st.warning(unmapped_fields)

    else:

        st.success("All fields have been mapped.")

    # Confidence score
    confidence = mapped_event.get(
        "overall_confidence", 0
    )

    st.subheader("AI Mapping Confidence")

    st.progress(
        max(0.0, min(float(confidence), 1.0))
    )

    st.write(
        f"Overall Confidence: {confidence * 100:.1f}%"
    )


# ==========================================
# 7. DISPLAY TRACKING API CODE
# ==========================================

if "tracking_code" in st.session_state:

    st.divider()

    st.header("Step 3: Generated Tracking API Code")

    st.write(
        "The following JavaScript code sends your "
        "standardized marketing event to a Generic REST API."
    )

    tracking_code = st.session_state["tracking_code"]

    st.code(
        tracking_code,
        language="javascript"
    )

    st.download_button(
        label="Download JavaScript Code",
        data=tracking_code,
        file_name="tracking_integration.js",
        mime="text/javascript"
    )


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.caption(
    "HookMapper AI | AI-Powered Webhook "
    "to Marketing Event Integration"
)
