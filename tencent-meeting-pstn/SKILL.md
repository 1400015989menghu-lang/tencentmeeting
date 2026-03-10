---
name: tencent-meeting-pstn
description: Tencent Meeting PSTN (电话管理) management - batch outbound calls to phone numbers, query call status, get PSTN participant IDs, and export call detail records. Use when users need phone dial-in/dial-out for meetings. Triggers on "PSTN", "phone call", "电话外呼", "dial out", "phone participants", "call detail record", "batch call".
---

# Tencent Meeting PSTN (电话管理)

## Overview

This skill provides comprehensive PSTN (Public Switched Telephone Network / 电话管理) management capabilities for Tencent Meeting. It enables you to programmatically manage phone calls in meetings, including making batch outbound calls, querying call status, retrieving participant identifiers, and exporting call detail records.

**When to use this skill:**
- Making outbound calls to phone numbers during meetings
- Checking the status of phone calls
- Getting participant IDs for PSTN participants
- Exporting call records for analysis and billing
- Managing phone-based meeting participants

## Quick Start

### 1. Make Batch Outbound Calls

Call multiple phone numbers simultaneously:

```python
from scripts.api import batch_outbound_call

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

print(f"Successfully called: {len(result.get('success', []))} numbers")
print(f"Failed calls: {len(result.get('failed', []))}")
```

### 2. Query Call Status

Check the status of your outbound calls:

```python
from scripts.api import query_call_status

result = query_call_status(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1
)

for call in result.get("call_list", []):
    print(f"Phone: {call['phone']}, Status: {call['status']}")
```

**Status values:**
- `ringing`: Call is ringing
- `connected`: Call is connected
- `disconnected`: Call has ended
- `failed`: Call failed
- `no_answer`: No answer
- `busy`: Line busy

### 3. Get PSTN Participant ID

Retrieve the `ms_open_id` for a PSTN participant (needed for participant management operations):

```python
from scripts.api import query_pstn_ms_open_id

result = query_pstn_ms_open_id(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1,
    phone="13800138000"
)

ms_open_id = result.get("ms_open_id")
print(f"Participant ID: {ms_open_id}")
```

The `ms_open_id` can then be used with other Tencent Meeting APIs to:
- Mute/unmute the participant
- Remove the participant from the meeting
- Grant/revoke host privileges
- Manage participant settings

### 4. Export Call Details

Export detailed call records for analysis:

```python
from scripts.api import export_call_details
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

for call in result.get("call_detail_list", []):
    print(f"Phone: {call['phone']}, Duration: {call['duration']}s, Cost: ${call['cost']}")
```

## Function Reference

### batch_outbound_call()

Make batch outbound calls to multiple phone numbers.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 4=ms_open_id)
- `phone_numbers` (list): List of phone number dictionaries with `area`, `phone`, and optional `extension_code`
- `client` (optional): TencentMeetingClient instance

**Returns:** Dictionary with `success` and `failed` lists

---

### query_call_status()

Query the status of outbound calls.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 4=ms_open_id)
- `client` (optional): TencentMeetingClient instance

**Returns:** Dictionary with `call_list` containing call status information

---

### query_pstn_ms_open_id()

Get the ms_open_id for a PSTN participant.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 4=ms_open_id)
- `phone` (str): Phone number to query
- `client` (optional): TencentMeetingClient instance

**Returns:** Dictionary with `ms_open_id` and participant information

---

### export_call_details()

Export call detail records for a time range.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 4=ms_open_id)
- `start_time` (str): Start time (Unix timestamp in seconds)
- `end_time` (str): End time (Unix timestamp in seconds)
- `client` (optional): TencentMeetingClient instance

**Returns:** Dictionary with `call_detail_list`, `total_count`, `total_duration`, and `total_cost`

## Complete Workflow Example

Here's a complete workflow for managing phone calls in a meeting:

