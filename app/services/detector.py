import cv2
import numpy as np
import insightface
from fastapi import HTTPException 


class FaceDetector:

    def __init__(self):
        self.model = insightface.app.FaceAnalysis(name="buffalo_l")

        self.model.prepare(ctx_id=-1,det_size=(640, 640))

    
    def detect_face(self, image_bytes: bytes):

        np_array = np.frombuffer(image_bytes, np.uint8)

        image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

        if image is None:
            raise HTTPException(
                status_code=400,
                detail="Unable to decode image."
            )

        faces = self.model.get(image)

        return faces