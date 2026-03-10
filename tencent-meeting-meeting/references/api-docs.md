# Tencent Meeting Pre-Meeting Management API Reference

This document provides detailed reference for the Tencent Meeting pre-meeting management APIs, including all endpoints, parameters, response formats, and error codes.

## Base Information

- **Base URL**: `https://api.meeting.qq.com`
- **Authentication**: TC3-HMAC-SHA256 (handled automatically by `TencentMeetingClient`)
- **Content-Type**: `application/json`
- **Required Headers**: AppId, X-TC-Key, X-TC-Timestamp, X-TC-Nonce, X-TC-Signature, X-TC-Registered

## API Endpoints

### 1. Create Meeting

Creates a new scheduled or quick meeting.

**Endpoint**: `POST /v1/meetings`

**Required Parameters**:
- `userid` (string): User ID of the meeting host
- `instanceid` (integer): Terminal device type
  - 1: PC
  - 2: Mac
  - 3: Android
  - 4: iOS
  - 5: Web
  - 6: iPad
  - 7: Android Pad
  - 8: Mini Program
- `subject` (string): Meeting subject/title
- `type` (integer): Meeting type
  - 0: Scheduled meeting
  - 1: Quick meeting (starts immediately)
- `start_time` (string): Meeting start time in "YYYY-MM-DD HH:MM:SS" format (seconds rounded down to minutes)
- `end_time` (string): Meeting end time in "YYYY-MM-DD HH:MM:SS" format

**Optional Parameters**:
- `hosts` (array): List of host user objects
  - Each object contains: `userid` or `ms_open_id`, `is_anonymous`, `nick_name`
- `invitees` (array): List of invitee user objects (maximum 300 participants)
  - Same structure as hosts
- `password` (string): Meeting password (4-6 digits)
- `meeting_type` (integer): Meeting category
  - 0: Normal meeting
  - 1: Recurring meeting
  - 5: Personal meeting room ID
- `settings` (object): Meeting settings
  - `mute_enable_join` (boolean): Auto-mute on join
  - `allow_unmute_self` (boolean): Allow participants to unmute themselves
  - `mute_all` (boolean): Mute all participants
  - `play_ivr_on_join` (boolean): Play IVR announcement on join
  - `play_ivr_on_leave` (boolean): Play IVR announcement on leave
  - `allow_in_before_host` (boolean): Allow joining before host
  - `auto_in_waiting_room` (boolean): Auto-place in waiting room
  - `allow_screen_shared_watermark` (boolean): Enable screen share watermark
  - `only_allow_enterprise_user_join` (boolean): Restrict to enterprise users only
  - `auto_record_type` (string): Auto-recording type ("none", "local", "cloud")
  - `participant_join_auto_record` (boolean): Start recording when participant joins
  - `enable_host_pause_auto_record` (boolean): Allow host to pause auto-recording
- `enable_live` (boolean): Enable live streaming
- `live_config` (object): Live streaming configuration
  - `live_subject` (string): Live stream title
  - `live_summary` (string): Live stream description
  - `live_password` (string): Live stream password
  - `enable_live_im` (boolean): Enable live chat
  - `enable_live_replay` (boolean): Enable live replay

**Response**:
```json
{
  "meeting_number": 1,
  "meeting_info_list": [
    {
      "meeting_id": "1234567890123456789",
      "meeting_code": "123456789",
      "subject": "Team Standup",
      "hosts": [...],
      "start_time": "2026-03-15 10:00:00",
      "end_time": "2026-03-15 11:00:00",
      "join_url": "https://meeting.tencent.com/dm/xxx",
      "settings": {...}
    }
  ]
}
```

**Error Codes**:
- `190001`: Invalid parameters
- `190002`: Meeting time conflict
- `190003`: Exceeds meeting limit
- `190004`: Invalid meeting password
- `190005`: Invitee list exceeds maximum (300)

---

### 2. Cancel Meeting

Cancels an existing meeting.

**Endpoint**: `POST /v1/meetings/{meetingId}/cancel`

**Path Parameters**:
- `meetingId` (string): Unique meeting ID

**Required Parameters**:
- `userid` (string): User ID of the operator
- `instanceid` (integer): Terminal device type
- `reason_code` (integer): Cancellation reason code
  - 1: Need to reschedule
  - 2: Cancelled by organizer
  - 3: Participant cannot attend
  - 4: Technical issues
  - 5: Other reasons

**Optional Parameters**:
- `meeting_type` (integer): Meeting category (0=normal, 1=recurring, 5=personal_room_id)
- `sub_meeting_id` (string): Sub-meeting ID for recurring meetings
- `reason_detail` (string): Detailed cancellation reason (free text)

**Response**:
```json
{
  "meeting_id": "1234567890123456789",
  "meeting_code": "123456789"
}
```

