import base64

def encode_image_to_base64(image_bytes: bytes) -> str:
    """
    Encodes binary image data into a base64 encoded string format.
    
    Args:
        image_bytes (bytes): The raw byte data of the image.
        
    Returns:
        str: The base64 encoded representation of the image.
    """
    return base64.b64encode(image_bytes).decode('utf-8')
