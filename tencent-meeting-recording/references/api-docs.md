# Tencent Meeting Recording API Documentation

## Overview

This document provides detailed documentation for the Tencent Meeting Recording API endpoints. All functions use the `TencentMeetingClient` from the `tencent-meeting-auth` skill for authentication.

## API Endpoints

### 1. List Recordings

**Endpoint:** `GET /v1/records`

**Description:** Query recording list within a specified time range. Supports filtering by meeting ID, meeting code, media type, and recording type.

**Function:** `list_recordings()`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `operator_id` | string | Yes | Operator user ID or open ID |
| `operator_id_type` | int | Yes | ID type: `1` = user_id, `2` = open_id |
| `start_time` | int | Yes | Query start time (Unix timestamp in seconds) |
| `end_time` | int | Yes | Query end time (Unix timestamp in seconds) |
| `page` | int | No | Page number (default: 1) |
| `page_size` | int | No | Records per page (default: 20, max: 50) |
| `meeting_id` | string | No | Filter by meeting ID |
| `meeting_code` | string | No | Filter by meeting code |
| `media_set_type` | int | No | Media type: `0` = all, `1` = video only, `2` = audio only |
| `query_record_type` | int | No | Recording type: `0` = all, `1` = cloud recordings only |

**Example:**

```python
from api import list_recordings
import time

# Get all recordings from the last 30 days
end_time = int(time.time())
start_time = end_time - (30 * 24 * 60 * 60)

result = list_recordings(
    operator_id="user123",
    operator_id_type=1,
    start_time=start_time,
    end_time=end_time,
    page=1,
    page_size=20
)

print(f"Found {result['total_count']} recordings")
for record in result['record_meetings']:
    print(f"- {record['subject']} ({record['meeting_id']})")
```

**Response Structure:**

```json
{
  "total_count": 100,
  "current_page": 1,
  "current_size": 20,
  "record_meetings": [
    {
      "meeting_id": "1234567890",
      "meeting_code": "123456789",
      "subject": "Weekly Team Meeting",
      "host_user_id": "user123",
      "record_files": [
        {
          "record_file_id": "rec_abc123",
          "record_start_time": 1234567890,
          "record_end_time": 1234569890,
          "record_size": 123456789
        }
      ]
    }
  ]
}
```

---

### 2. Get Recording Address

**Endpoint:** `GET /v1/addresses`

**Description:** Get playback, download, and audio-only addresses for a recording. Returns URLs that can be used to view or download the recording.

**Function:** `get_recording_address()`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `meeting_record_id` | string | Yes | Meeting recording ID |
| `operator_id` | string | Yes | Operator user ID or open ID |
| `operator_id_type` | int | Yes | ID type: `1` = user_id, `2` = open_id |
| `page` | int | No | Page number (default: 1) |
| `page_size` | int | No | Records per page (default: 20, max: 50) |

**Example:**

```python
from api import get_recording_address

result = get_recording_address(
    meeting_record_id="rec_abc123",
    operator_id="user123",
    operator_id_type=1
)

print(f"View online: {result['record_files'][0]['view_address']}")
print(f"Download: {result['record_files'][0]['download_address']}")
print(f"Audio only: {result['record_files'][0]['audio_address']}")
```

**Response Structure:**

```json
{
  "meeting_id": "1234567890",
  "meeting_code": "123456789",
  "subject": "Weekly Team Meeting",
  "total_count": 1,
  "record_files": [
    {
      "record_file_id": "rec_abc123",
      "view_address": "https://meeting.tencent.com/v1/view/...",
      "download_address": "https://meeting.tencent.com/v1/download/...",
      "audio_address": "https://meeting.tencent.com/v1/audio/...",
      "record_start_time": 1234567890,
      "record_end_time": 1234569890,
      "record_size": 123456789
    }
  ]
}
```

---

### 3. Delete Recording

**Endpoint:** `DELETE /v1/records/{recordFileId}`

**Description:** Delete a specific recording file. This action is irreversible.

**Function:** `delete_recording()`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `record_file_id` | string | Yes | Recording file ID to delete |
| `operator_id` | string | Yes | Operator user ID or open ID |
| `operator_id_type` | int | Yes | ID type: `1` = user_id, `2` = open_id |
| `meeting_id` | string | Yes | Meeting ID |

**Example:**

```python
from api import delete_recording

result = delete_recording(
    record_file_id="rec_abc123",
    operator_id="user123",
    operator_id_type=1,
    meeting_id="1234567890"
)

print(f"Recording deleted successfully: {result}")
```

