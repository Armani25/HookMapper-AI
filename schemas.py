
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Any


# ==========================================
# 1. CUSTOMER INFORMATION
# ==========================================

class CustomerInfo(BaseModel):

    email: Optional[str] = None
    phone: Optional[str] = None
    user_id: Optional[str] = None

    # Allow additional customer identifiers
    model_config = ConfigDict(extra="allow")


# ==========================================
# 2. FIELD MAPPING INFORMATION
# ==========================================

class FieldMapping(BaseModel):

    source_field: str = Field(
        min_length=1,
        description="Original field name from webhook"
    )

    target_field: str = Field(
        min_length=1,
        description="Standard marketing field name"
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1"
    )

    is_uncertain: bool = False

    rationale: Optional[str] = None


# ==========================================
# 3. MARKETING EVENT SCHEMA
# ==========================================

class MarketingEvent(BaseModel):

    # Supports standard and custom event names
    event_name: str = Field(
        min_length=1,
        description="Marketing event name"
    )

    customer: CustomerInfo = Field(
        default_factory=CustomerInfo
    )

    # Dynamic event properties
    event_properties: dict[str, Any] = Field(
        default_factory=dict
    )

    # Original to standardized field mappings
    field_mappings: list[FieldMapping] = Field(
        default_factory=list
    )

    # Fields that could not be mapped
    unmapped_fields: list[str] = Field(
        default_factory=list
    )

    # Overall AI confidence
    overall_confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    model_config = ConfigDict(extra="forbid")
