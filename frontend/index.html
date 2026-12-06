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

app = FastAPI(title="ClaimVision AI")

# Set FRONTEND_ORIGINS to comma-separated URLs in deployment.
# Example: http://localhost:3000,https://claimvision.example.com
allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:3000",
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
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"Image must be no larger than {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
        )

    try:
        with Image.open(io.BytesIO(content)) as uploaded_image:
            width, height = uploaded_image.size

            if width * height > MAX_IMAGE_PIXELS:
                raise HTTPException(
                    status_code=413,
                    detail="Image dimensions are too large.",
                )

            uploaded_image.verify()

        # Reopen after verify(), then normalize before hashing.
        with Image.open(io.BytesIO(content)) as uploaded_image:
            image = uploaded_image.convert("RGB")
            phash = str(imagehash.phash(image))

    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        raise HTTPException(
            status_code=400,
            detail="Upload a valid, supported image file.",
        )

    file_hash = hashlib.sha256(content).hexdigest()

    # Placeholder values until YOLO/model inference and claim storage are connected.
    return {
        "claim_id": f"CLM-{uuid.uuid4().hex[:12].upper()}",
        "detected_damage": ["Front Bumper", "Left Headlight"],
        "severity": "Moderate",
        "estimated_cost": "₹20,000",
        "fraud_risk": "Low",
        "phash": phash,
        "sha256": file_hash,
        "recommended_action": "Approve for inspection",
        "analysis_status": "mock",
    }