**Error Codes**:
- `190101`: Meeting not found
- `190102`: No permission to cancel
- `190103`: Meeting already started
- `190104`: Meeting already cancelled

---

### 3. Modify Meeting

Modifies an existing meeting's details.

**Endpoint**: `PUT /v1/meetings/{meetingId}`

**Path Parameters**:
- `meetingId` (string): Unique meeting ID to modify

**Required Parameters**:
- `userid` (string): User ID of the operator
- `instanceid` (integer): Terminal device type

**Optional Parameters** (only provide fields you want to update):
- `subject` (string): New meeting subject
- `hosts` (array): Updated host list
- `invitees` (array): Updated invitee list (max 300)
- `start_time` (string): New start time "YYYY-MM-DD HH:MM:SS"
- `end_time` (string): New end time "YYYY-MM-DD HH:MM:SS"
- `password` (string): New password (4-6 digits, or empty string to remove)
- `settings` (object): Updated meeting settings (same structure as create)
- `meeting_type` (integer): Meeting category
- `enable_live` (boolean): Enable/disable live streaming
- `live_config` (object): Updated live streaming configuration

**Response**:
```json
{
  "meeting_id": "1234567890123456789",
  "meeting_code": "123456789",
  "subject": "Updated Team Standup",
  "start_time": "2026-03-15 11:00:00",
  "end_time": "2026-03-15 12:00:00"
}
```

**Error Codes**:
- `190201`: Meeting not found
- `190202`: No permission to modify
- `190203`: Meeting already started
- `190204`: Invalid modification (e.g., start time in the past)
- `190205`: Time conflict with another meeting

---

### 4. Query Meeting by ID

Retrieves meeting details using the meeting ID.

**Endpoint**: `GET /v1/meetings/{meetingId}`

**Path Parameters**:
- `meetingId` (string): Unique meeting ID

**Query Parameters**:
- `instanceid` (integer, required): Terminal device type
- `operator_id` (string, required): Operator user ID
- `operator_id_type` (integer, required): Operator ID type
  - 1: userid
  - 2: uuid
  - 3: ms_open_id
  - 4: rooms_id

**Response**:
```json
{
  "meeting_number": 1,
  "meeting_info_list": [
    {
      "meeting_id": "1234567890123456789",
      "meeting_code": "123456789",
      "subject": "Team Standup",
      "type": 0,
      "meeting_type": 0,
      "hosts": [
        {
          "userid": "user123",
          "nick_name": "John Doe",
          "is_anonymous": false
        }
      ],
      "invitees": [...],
      "start_time": "2026-03-15 10:00:00",
      "end_time": "2026-03-15 11:00:00",
      "join_url": "https://meeting.tencent.com/dm/xxx",
      "has_password": true,
      "password": "123456",
      "settings": {...},
      "enable_live": false,
      "status": "MEETING_STATE_INIT"
    }
  ]
}
```

**Meeting Status Values**:
- `MEETING_STATE_INVALID`: Invalid state
- `MEETING_STATE_INIT`: Not started
- `MEETING_STATE_STARTED`: In progress
- `MEETING_STATE_ENDED`: Ended
- `MEETING_STATE_CANCELLED`: Cancelled
- `MEETING_STATE_RECYCLED`: Deleted

**Error Codes**:
- `190301`: Meeting not found
- `190302`: No permission to view
- `190303`: Invalid operator ID type

---

### 5. Query Meeting by Code

Retrieves meeting details using the 9-digit meeting code.

**Endpoint**: `GET /v1/meetings`

**Query Parameters**:
- `meeting_code` (string, required): 9-digit meeting code
- `userid` (string, required): User ID making the query
- `instanceid` (integer, required): Terminal device type
- `operator_id` (string, required): Operator user ID
- `operator_id_type` (integer, required): Operator ID type (1-4)

**Response**: Same structure as Query by ID

**Error Codes**:
- `190401`: Meeting code not found
- `190402`: No permission to view
- `190403`: Invalid meeting code format

---

### 6. Query User Meetings

Retrieves all meetings associated with a specific user.

**Endpoint**: `GET /v1/meetings`

**Query Parameters**:
- `userid` (string, required): User ID to query meetings for
- `instanceid` (integer, required): Terminal device type

**Response**:
```json
{
  "meeting_number": 3,
  "meeting_info_list": [
    {
      "meeting_id": "1234567890123456789",
      "meeting_code": "123456789",
      "subject": "Team Standup",
      "type": 0,
      "start_time": "2026-03-15 10:00:00",
      "end_time": "2026-03-15 11:00:00",
      "status": "MEETING_STATE_INIT"
    },
    {
      "meeting_id": "9876543210987654321",
      "meeting_code": "987654321",
      "subject": "Client Meeting",
      "type": 0,
      "start_time": "2026-03-16 14:00:00",
      "end_time": "2026-03-16 15:00:00",
      "status": "MEETING_STATE_INIT"
    }
  ]
}
```

