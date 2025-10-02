import argparse
import json
import gzip
import os
from download_cms import download_cms
from upload_to_s3 import upload_json_bytes


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bucket", required=True)
    p.add_argument("--key", required=True)
    p.add_argument("--gzip", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    data = download_cms().encode("utf-8")
    if args.gzip:
        data = gzip.compress(data)
        content = {"content_type": "application/json",
                   "ContentEncoding": "gzip"}
    else:
        content = {"content_type": "application/json"}

    if args.dry_run:
        print(f"Prepared {len(rows)} rows, {len(data)} bytes")
        return
    upload_json_bytes(data, args.bucket, args.key, **content)
    print(f"Uploaded s3://{args.bucket}/{args.key}")


if __name__ == "__main__":
    main()
