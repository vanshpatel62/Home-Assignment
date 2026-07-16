from fastapi import UploadFile, HTTPException
from PIL import Image
from io import BytesIO

# ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}
Allowed_extensions= {"jpg", "jpeg", "png"}

# MIN_WIDTH = 100
# MIN_HEIGHT = 100

min_width=100
min_height=100


async def validate_image(file: UploadFile) -> bytes:

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Image filename is missing."
        )
    
    extension = file.filename.split(".")[-1].lower()

    if extension not in Allowed_extensions:
        raise HTTPException(
            status_code=415,
            detail=f"image format ERROR . Use only: {', '.join(Allowed_extensions)}"
        )

    image_bytes = await file.read()

    if len(image_bytes) == 0:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )
    
    try:
        image = Image.open(BytesIO(image_bytes))
        image.verify()
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image."
        )
    
    image = Image.open(BytesIO(image_bytes))

    width, height = image.size

    if width < min_width or height < min_height:
        raise HTTPException(
            status_code=400,
            detail=f"Low resolution image. Minimum size is {min_width}x{min_height}px."
        )

    return image_bytes