**Error Codes**:
- `190501`: User not found
- `190502`: No meetings found for user

---

## Common Response Fields

### Meeting Info Object

| Field | Type | Description |
|-------|------|-------------|
| `meeting_id` | string | Unique meeting identifier |
| `meeting_code` | string | 9-digit meeting code for joining |
| `subject` | string | Meeting title/subject |
| `type` | integer | 0=scheduled, 1=quick |
| `meeting_type` | integer | 0=normal, 1=recurring, 5=personal_room |
| `start_time` | string | Start time "YYYY-MM-DD HH:MM:SS" |
| `end_time` | string | End time "YYYY-MM-DD HH:MM:SS" |
| `join_url` | string | Meeting join URL |
| `hosts` | array | List of host users |
| `invitees` | array | List of invited users |
| `has_password` | boolean | Whether meeting has password |
| `password` | string | Meeting password (if permitted to view) |
| `settings` | object | Meeting settings configuration |
| `enable_live` | boolean | Live streaming enabled |
| `live_config` | object | Live streaming configuration |
| `status` | string | Current meeting status |

### User Object

| Field | Type | Description |
|-------|------|-------------|
| `userid` | string | User ID |
| `ms_open_id` | string | Alternative: Microsoft Open ID |
| `nick_name` | string | Display name |
| `is_anonymous` | boolean | Anonymous participant flag |

---

## Global Error Codes

| Code | Message | Description |
|------|---------|-------------|
| `100001` | Authentication failed | Invalid credentials or signature |
| `100002` | Rate limit exceeded | Too many requests |
| `100003` | Invalid timestamp | Request timestamp out of acceptable range |
| `100004` | Invalid AppId | AppId not found or inactive |
| `100005` | Insufficient permissions | User lacks required permissions |
| `190000` | Generic meeting error | General meeting operation error |
| `190001` | Invalid parameters | Request parameters validation failed |
| `200001` | Internal server error | Server-side error occurred |

---

## Time Format Notes

- All timestamps use Beijing Time (UTC+8)
- Format: "YYYY-MM-DD HH:MM:SS"
- Seconds are rounded down to minutes
- Example: "2026-03-15 10:00:00"
- Meeting duration must be between 15 minutes and 24 hours

---

## Limits and Quotas

- **Maximum invitees**: 300 per meeting
- **Meeting password**: 4-6 digits only
- **Subject length**: Maximum 200 characters
- **Concurrent meetings per user**: Varies by license type
- **API rate limit**: 100 requests per minute per AppId
- **Meeting duration**: 15 minutes to 24 hours

---

## Best Practices

1. **Error Handling**: Always check response status and handle error codes appropriately
2. **Time Validation**: Validate meeting times before calling the API to avoid unnecessary requests
3. **Password Security**: Use strong 6-digit passwords for sensitive meetings
4. **Participant Limits**: Check invitee count before adding to avoid exceeding limits
5. **Status Checking**: Verify meeting status before attempting modifications or cancellations
6. **Recurring Meetings**: Use `sub_meeting_id` when managing individual instances of recurring meetings
7. **Live Streaming**: Configure `live_config` only when `enable_live` is true
8. **Settings Optimization**: Only include settings fields you want to explicitly configure

---

## Python API Usage Examples

### Create a Scheduled Meeting
```python
from api import create_meeting

response = create_meeting(
    userid="user123",
    instanceid=1,
    subject="Weekly Team Sync",
    type=0,  # scheduled
    start_time="2026-03-15 10:00:00",
    end_time="2026-03-15 11:00:00",
    password="123456",
    settings={
        "mute_enable_join": True,
        "allow_unmute_self": True,
        "allow_in_before_host": True
    }
)
print(f"Meeting created: {response['meeting_info_list'][0]['meeting_code']}")
```

### Modify Meeting Time
```python
from api import modify_meeting

response = modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    start_time="2026-03-15 11:00:00",
    end_time="2026-03-15 12:00:00"
)
print("Meeting time updated successfully")
```

### Cancel Meeting
```python
from api import cancel_meeting

response = cancel_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    reason_code=1,
    reason_detail="Rescheduling to next week"
)
print("Meeting cancelled")
```

### Query User's Meetings
```python
from api import query_user_meetings

response = query_user_meetings(
    userid="user123",
    instanceid=1
)
print(f"Found {response['meeting_number']} meetings")
for meeting in response['meeting_info_list']:
    print(f"- {meeting['subject']} at {meeting['start_time']}")
```