**Response:**

```json
{
  "code": 0,
  "message": "success"
}
```

---

### 4. Update Sharing Settings

**Endpoint:** `PUT /v1/records/settings`

**Description:** Update recording sharing configuration including enable/disable sharing, authentication mode, password protection, and expiration time.

**Function:** `update_sharing_settings()`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `meeting_record_id` | string | Yes | Meeting recording ID |
| `sharing_config` | dict | Yes | Sharing configuration object (see below) |
| `operator_id` | string | No | Operator user ID or open ID |
| `operator_id_type` | int | No | ID type: `1` = user_id, `2` = open_id |

**Sharing Config Structure:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `enable_sharing` | bool | Yes | Enable/disable sharing |
| `sharing_auth_mode` | int | No | Auth mode: `0` = password required, `1` = no password, `2` = enterprise only |
| `sharing_password` | string | No | Password (required if auth_mode = 0) |
| `sharing_expire` | int | No | Expiration time (Unix timestamp) |

**Example:**

```python
from api import update_sharing_settings
import time

# Enable sharing with password protection, expires in 7 days
expire_time = int(time.time()) + (7 * 24 * 60 * 60)

sharing_config = {
    "enable_sharing": True,
    "sharing_auth_mode": 0,  # Password required
    "sharing_password": "meeting2024",
    "sharing_expire": expire_time
}

result = update_sharing_settings(
    meeting_record_id="rec_abc123",
    sharing_config=sharing_config,
    operator_id="user123",
    operator_id_type=1
)

print(f"Sharing settings updated: {result}")
```

**Example - Disable Sharing:**

```python
sharing_config = {
    "enable_sharing": False
}

result = update_sharing_settings(
    meeting_record_id="rec_abc123",
    sharing_config=sharing_config
)
```

**Example - Enterprise Only:**

```python
sharing_config = {
    "enable_sharing": True,
    "sharing_auth_mode": 2  # Enterprise members only
}

result = update_sharing_settings(
    meeting_record_id="rec_abc123",
    sharing_config=sharing_config
)
```

**Response:**

```json
{
  "code": 0,
  "message": "success",
  "sharing_url": "https://meeting.tencent.com/share/..."
}
```

---

### 5. Get Smart Summary

**Endpoint:** `GET /v1/records/{meetingRecordId}/summary`

**Description:** Retrieve AI-generated smart meeting summary including key points, action items, and meeting minutes.

**Function:** `get_smart_summary()`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `meeting_record_id` | string | Yes | Meeting recording ID |
| `operator_id` | string | Yes | Operator user ID or open ID |
| `operator_id_type` | int | Yes | ID type: `1` = user_id, `2` = open_id |

**Example:**

```python
from api import get_smart_summary

result = get_smart_summary(
    meeting_record_id="rec_abc123",
    operator_id="user123",
    operator_id_type=1
)

print("Meeting Summary:")
print(result['summary']['overview'])
print("\nKey Points:")
for point in result['summary']['key_points']:
    print(f"- {point}")
print("\nAction Items:")
for item in result['summary']['action_items']:
    print(f"- {item['description']} (Owner: {item['owner']})")
```

**Response Structure:**

```json
{
  "meeting_id": "1234567890",
  "meeting_record_id": "rec_abc123",
  "subject": "Weekly Team Meeting",
  "summary": {
    "overview": "Team discussed Q1 goals and project timelines...",
    "key_points": [
      "Project A deadline moved to March 15th",
      "Marketing campaign launch scheduled for April 1st",
      "Hiring for 2 developer positions approved"
    ],
    "action_items": [
      {
        "description": "Update project timeline document",
        "owner": "user123",
        "due_date": 1234567890
      },
      {
        "description": "Schedule marketing kickoff meeting",
        "owner": "user456",
        "due_date": 1234569890
      }
    ],
    "participants": [
      {
        "user_id": "user123",
        "user_name": "John Doe"
      }
    ],
    "transcript": "Full meeting transcript...",
    "chapters": [
      {
        "title": "Q1 Goals Review",
        "start_time": 0,
        "end_time": 300
      }
    ]
  }
}
```

---

## Common Use Cases

### Use Case 1: Get All Recordings and Their Download Links

