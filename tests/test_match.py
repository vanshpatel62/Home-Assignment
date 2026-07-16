from fastapi.testclient import TestClient
from app.main import app
import os

client = TestClient(app)


# def upload(image1,image2):
#     with open(image1,"rb") as image1,open(image2,"rb") as image2:
#         responce=client.post(
#             "/match",
#             files={
#                 "image1": ("img1.jpg", image1, "image/jpeg"),
#                 "image2": ("img2.jpg", image2, "image/jpeg"),
#             }
#         )
#     return responce


def upload(image1_path, image2_path):
    with open(image1_path, "rb") as file1, open(image2_path, "rb") as file2:

        response = client.post(
            "/match",
            files={
                "image1": (
                    os.path.basename(image1_path),
                    file1,
                    "image/jpeg",
                ),
                "image2": (
                    os.path.basename(image2_path),
                    file2,
                    "image/jpeg",
                ),
            },
        )

    return response

def test_same_person():

    response = upload(
        "tests/images/same1.jpg",
        "tests/images/same2.jpg"
    )
    print(response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["match"] is True


def test_different_person():

    response = upload(
        "tests/images/person1.jpg",
        "tests/images/person2.jpg"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["match"] is False


def test_no_face():

    response = upload(
        "tests/images/no_face.jpg",
        "tests/images/no_face.jpg"
    )

    assert response.status_code == 422


def test_multiple_faces():

    response = upload(
        "tests/images/multiple.jpg",
        "tests/images/multiple.jpg"
    )

    assert response.status_code == 422


def test_invalid_extension():

    response = upload(
        "tests/images/invalid.txt",
        "tests/images/invalid.txt"
    )

    assert response.status_code == 415

def test_corrupted_image():

    response = upload(
        "tests/images/corrupt.jpg",
        "tests/images/corrupt.jpg"
    )

    assert response.status_code == 400

def test_same_image_should_match():

    response = upload(
        "tests/images/person1.jpg",
        "tests/images/person1.jpg"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["match"] is True