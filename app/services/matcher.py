import numpy as np



class FaceMatcher:

    THRESHOLD = 0.60

    @staticmethod
    def cosine_similarity(embedding1, embedding2):
        """
        Calculate cosine similarity between two embeddings.
        """

        embedding1 = np.array(embedding1)
        embedding2 = np.array(embedding2)

        similarity = np.dot(embedding1, embedding2) / (
            np.linalg.norm(embedding1) * np.linalg.norm(embedding2)
        )

        return float(similarity)
    

    @classmethod
    def compare(cls, embedding1, embedding2):

        similarity = cls.cosine_similarity(embedding1, embedding2)

        is_match = similarity >= cls.THRESHOLD

        confidence = round(similarity * 100, 2)

        return {
            "match": is_match,
            "similarity": round(similarity, 4),
            "confidence": confidence,
            "threshold": cls.THRESHOLD
        }