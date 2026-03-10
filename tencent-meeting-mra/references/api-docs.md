# Tencent Meeting MRA API Documentation

## Overview

MRA (Meeting Room Connector / 会议室连接器) enables integration of H.323 and SIP-based hardware video conferencing endpoints with Tencent Meeting cloud meetings. This API allows you to programmatically manage MRA connections, control layouts, and manage participant interactions.

## Base URL

All endpoints use the Tencent Meeting REST API base URL: `https://api.meeting.qq.com`

## Authentication

All requests require TC3-HMAC-SHA256 authentication. Use the `TencentMeetingClient` from the `tencent-meeting-auth` skill which handles this automatically.

## API Endpoints

### 1. Query MRA Status

**Endpoint:** `GET /v1/mra/{meetingId}/status`

**Description:** Query the connection status of MRA devices in a meeting.

**Path Parameters:**
- `meetingId` (string, required): The meeting ID

**Query Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): Type of operator ID
  - `1` - userid (default)
  - `2` - open_id
  - `3` - ms_open_id

**Response:**
```json
{
  "meeting_id": "1234567890",
  "mra_devices": [
    {
      "dial_string": "room001@example.com",
      "connection_status": 1,
      "ms_open_id": "mra_participant_id",
      "join_time": 1620000000
    }
  ]
}
```

**Response Fields:**
- `connection_status`:
  - `1` - Connected (已连接)
  - `2` - Connecting (连接中)
  - `3` - Disconnected (已断开)
  - `4` - Failed (连接失败)

**Example:**
```python
from scripts.api import query_mra_status

status = query_mra_status(
    meeting_id="1234567890",
    operator_id="user123",
    operator_id_type=1
)
print(f"MRA devices: {status['mra_devices']}")
```

---

### 2. Switch Default Layout

**Endpoint:** `PUT /v1/mra/{meetingId}/layout`

**Description:** Switch the video layout for MRA devices in the meeting.

**Path Parameters:**
- `meetingId` (string, required): The meeting ID

**Request Body:**
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "layout_type": 1
}
```

**Body Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 3=ms_open_id)
- `layout_type` (integer, required): Layout type to apply
  - `1` - Gallery view (宫格视图) - Multiple participants displayed in a grid
  - `2` - Speaker view (演讲者视图) - Focus on active speaker with thumbnails
  - `3` - Floating window view (浮窗视图) - Main content with floating participant windows

**Response:**
```json
{
  "code": 0,
  "message": "success"
}
```

**Example:**
```python
from scripts.api import switch_layout

# Switch to gallery view
result = switch_layout(
    meeting_id="1234567890",
    operator_id="user123",
    layout_type=1
)

# Switch to speaker view
result = switch_layout(
    meeting_id="1234567890",
    operator_id="user123",
    layout_type=2
)
```

---

### 3. Set Raise Hand

**Endpoint:** `POST /v1/mra/{meetingId}/raise-hand`

**Description:** Control the raise hand status for an MRA participant.

**Path Parameters:**
- `meetingId` (string, required): The meeting ID

**Request Body:**
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "ms_open_id": "mra_participant_id",
  "action": 1
}
```

**Body Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 3=ms_open_id)
- `ms_open_id` (string, required): The ms_open_id of the MRA participant
- `action` (integer, required): Raise hand action
  - `1` - Raise hand (举手)
  - `2` - Lower hand (放下手)

**Response:**
```json
{
  "code": 0,
  "message": "success"
}
```

**Example:**
```python
from scripts.api import set_raise_hand

# Raise hand for an MRA participant
result = set_raise_hand(
    meeting_id="1234567890",
    operator_id="user123",
    ms_open_id="mra_participant_id",
    action=1
)

# Lower hand
result = set_raise_hand(
    meeting_id="1234567890",
    operator_id="user123",
    ms_open_id="mra_participant_id",
    action=2
)
```

---

### 4. Call/Hang Up MRA

**Endpoint:** `POST /v1/mra/{meetingId}/call`

**Description:** Initiate a call to an MRA device (H.323/SIP endpoint) or hang up an existing connection.

**Path Parameters:**
- `meetingId` (string, required): The meeting ID

**Request Body:**
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "dial_string": "room001@example.com",
  "action": 1
}
```

**Body Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): Type of operator ID (1=userid, 2=open_id, 3=ms_open_id)
- `dial_string` (string, required): The dial string of the MRA device
  - H.323 format: IP address or hostname (e.g., "192.168.1.100", "room001.example.com")
  - SIP format: SIP URI (e.g., "room001@example.com", "sip:room001@example.com")
- `action` (integer, required): Call action
  - `1` - Call (呼叫) - Initiate connection to the MRA device
  - `2` - Hang up (挂断) - Terminate connection to the MRA device

**Response:**
```json
{
  "code": 0,
  "message": "success"
}
```

**Example:**
```python
from scripts.api import call_mra

