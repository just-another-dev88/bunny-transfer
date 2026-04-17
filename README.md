# Bunny.net Storage Transfer

A simple Python script to transfer contents from one bunny.net storage zone to another.

## Features

- Recursive directory transfer.
- Streaming data between zones (no local disk storage required).
- Uses environment variables for secure credential management.

## Prerequisites

- Python 3.x
- `requests` library

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Set the following environment variables:

- `BUNNY_SRC_ZONE`: Source storage zone name.
- `BUNNY_SRC_KEY`: Source storage zone password (Access Key).
- `BUNNY_SRC_REGION`: Source region (e.g., `de`, `ny`, `sg`). Defaults to `de`.
- `BUNNY_DST_ZONE`: Destination storage zone name.
- `BUNNY_DST_KEY`: Destination storage zone password (Access Key).
- `BUNNY_DST_REGION`: Destination region (e.g., `de`, `ny`, `sg`). Defaults to `de`.

Then run the script:

```bash
python transfer.py
```

## Security Note

Always use your **Storage Zone Password** (Access Key) found in the "FTP & API Access" tab of your storage zone. Do NOT use your Account API Key.
