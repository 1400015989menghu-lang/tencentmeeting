# Tencent Meeting PSTN API Documentation

## Overview

The Tencent Meeting PSTN (Public Switched Telephone Network / 电话管理) APIs enable managing phone calls within Tencent Meeting sessions. These APIs allow you to:

- Make batch outbound calls to phone numbers
- Query the status of outbound calls
- Retrieve participant identifiers for PSTN participants
- Export detailed call records for analysis

## Authentication

All PSTN API requests require authentication using the Tencent Meeting REST API authentication mechanism (TC3-HMAC-SHA256 with AK/SK). The authentication is handled automatically by the `TencentMeetingClient` from the `tencent-meeting-auth` skill.

## Base URL

```
https://api.meeting.qq.com
```

## Common Parameters

### Operator ID Types

The `operator_id_type` parameter specifies the type of operator identifier:

- `1`: userid (企业用户 ID)
- `2`: open_id (开放平台用户 ID)
- `4`: ms_open_id (会议系统用户 ID)

---

## API Endpoints

### 1. Batch Outbound Call (批量外呼)

Make outbound calls to multiple phone numbers simultaneously.

**Endpoint:** `POST /v1/meetings/{meetingId}/phone/callout`

**Path Parameters:**
- `meetingId` (string, required): Meeting ID

**Request Body:**

```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "phone_numbers": [
    {
      "area": "string",
      "phone": "string",
      "extension_code": "string"
    }
  ]
}
```

**Body Parameters:**
- `operator_id` (string, required): The ID of the user making the call
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 4=ms_open_id)
- `phone_numbers` (array, required): List of phone numbers to call
  - `area` (string, required): Country/area code (e.g., "86" for China)
  - `phone` (string, required): Phone number
  - `extension_code` (string, optional): Extension code if applicable

**Response:**

```json
{
  "success": [
    {
      "phone": "13800138000",
      "call_id": "call_123456"
    }
  ],
  "failed": [
    {
      "phone": "13900139000",
      "error_code": 1001,
      "error_message": "Phone number invalid"
    }
  ]
}
```

**Example:**

```python
from api import batch_outbound_call

phone_numbers = [
    {"area": "86", "phone": "13800138000"},
    {"area": "86", "phone": "13900139000", "extension_code": "123"},
    {"area": "1", "phone": "4155551234"}
]

result = batch_outbound_call(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    phone_numbers=phone_numbers
)
```

---

### 2. Query Call Status (查询外呼状态)

Query the status of previously initiated outbound calls.

**Endpoint:** `GET /v1/meetings/{meetingId}/phone/callout`

**Path Parameters:**
- `meetingId` (string, required): Meeting ID

**Query Parameters:**
- `operator_id` (string, required): The ID of the user who made the calls
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 4=ms_open_id)

**Response:**

```json
{
  "call_list": [
    {
      "phone": "13800138000",
      "call_id": "call_123456",
      "status": "connected",
      "start_time": 1640000000,
      "answer_time": 1640000005,
      "end_time": null
    },
    {
      "phone": "13900139000",
      "call_id": "call_123457",
      "status": "ringing",
      "start_time": 1640000000,
      "answer_time": null,
      "end_time": null
    }
  ]
}
```

**Call Status Values:**
- `ringing`: Call is ringing
- `connected`: Call is connected
- `disconnected`: Call has ended
- `failed`: Call failed
- `no_answer`: No answer
- `busy`: Line busy

**Example:**

```python
from api import query_call_status

result = query_call_status(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1
)

for call in result.get("call_list", []):
    print(f"Phone: {call['phone']}, Status: {call['status']}")
```

---

### 3. Query PSTN MS Open ID (查询电话参会者 ID)

Retrieve the `ms_open_id` for a PSTN participant, which is needed for other participant management operations.

**Endpoint:** `GET /v1/meetings/{meetingId}/phone/ms-open-id`

**Path Parameters:**
- `meetingId` (string, required): Meeting ID

**Query Parameters:**
- `operator_id` (string, required): Operator ID
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 4=ms_open_id)
- `phone` (string, required): Phone number of the participant

**Response:**

```json
{
  "phone": "13800138000",
  "ms_open_id": "ms_abc123def456",
  "display_name": "+86 138****8000",
  "join_time": 1640000000
}
```

**Example:**

```python
from api import query_pstn_ms_open_id

result = query_pstn_ms_open_id(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    phone="13800138000"
)

ms_open_id = result.get("ms_open_id")
print(f"MS Open ID: {ms_open_id}")
```

**Use Case:**

Once you have the `ms_open_id`, you can use it with other Tencent Meeting APIs to:
- Mute/unmute the participant
- Remove the participant from the meeting
- Grant/revoke host privileges
- Manage participant settings

---

### 4. Export Call Details (导出话单)

Export detailed call records for a specific time range.

