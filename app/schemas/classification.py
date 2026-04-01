from pydantic import BaseModel, Field
from typing import Optional

class ClassificationResponse(BaseModel):
    """
    Pydantic schema defining the strict JSON structure
    returned by the classification API.
    """
    is_pickup: Optional[bool] = Field(None, description="True if document is a pickup document, otherwise False/Null")
    is_unload: Optional[bool] = Field(None, description="True if document is an unload document, otherwise False/Null")
    is_odometer: Optional[bool] = Field(None, description="True if image shows an odometer, otherwise False/Null")
    is_unknown: bool = Field(..., description="True if the document doesn't match other categories or is unclear")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score from 0.0 to 1.0")