```python
from scripts.api import (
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

# Step 2: Wait and query call status
time.sleep(10)

status_result = query_call_status(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1
)

# Step 3: Get ms_open_id for connected participants
for call in status_result.get("call_list", []):
    if call["status"] == "connected":
        participant = query_pstn_ms_open_id(
            meeting_id="1234567890",
            operator_id="user123",
            operator_id_type=1,
            phone=call["phone"]
        )
        print(f"Connected participant: {participant.get('ms_open_id')}")

# Step 4: Export call details after the meeting
end_time = int(time.time())
start_time = end_time - 3600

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

## Best Practices

1. **Batch Processing**: Use batch outbound call API to dial multiple numbers efficiently instead of making individual calls.

2. **Status Polling**: When querying call status, implement appropriate polling intervals (recommended: 2-5 seconds) to avoid rate limiting.

3. **Error Handling**: Always check for errors in the response and implement retry logic for transient failures.

4. **Phone Number Format**: Always include the area/country code. Validate phone numbers before making calls.
   - China: `{"area": "86", "phone": "13800138000"}`
   - US: `{"area": "1", "phone": "4155551234"}`

5. **MS Open ID Caching**: Cache `ms_open_id` values for participants to reduce API calls, but refresh them if operations fail.

6. **Cost Tracking**: Use the export call details API regularly to track call costs and usage patterns.

7. **Rate Limits**:
   - Batch outbound call: Maximum 100 phone numbers per request
   - Query operations: 100 requests per minute
   - Export call details: Maximum 30-day time range

## Common Use Cases

### Use Case 1: Automated Conference Calls

Automatically call a list of participants when a meeting starts:

```python
# Read phone numbers from a file or database
participants = [
    {"area": "86", "phone": "13800138000"},
    {"area": "86", "phone": "13900139000"},
    {"area": "1", "phone": "4155551234"}
]

# Make the calls
result = batch_outbound_call(
    meeting_id=meeting_id,
    operator_id=organizer_id,
    operator_id_type=1,
    phone_numbers=participants
)
```

### Use Case 2: Call Status Dashboard

Build a real-time dashboard showing call status:

```python
import time

def monitor_calls(meeting_id, operator_id):
    while True:
        status = query_call_status(meeting_id, operator_id, 1)

        connected = sum(1 for c in status.get("call_list", []) if c["status"] == "connected")
        ringing = sum(1 for c in status.get("call_list", []) if c["status"] == "ringing")
        failed = sum(1 for c in status.get("call_list", []) if c["status"] == "failed")

        print(f"Connected: {connected}, Ringing: {ringing}, Failed: {failed}")

        time.sleep(5)
```

### Use Case 3: Billing Report

Generate a billing report for phone calls:

```python
import time
from datetime import datetime, timedelta

# Get last month's calls
end_time = int(time.time())
start_time = int((datetime.now() - timedelta(days=30)).timestamp())

details = export_call_details(
    meeting_id=meeting_id,
    operator_id=operator_id,
    operator_id_type=1,
    start_time=str(start_time),
    end_time=str(end_time)
)

# Generate report
print(f"Billing Report for Meeting {meeting_id}")
print(f"Period: {datetime.fromtimestamp(start_time)} to {datetime.fromtimestamp(end_time)}")
print(f"Total Calls: {details.get('total_count')}")
print(f"Total Duration: {details.get('total_duration')} seconds")
print(f"Total Cost: ${details.get('total_cost')}")
```

## Resources

### scripts/api.py

Python functions for all PSTN API operations. Import and use these functions directly in your code.

### references/api-docs.md

Comprehensive API documentation including:
- Detailed endpoint descriptions
- Request/response formats
- Error codes and handling
- Complete workflow examples
- Rate limits and best practices

## Dependencies

This skill requires the `tencent-meeting-auth` skill for authentication. The authentication client is automatically imported and used by all API functions.

## Troubleshooting

**Problem**: Calls fail with error code 1004 (Phone service not enabled)
**Solution**: Ensure PSTN service is enabled for your Tencent Meeting account.

**Problem**: Rate limit exceeded (error code 1005)
**Solution**: Reduce the number of phone numbers per batch or implement request throttling.

**Problem**: Invalid phone number format (error code 1001)
**Solution**: Always include the area code and validate phone numbers before calling.

**Problem**: Cannot get ms_open_id for participant
**Solution**: Ensure the participant has answered the call and is connected to the meeting.
