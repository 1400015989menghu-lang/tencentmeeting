---
name: tencent-meeting-auth
description: Tencent Meeting REST API authentication foundation using TC3-HMAC-SHA256 (AK/SK). Provides a Python HTTP client that automatically handles request signing. Use as a dependency whenever calling any Tencent Meeting API endpoint. Triggers on any Tencent Meeting API call that requires authentication setup, credential configuration, or signature debugging.
---

# Tencent Meeting Auth

Shared authentication library for all Tencent Meeting REST API skills.

## Setup

Set these environment variables before using any Tencent Meeting API skill:

```bash
export TENCENT_MEETING_APP_ID="your_app_id"
export TENCENT_MEETING_SDK_ID="your_sdk_id"
export TENCENT_MEETING_SECRET_ID="your_secret_id"
export TENCENT_MEETING_SECRET_KEY="your_secret_key"
```

## Quick Start

```python
import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient

client = TencentMeetingClient()

# GET request
resp = client.request("GET", "/v1/meetings", params={
    "meeting_code": "637228110",
    "userid": "user1",
    "instanceid": "1"
})

# POST request
resp = client.request("POST", "/v1/meetings", json_body={
    "userid": "user1",
    "instanceid": 1,
    "subject": "Team Standup",
    "type": 0,
    "start_time": "1672531200",
    "end_time": "1672534800"
})
```

## Client API

`TencentMeetingClient.request(method, uri, json_body=None, params=None)` -> dict

- `method`: GET, POST, PUT, DELETE
- `uri`: API path (e.g. `/v1/meetings`)
- `json_body`: Request body dict for POST/PUT
- `params`: Query params dict for GET

Raises `requests.HTTPError` on non-2xx responses.

## Common Parameters

- `operator_id_type`: 1=userid, 2=openid, 3=rooms_id
- `instanceid`: 0=PC, 1=Mac, 2=Android, 3=iOS, 4=Web, 5=iPad

For full auth details, see [references/auth-docs.md](references/auth-docs.md).
