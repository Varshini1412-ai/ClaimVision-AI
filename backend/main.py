import hashlib
import io
import os
import uuid

import imagehash
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError

MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB
MAX_IMAGE_PIXELS = 40_000_000
ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}

app = FastAPI(title="ClaimVision AI")

# Set FRONTEND_ORIGINS to your frontend's exact origin(s) in deployment.
# Multiple origins can be comma-separated.
allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:5500,"
        "http://127.0.0.1:5500,"
        "http://localhost:3000,"
        "http://127.0.0.1:3000",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "ClaimVision AI Backend is Running"}


@app.post("/analyze")
async def analyze_claim(file: UploadFile = File(...)):
    content = await file.read(MAX_UPLOAD_BYTES + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty.",
        )

    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Image must be no larger than 10 MB.",
        )

    try:
        # Verify the uploaded bytes are a supported, readable image.
        with Image.open(io.BytesIO(content)) as uploaded_image:
            image_format = uploaded_image.format
            width, height = uploaded_image.size

            if image_format not in ALLOWED_IMAGE_FORMATS:
                raise HTTPException(
                    status_code=400,
                    detail="Upload a JPG, PNG, or WebP image.",
                )

            if width * height > MAX_IMAGE_PIXELS:
                raise HTTPException(
                    status_code=413,
                    detail="Image dimensions are too large.",
                )

            uploaded_image.verify()

        # Reopen after verify() and normalize before perceptual hashing.
        with Image.open(io.BytesIO(content)) as uploaded_image:
            image = uploaded_image.convert("RGB")
            phash = str(imagehash.phash(image))

    except HTTPException:
        raise
    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError,
    ):
        raise HTTPException(
            status_code=400,
            detail="Upload a valid JPG, PNG, or WebP image.",
        )

    sha256_hash = hashlib.sha256(content).hexdigest()

    # Demo values: replace these with actual model inference and claim logic.
    return {
        "claim_id": f"CLM-{uuid.uuid4().hex[:12].upper()}",
        "detected_damage": ["Front Bumper", "Left Headlight"],
        "severity": "Moderate",
        "estimated_cost": "₹20,000",
        "fraud_risk": "Low",
        "phash": phash,
        "sha256": sha256_hash,
        "recommended_action": "Approve for inspection",
        "analysis_status": "mock",
    }
