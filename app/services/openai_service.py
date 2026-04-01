import os
import json
from openai import OpenAI
from app.utils.prompts import SYSTEM_PROMPT
from app.schemas.classification import ClassificationResponse

def classify_document(base64_image: str) -> ClassificationResponse:
    """
    Calls OpenAI's Vision model to classify the base64 encoded image.
    Enforces JSON output response.
    
    Args:
        base64_image: The base64 string of the image.
        
    Returns:
        ClassificationResponse object validated by Pydantic.
    """
    # Initialize the client inside function to ensure env variable is loaded
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            max_tokens=300,
            temperature=0.0,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ]
        )
        
        # Extract content
        result_content = response.choices[0].message.content
        if not result_content:
            raise ValueError("Empty response from OpenAI")
            
        # Parse JSON and validate
        parsed_json = json.loads(result_content)
        return ClassificationResponse(**parsed_json)

    except Exception as e:
        print(f"Error during OpenAI classification: {e}")
        # Always return fallback response if parsing fails or an API error occurs
        return ClassificationResponse(
            is_pickup=None,
            is_unload=None,
            is_odometer=None,
            is_unknown=True,
            confidence=0.0
        )
