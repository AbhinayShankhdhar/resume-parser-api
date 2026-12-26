# AWS S3 Integration – File Upload/Download Script

A simple Python script demonstrating hands-on experience with AWS S3, built using `boto3` (AWS SDK for Python).

## What it does

- **Upload** — pushes a local file to an S3 bucket
- **List** — lists all objects currently stored in the bucket, along with their size
- **Download** — pulls a file from the bucket back to local disk

## Tech Used

- Python 3
- boto3 (AWS SDK for Python)
- AWS S3

## How it works

1. AWS credentials are configured locally via the AWS CLI (`aws configure`), which stores an Access Key ID and Secret Access Key.
2. `boto3.client("s3")` creates a client that authenticates using those credentials.
3. The script calls S3 APIs (`upload_file`, `list_objects_v2`, `download_file`) to interact with the bucket.

## Setup

```bash
pip install boto3
aws configure   # enter Access Key ID, Secret Key, region
```

Update `BUCKET_NAME` in `s3_operations.py` with your own bucket name, then run:

```bash
python s3_operations.py
```

## Sample Output

```
Files in 'abhinay-test-bucket-2026':
  - test.txt (0.02 KB)
```

## Notes

- Credentials are never hardcoded in the script — they're picked up securely from the local AWS CLI config.
- Built as part of exploring AWS S3 for file storage use cases during internship work.