# Call an MRA device (SIP)
result = call_mra(
    meeting_id="1234567890",
    operator_id="user123",
    dial_string="room001@example.com",
    action=1
)

# Call an MRA device (H.323)
result = call_mra(
    meeting_id="1234567890",
    operator_id="user123",
    dial_string="192.168.1.100",
    action=1
)

# Hang up an MRA device
result = call_mra(
    meeting_id="1234567890",
    operator_id="user123",
    dial_string="room001@example.com",
    action=2
)
```

---

## Common Use Cases

### Scenario 1: Adding a Conference Room to a Meeting

```python
from scripts.api import call_mra, query_mra_status

# Step 1: Initiate call to the conference room
meeting_id = "1234567890"
operator_id = "user123"
room_dial_string = "conferenceroom@company.com"

call_result = call_mra(
    meeting_id=meeting_id,
    operator_id=operator_id,
    dial_string=room_dial_string,
    action=1  # Call
)

# Step 2: Check connection status
import time
time.sleep(5)  # Wait for connection

status = query_mra_status(
    meeting_id=meeting_id,
    operator_id=operator_id
)

for device in status['mra_devices']:
    if device['dial_string'] == room_dial_string:
        print(f"Room connection status: {device['connection_status']}")
```

### Scenario 2: Managing Meeting Layout for Hardware Devices

```python
from scripts.api import switch_layout

meeting_id = "1234567890"
operator_id = "user123"

# Switch to gallery view for better overview
switch_layout(
    meeting_id=meeting_id,
    operator_id=operator_id,
    layout_type=1  # Gallery view
)

# Later, switch to speaker view for presentation
switch_layout(
    meeting_id=meeting_id,
    operator_id=operator_id,
    layout_type=2  # Speaker view
)
```

### Scenario 3: Managing Participant Interactions

```python
from scripts.api import set_raise_hand

meeting_id = "1234567890"
operator_id = "user123"
mra_participant_id = "mra_device_001"

# Allow MRA participant to signal they want to speak
set_raise_hand(
    meeting_id=meeting_id,
    operator_id=operator_id,
    ms_open_id=mra_participant_id,
    action=1  # Raise hand
)

# After participant finishes speaking
set_raise_hand(
    meeting_id=meeting_id,
    operator_id=operator_id,
    ms_open_id=mra_participant_id,
    action=2  # Lower hand
)
```

---

## Error Handling

All API calls may return error responses. Common error codes:

- `400` - Bad Request: Invalid parameters
- `401` - Unauthorized: Authentication failure
- `403` - Forbidden: Insufficient permissions
- `404` - Not Found: Meeting or resource not found
- `500` - Internal Server Error: Server-side error

Example error response:
```json
{
  "code": 400001,
  "message": "Invalid meeting_id"
}
```

Handle errors appropriately:
```python
try:
    result = call_mra(meeting_id, operator_id, dial_string, 1)
    print("Call initiated successfully")
except Exception as e:
    print(f"Error calling MRA device: {e}")
```

---

## Best Practices

1. **Connection Management**
   - Always check MRA status before attempting operations
   - Wait a few seconds after initiating a call before checking status
   - Handle connection failures gracefully with retry logic

2. **Layout Management**
   - Choose gallery view for meetings with multiple active participants
   - Use speaker view for presentations or single-speaker scenarios
   - Consider the room's display capabilities when selecting layouts

3. **Participant Interactions**
   - Verify ms_open_id before managing raise hand actions
   - Query MRA status to get the correct ms_open_id for devices

4. **Dial String Formats**
   - For H.323: Use IP addresses or hostnames directly
   - For SIP: Use proper SIP URI format (user@domain)
   - Ensure network connectivity between Tencent Meeting and the MRA device

5. **Error Recovery**
   - Implement retry logic for transient failures
   - Log all API calls for debugging
   - Validate input parameters before making API calls

---

## Dependencies

This skill requires:
- **tencent-meeting-auth** skill: Provides `TencentMeetingClient` for authenticated API calls
- Python 3.6 or higher
- Network access to Tencent Meeting API endpoints
- Valid Tencent Meeting API credentials (SecretId and SecretKey)

---

## Additional Resources

- Tencent Meeting API Official Documentation: https://meeting.tencent.com/docs/
- H.323 Protocol Overview: ITU-T H.323 standard
- SIP Protocol Overview: RFC 3261
- MRA Setup Guide: Refer to Tencent Meeting admin console

---

## Support

For issues or questions:
1. Check the API documentation at https://meeting.tencent.com/docs/
2. Review error codes and messages
3. Verify authentication credentials
4. Ensure network connectivity to MRA devices
