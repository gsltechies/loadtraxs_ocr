from fastapi import APIRouter, File, UploadFile, HTTPException
from app.schemas.classification import ClassificationResponse
from app.services.openai_service import classify_document
from app.utils.image_utils import encode_image_to_base64

router = APIRouter()

ALLOWED_CONTENT_TYPES = ["image/jpeg", "image/png", "image/webp"]

@router.post("/classify", response_model=ClassificationResponse)
async def classify_image(file: UploadFile = File(...)):
    """
    Accepts an uploaded image file and returns its classification 
    via the OpenAI vision model.
    """
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_CONTENT_TYPES)}"
        )
        
    try:
        # Read file byte data
        image_bytes = await file.read()
        
        if len(image_bytes) == 0:
            raise HTTPException(status_code=400, detail="Empty file provided.")
            
        # Base64 encode the image
        base64_image = encode_image_to_base64(image_bytes)
        
        # Invoke the service
        classification_result = classify_document(base64_image)
        
        return classification_result
        
    except HTTPException:
        # Re-raise intended HTTP exceptions
        raise
    except Exception as e:
        # Catch unexpected errors to avoid crashing the server
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
