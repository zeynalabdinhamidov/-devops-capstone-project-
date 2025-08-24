from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from io import BytesIO
import boto3, os, hashlib, qrcode

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_methods=["*"],
    allow_headers=["*"],
)

region = os.getenv("AWS_DEFAULT_REGION", "eu-north-1")
s3 = boto3.client("s3", region_name=region)   # ⬅️ no access keys here
bucket_name = "devops-capstone-bucket1"

@app.post("/generate-qr/")
def generate_qr(url: str = Query(...)):
    try:
        # build QR image
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        qr.add_data(url); qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buf = BytesIO(); img.save(buf, format="PNG"); buf.seek(0)

        # safe object key (no slashes/specials)
        key = hashlib.sha256(url.encode()).hexdigest()[:16]
        file_name = f"qr_codes/{key}.png"

        # upload (private)
        s3.put_object(Bucket=bucket_name, Key=file_name, Body=buf, ContentType="image/png")

        # return presigned URL (works even if bucket is private)
        presigned = s3.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": file_name},
            ExpiresIn=3600
        )
        return {"qr_code_url": presigned}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