**Endpoint:** `GET /v1/meetings/{meetingId}/phone/call-detail`

**Path Parameters:**
- `meetingId` (string, required): Meeting ID

**Query Parameters:**
- `operator_id` (string, required): Operator ID
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 4=ms_open_id)
- `start_time` (string, required): Start time in Unix timestamp (seconds)
- `end_time` (string, required): End time in Unix timestamp (seconds)

**Response:**

```json
{
  "call_detail_list": [
    {
      "phone": "13800138000",
      "call_id": "call_123456",
      "direction": "outbound",
      "start_time": 1640000000,
      "answer_time": 1640000005,
      "end_time": 1640000305,
      "duration": 300,
      "status": "completed",
      "area": "86",
      "cost": 0.50
    }
  ],
  "total_count": 1,
  "total_duration": 300,
  "total_cost": 0.50
}
```

**Response Fields:**
- `phone`: Phone number
- `call_id`: Unique call identifier
- `direction`: Call direction ("inbound" or "outbound")
- `start_time`: Call start time (Unix timestamp)
- `answer_time`: Time when call was answered (Unix timestamp, null if not answered)
- `end_time`: Call end time (Unix timestamp)
- `duration`: Call duration in seconds
- `status`: Call completion status
- `area`: Area/country code
- `cost`: Call cost (if available)

**Example:**

```python
from api import export_call_details
import time

# Get call details for the last 24 hours
end_time = int(time.time())
start_time = end_time - 86400

result = export_call_details(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    start_time=str(start_time),
    end_time=str(end_time)
)

print(f"Total calls: {result.get('total_count')}")
print(f"Total duration: {result.get('total_duration')} seconds")
print(f"Total cost: ${result.get('total_cost')}")
```

---

## Error Handling

All API endpoints may return error responses in the following format:

```json
{
  "error_code": 1001,
  "error_message": "Invalid phone number format",
  "request_id": "req_abc123"
}
```

**Common Error Codes:**

| Error Code | Description |
|------------|-------------|
| 1001 | Invalid phone number format |
| 1002 | Meeting not found |
| 1003 | No permission to make calls |
| 1004 | Phone service not enabled |
| 1005 | Call limit exceeded |
| 1006 | Participant not found |
| 1007 | Invalid time range |
| 2001 | Authentication failed |
| 2002 | Insufficient permissions |
| 5000 | Internal server error |

---

## Rate Limits

- Batch outbound call: Maximum 100 phone numbers per request
- Query operations: 100 requests per minute
- Export call details: Maximum 30-day time range

---

## Best Practices

1. **Batch Processing**: Use batch outbound call API to dial multiple numbers efficiently instead of making individual calls.

2. **Status Polling**: When querying call status, implement appropriate polling intervals (recommended: 2-5 seconds) to avoid rate limiting.

3. **Error Handling**: Always check for errors in the response and implement retry logic for transient failures.

4. **Time Zones**: All timestamps are in Unix timestamp format (seconds). Convert to appropriate time zones for display.

5. **Cost Tracking**: Use the export call details API regularly to track call costs and usage patterns.

6. **Phone Number Format**: Always include the area/country code. Validate phone numbers before making calls.

7. **MS Open ID Caching**: Cache `ms_open_id` values for participants to reduce API calls, but refresh them if operations fail.

---

## Complete Workflow Example

Here's a complete workflow for making calls and tracking their status:

```python
from api import (
    batch_outbound_call,
    query_call_status,
    query_pstn_ms_open_id,
    export_call_details
)
import time

# Step 1: Make batch outbound calls
phone_numbers = [
    {"area": "86", "phone": "13800138000"},
    {"area": "86", "phone": "13900139000"}
]

call_result = batch_outbound_call(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    phone_numbers=phone_numbers
)

print(f"Successfully called: {len(call_result.get('success', []))} numbers")
print(f"Failed calls: {len(call_result.get('failed', []))}")

# Step 2: Wait and query call status
time.sleep(10)

status_result = query_call_status(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1
)

for call in status_result.get("call_list", []):
    print(f"Phone: {call['phone']}, Status: {call['status']}")

# Step 3: Get ms_open_id for connected participants
for call in status_result.get("call_list", []):
    if call["status"] == "connected":
        participant = query_pstn_ms_open_id(
            meeting_id="1234567890",
            operator_id="user123",
            operator_id_type=1,
            phone=call["phone"]
        )
        print(f"Participant MS Open ID: {participant.get('ms_open_id')}")

# Step 4: Export call details at the end
end_time = int(time.time())
start_time = end_time - 3600  # Last hour

details = export_call_details(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    start_time=str(start_time),
    end_time=str(end_time)
)

print(f"Total calls: {details.get('total_count')}")
print(f"Total duration: {details.get('total_duration')} seconds")
```

---

## Support

For additional information, refer to the official Tencent Meeting API documentation or contact Tencent Meeting support.