```python
from api import list_recordings, get_recording_address
import time

# Step 1: List all recordings from last 7 days
end_time = int(time.time())
start_time = end_time - (7 * 24 * 60 * 60)

recordings = list_recordings(
    operator_id="user123",
    operator_id_type=1,
    start_time=start_time,
    end_time=end_time
)

# Step 2: Get download links for each recording
for meeting in recordings['record_meetings']:
    for record_file in meeting['record_files']:
        addresses = get_recording_address(
            meeting_record_id=record_file['record_file_id'],
            operator_id="user123",
            operator_id_type=1
        )

        print(f"\nMeeting: {meeting['subject']}")
        print(f"Download: {addresses['record_files'][0]['download_address']}")
```

### Use Case 2: Share Recording with Password Protection

```python
from api import list_recordings, update_sharing_settings
import time

# Find a specific meeting by code
recordings = list_recordings(
    operator_id="user123",
    operator_id_type=1,
    meeting_code="123456789",
    start_time=int(time.time()) - (30 * 24 * 60 * 60),
    end_time=int(time.time())
)

if recordings['record_meetings']:
    meeting = recordings['record_meetings'][0]
    record_file_id = meeting['record_files'][0]['record_file_id']

    # Enable sharing with password
    sharing_config = {
        "enable_sharing": True,
        "sharing_auth_mode": 0,
        "sharing_password": "secure123",
        "sharing_expire": int(time.time()) + (3 * 24 * 60 * 60)  # 3 days
    }

    result = update_sharing_settings(
        meeting_record_id=record_file_id,
        sharing_config=sharing_config,
        operator_id="user123",
        operator_id_type=1
    )

    print(f"Share URL: {result['sharing_url']}")
    print(f"Password: secure123")
```

### Use Case 3: Generate Meeting Report with AI Summary

```python
from api import list_recordings, get_smart_summary

# Get recordings from a specific meeting
recordings = list_recordings(
    operator_id="user123",
    operator_id_type=1,
    meeting_id="1234567890",
    start_time=int(time.time()) - (7 * 24 * 60 * 60),
    end_time=int(time.time())
)

if recordings['record_meetings']:
    record_file_id = recordings['record_meetings'][0]['record_files'][0]['record_file_id']

    # Get AI summary
    summary = get_smart_summary(
        meeting_record_id=record_file_id,
        operator_id="user123",
        operator_id_type=1
    )

    # Generate report
    print(f"# Meeting Report: {summary['subject']}\n")
    print(f"## Overview\n{summary['summary']['overview']}\n")
    print("## Key Points")
    for point in summary['summary']['key_points']:
        print(f"- {point}")
    print("\n## Action Items")
    for item in summary['summary']['action_items']:
        print(f"- [ ] {item['description']} (@{item['owner']})")
```

### Use Case 4: Cleanup Old Recordings

```python
from api import list_recordings, delete_recording
import time

# Find recordings older than 90 days
end_time = int(time.time()) - (90 * 24 * 60 * 60)
start_time = end_time - (365 * 24 * 60 * 60)  # Up to 1 year ago

recordings = list_recordings(
    operator_id="user123",
    operator_id_type=1,
    start_time=start_time,
    end_time=end_time
)

# Delete old recordings
for meeting in recordings['record_meetings']:
    for record_file in meeting['record_files']:
        print(f"Deleting: {meeting['subject']} ({record_file['record_file_id']})")
        delete_recording(
            record_file_id=record_file['record_file_id'],
            operator_id="user123",
            operator_id_type=1,
            meeting_id=meeting['meeting_id']
        )
```

---

## Error Handling

All API functions may raise exceptions. Implement proper error handling:

```python
from api import list_recordings

try:
    result = list_recordings(
        operator_id="user123",
        operator_id_type=1,
        start_time=1234567890,
        end_time=1234569890
    )
except Exception as e:
    print(f"Error: {e}")
```

Common error codes:

- `401`: Authentication failed (invalid AK/SK)
- `403`: Permission denied
- `404`: Recording not found
- `429`: Rate limit exceeded
- `500`: Internal server error

---

## Notes

1. **Time Format**: All timestamps are Unix timestamps in **seconds** (not milliseconds)
2. **Pagination**: Maximum page_size is 50. Use pagination for large result sets
3. **ID Types**: Always specify the correct `operator_id_type` (1 for user_id, 2 for open_id)
4. **Recording Availability**: Recordings may take a few minutes to become available after a meeting ends
5. **Sharing URLs**: Sharing URLs expire based on the `sharing_expire` setting
6. **Smart Summary**: AI summaries may take several minutes to generate after a meeting ends
7. **Rate Limits**: Observe API rate limits to avoid throttling
8. **Authentication**: All functions automatically use the credentials configured in the `tencent-meeting-auth` skill
