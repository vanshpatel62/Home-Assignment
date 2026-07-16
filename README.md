# Home-Assignment
Home Assignment is a project about Face detect and and comparison

# Face Matching API

A RESTful Face Matching API built with **FastAPI** that compares two uploaded face images and determines whether they belong to the same person using **InsightFace** face embeddings and **Cosine Similarity**.

---

# Project Overview

This project provides a REST API for face verification. It accepts two uploaded images, detects faces, extracts facial embeddings, compares them using cosine similarity, and returns whether the faces belong to the same person.

The project is designed with clean architecture, modular code organization, automated testing, comprehensive error handling, and interactive API documentation.

---

# Features

* Upload and compare two face images
* Face detection using InsightFace
* Face embedding generation
* Cosine similarity calculation
* Match / No Match prediction
* Confidence score
* Similarity threshold
* Processing time
* Number of detected faces
* Health Check API
* Swagger UI Documentation
* Automated Testing with Pytest
* Comprehensive edge-case handling

---

# Technology Stack

| Technology         | Purpose                                    |
| ------------------ | ------------------------------------------ |
| Python             | Programming Language                       |
| FastAPI            | REST API Framework                         |
| Uvicorn            | ASGI Server                                |
| InsightFace        | Face Detection & Face Embedding Generation |
| ONNX Runtime       | Executes InsightFace ONNX Models           |
| OpenCV             | Image Decoding & Preprocessing             |
| NumPy              | Image Array Processing                     |
| Scikit-learn       | Cosine Similarity Calculation              |
| Pytest             | Automated Testing                          |
| HTTPX / TestClient | API Testing                                |

---

# Project Workflow

```text
                    Client
                       │
                       │
             Upload Two Images
                       │
                       ▼
             POST /match Endpoint
                       │
                       ▼
               Input Validation
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   Empty File    Invalid Format   Low Resolution
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
              OpenCV Image Decode
                       │
                       ▼
         InsightFace Face Detection
                       │
        ┌──────────────┼──────────────┐
        │              │              │
     No Face      Multiple Faces   One Face
        │              │              │
        ▼              ▼              ▼
   Return Error   Return Error   Generate Embeddings
                                        │
                                        ▼
                             Cosine Similarity
                                        │
                                        ▼
                            Compare with Threshold
                                        │
                                        ▼
                               Generate Response
```

---

# Project Structure

```text
Home_Assignment/
│
├── app/
│   ├── api/
│   │   ├── health.py
│   │   ├── match.py
│   │   └── __init__.py
│   │
│   ├── models/
│   │   └── response.py
│   │
│   ├── services/
│   │   ├── detector.py
│   │   ├── matcher.py
│   │   ├── validator.py
│   │   └── __init__.py
│   │
│   ├── utils/
│   │   └── logger.py
│   │
│   ├── config.py
│   ├── dependencies.py
│   ├── main.py
│   └── __init__.py
│
├── tests/
│   ├── images/
│   ├── test_health.py
│   └── test_match.py
│
├── sample_images/
├── screenshots/
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore
```

---

# API Endpoints

## Health Check

### GET `/health`

Returns the current status of the API.

### Response

```json
{
    "status": "healthy"
}
```

---

## Face Matching

### POST `/match`

Compares two uploaded images and determines whether they belong to the same person.

### Request

Content-Type

```text
multipart/form-data
```

### Parameters

| Parameter | Type       | Required |
| --------- | ---------- | -------- |
| image1    | Image File | Yes      |
| image2    | Image File | Yes      |

---

### Successful Response

```json
{
    "match": true,
    "similarity": 0.82,
    "confidence": 82.0,
    "threshold": 0.60,
    "faces_detected": {
        "image1": 1,
        "image2": 1
    },
    "processing_time": 0.83,
    "error": null
}
```

---

# Edge Cases Handled

The API validates and handles the following scenarios:

* No face detected
* Multiple faces detected
* Unsupported image format
* Corrupted image
* Empty uploaded file
* Low-resolution image
* Same image uploaded twice

Appropriate HTTP status codes and meaningful error messages are returned for each case.

---

# Libraries Used

## FastAPI

FastAPI is used to build a high-performance REST API with automatic Swagger documentation.

---

## InsightFace

InsightFace provides:

* Face Detection
* Face Alignment
* Face Embedding Generation

Each detected face is converted into a numerical embedding vector representing its unique facial features.

---

## ONNX Runtime

InsightFace models are distributed in ONNX format.

ONNX Runtime loads and executes these deep learning models efficiently on CPU (or GPU if available).

---

## OpenCV

OpenCV is used for:

* Reading uploaded images
* Decoding image bytes
* Image preprocessing
* Resolution validation

---

## NumPy

NumPy converts image bytes into numerical arrays that can be processed by OpenCV and InsightFace.

---

## Scikit-learn

Scikit-learn is used to calculate **Cosine Similarity** between two face embeddings.

Higher cosine similarity indicates a higher probability that the two images belong to the same individual.

---

## Pytest

Pytest is used to automate API testing.

Implemented test cases include:

* Same Person
* Different Person
* No Face
* Multiple Faces
* Invalid Image
* Corrupted Image
* Identical Images
* Health Endpoint

---

# Face Matching Algorithm

The API follows the following sequence:

1. Receive two uploaded images.
2. Validate file type and input.
3. Decode images using OpenCV.
4. Detect faces using InsightFace.
5. Ensure exactly one face exists in each image.
6. Generate face embeddings.
7. Calculate cosine similarity.
8. Compare similarity against the configured threshold.
9. Return the prediction and metadata.

---

# Similarity Decision

The default similarity threshold is:

```text
0.60
```

Decision Rule

```text
If Similarity >= Threshold

Match = True

Else

Match = False
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/vanshpatel62/Home_Assignment.git
```

Move into the project

```bash
cd Home_Assignment
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

Start the API server

```bash
uvicorn app.main:app --reload
```

API Base URL

```text
http://127.0.0.1:8000
```

Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation

```text
http://127.0.0.1:8000/redoc
```

---

# Running Tests

Execute all automated tests

```bash
pytest
```

---

# Sample Images

The repository contains sample images for:

* Same Person
* Different Person
* Multiple Faces
* No Face
* Invalid Image

These images are located in:

```text
sample_images/
tests/images/
```

---

# Assumptions

* Each uploaded image should contain only one face.
* Images should be clear and front-facing for better accuracy.
* Default similarity threshold is 0.60.
* Public-domain or AI-generated images are used for testing.

---

# Future Improvements

* Batch Face Matching API
* Docker Support
* Streamlit Web Interface
* Performance Benchmarking
* GPU Acceleration
* Configurable Similarity Threshold
* Request Logging
* Authentication & Authorization


---

# License

This project was developed as part of an **AI Engineer Intern Take-Home Assignment** for educational and evaluation purposes.
