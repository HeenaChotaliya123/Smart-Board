from fastapi import APIRouter, HTTPException
import base64
from io import BytesIO
from apps.calculator.utils import analyze_image
from apps.models.schema import ImageData
from PIL import Image
import traceback

router = APIRouter()

@router.post("")
async def run(payload: ImageData):
    try:
        # 1. Safely split and decode base64 image data
        if "," in payload.image:
            base64_str = payload.image.split(",")[1]
        else:
            base64_str = payload.image
            
        image_data = base64.b64decode(base64_str)
        image_bytes = BytesIO(image_data)
        image = Image.open(image_bytes)
        
        # 2. Call your utility function
        responses = analyze_image(image, dict_of_vars=payload.dict_of_vars)
        
        # 3. Handle empty responses gracefully
        if not responses:
            return {
                "message": "Could not parse the expression. Please draw more clearly.",
                "data": [],
                "status": "success"
            }
        
        # 4. Cleanly process responses
        result_data = []
        for resp in responses:
            result_data.append(resp)
            print("Processing item response: ", resp)
            
        return {
            "message": "Image processed", 
            "data": result_data, 
            "status": "success"
        }

    except Exception as e:
        # Log full traceback for debugging
        print(f"Backend Crash Error: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal Processing Error: {str(e)}")