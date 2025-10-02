import boto3


def upload_json_bytes(body: bytes, bucket: str, key: str, **extra):
    boto3.client("s3").put_object(
        Bucket=bucket, Key=key, Body=body,
        ContentType=extra.get("content_type", "application/json"),
        **{k: v for k, v in extra.items() if k not in {"content_type"}}
    )
