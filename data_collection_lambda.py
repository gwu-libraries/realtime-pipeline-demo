import json
from datetime import datetime, timezone
from urllib.request import Request, urlopen
import boto3

BUCKET_NAME = "globally-unique-name"
API_URL = "http://api.open-notify.org/iss-now.json"

s3 = boto3.client("s3")


def handler(event, context):
    request = Request(API_URL)

    with urlopen(request, timeout=30) as response:
        payload = response.read()

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    file_name = f"{timestamp}.json"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=payload,
        ContentType="application/json",
    )

    return None
