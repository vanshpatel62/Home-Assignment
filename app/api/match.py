from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services import validate_image
from app.config import face_detector
from time import perf_counter
from app.services.matcher import FaceMatcher
from app.models.response import FaceMatchResponse





router = APIRouter(tags=["Face Matching"])

@router.post("/match")
async def match_faces(
    image1: UploadFile = File(...),
    image2: UploadFile = File(...)):

    start = perf_counter()

    image1_bytes = await validate_image(image1)
    image2_bytes = await validate_image(image2)

    faces1 = face_detector.detect_face(image1_bytes)
    faces2 = face_detector.detect_face(image2_bytes)

    # embedding1 = faces1[0].embedding
    # embedding2 = faces2[0].embedding
    
    # check any face detected or not
    if len(faces1) == 0:
        raise HTTPException(
        status_code=422,
        detail="No face detected in first image."
    )
    
    if len(faces2) == 0:
        raise HTTPException(
        status_code=422,
        detail="No face detected in first image."
    )
    

    # check multi fase or not
    if len(faces1) > 1:
        return {
            "error": "Multiple faces detected in first image."
        }

    if len(faces2) > 1:
        return {
            "error": "Multiple faces detected in second image."
        }
    

    # return {
    #     "message": "Face detected successfully.",
    #     "faces_detected": {
    #         "image1": len(faces1),
    #         "image2": len(faces2)
    #     }
    # }
    embedding1 = faces1[0].embedding
    embedding2 = faces2[0].embedding

    result = FaceMatcher.compare(
        embedding1,
        embedding2
    )

    processing_time = round(perf_counter() - start,4)


    # return {
    # "message": "Embeddings generated successfully.",
    # # "embedding_dimension": len(embedding1),
    # "faces_detected": {
    #     "image1": len(faces1),
    #     "image2": len(faces2),
    #     "processing_time":processing_time
    #     }
    # }

    return {
        **result,
        "faces_detected": {
            "image1": len(faces1),
            "image2": len(faces2)
        },
        "processing_time": processing_time,
        "error": None
    }