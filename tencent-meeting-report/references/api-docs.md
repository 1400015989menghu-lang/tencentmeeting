# Tencent Meeting Reports API Documentation

This document provides detailed information about the Tencent Meeting Reports APIs for querying meeting data, participant details, and attendance records.

## Table of Contents

1. [Get Participant Details](#get-participant-details)
2. [Get User Meeting List](#get-user-meeting-list)
3. [Get Ended Meetings](#get-ended-meetings)
4. [Get Real-time Participants](#get-real-time-participants)
5. [Get Waiting Room Participants](#get-waiting-room-participants)

---

## Get Participant Details

Retrieve detailed participant information for a specific meeting, including join/leave times.

### Endpoint
```
GET /v1/meetings/{meetingId}/participants
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | The unique meeting ID (path parameter) |
| userid | string | Yes | User ID making the request (query parameter) |
| instanceid | integer | No | Instance ID (default: 1) |

### Request Example
```python
from api import get_participant_details

result = get_participant_details(
    meeting_id="1234567890",
    userid="your_userid",
    instanceid=1
)
```

### Response Structure
```json
{
  "meeting_id": "1234567890",
  "meeting_code": "123456789",
  "subject": "Weekly Team Meeting",
  "participants": [
    {
      "userid": "user123",
      "user_name": "John Doe",
      "join_time": "2026-03-10 10:00:00",
      "left_time": "2026-03-10 11:00:00",
      "device": "PC"
    },
    {
      "userid": "user456",
      "user_name": "Jane Smith",
      "join_time": "2026-03-10 10:05:00",
      "left_time": "2026-03-10 11:00:00",
      "device": "Mobile"
    }
  ],
  "total_count": 10,
  "has_remaining": false
}
```

### Response Fields

- **meeting_id**: The unique meeting identifier
- **meeting_code**: The meeting access code
- **subject**: Meeting title/subject
- **participants**: Array of participant objects
  - **userid**: Participant's user ID
  - **user_name**: Participant's display name
  - **join_time**: When the participant joined (format: YYYY-MM-DD HH:MM:SS)
  - **left_time**: When the participant left (format: YYYY-MM-DD HH:MM:SS)
  - **device**: Device type used (PC, Mobile, etc.)
- **total_count**: Total number of participants
- **has_remaining**: Whether there are more participants to fetch

### Use Cases

- Generate attendance reports
- Track participant engagement
- Verify meeting attendance
- Export participant join/leave history

---

## Get User Meeting List

Retrieve a list of meetings for a specific user with optional time filtering.

### Endpoint
```
GET /v1/meetings
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| userid | string | Yes | User ID to query |
| instanceid | integer | No | Instance ID (default: 1) |
| start_time | string | No | Start time filter (format: "YYYY-MM-DD HH:MM:SS") |
| end_time | string | No | End time filter (format: "YYYY-MM-DD HH:MM:SS") |
| page_size | integer | No | Number of records per page (default: 20) |
| page | integer | No | Page number (default: 1) |

### Request Example
```python
from api import get_user_meeting_list

result = get_user_meeting_list(
    userid="your_userid",
    instanceid=1,
    start_time="2026-03-01 00:00:00",
    end_time="2026-03-10 23:59:59",
    page_size=20,
    page=1
)
```

### Response Structure
```json
{
  "meeting_list": [
    {
      "meeting_id": "1234567890",
      "meeting_code": "123456789",
      "subject": "Project Review",
      "start_time": "2026-03-10 14:00:00",
      "end_time": "2026-03-10 15:00:00",
      "status": "MEETING_STATE_ENDED"
    },
    {
      "meeting_id": "0987654321",
      "meeting_code": "987654321",
      "subject": "Daily Standup",
      "start_time": "2026-03-10 09:00:00",
      "end_time": "2026-03-10 09:15:00",
      "status": "MEETING_STATE_ENDED"
    }
  ],
  "total_count": 50,
  "current_page": 1,
  "current_size": 20
}
```

### Response Fields

- **meeting_list**: Array of meeting objects
  - **meeting_id**: Unique meeting identifier
  - **meeting_code**: Meeting access code
  - **subject**: Meeting title
  - **start_time**: Scheduled start time
  - **end_time**: Scheduled end time
  - **status**: Meeting status (e.g., MEETING_STATE_ENDED, MEETING_STATE_STARTED)
- **total_count**: Total number of meetings matching the criteria
- **current_page**: Current page number
- **current_size**: Number of meetings returned in this response

### Use Cases

- View user's meeting history
- Filter meetings by date range
- Export meeting schedules
- Track meeting participation

---

## Get Ended Meetings

Retrieve historical data for meetings that have concluded.

### Endpoint
```
GET /v1/history/meetings
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| userid | string | Yes | User ID to query |
| instanceid | integer | No | Instance ID (default: 1) |
| start_time | string | No | Start time filter (format: "YYYY-MM-DD HH:MM:SS") |
| end_time | string | No | End time filter (format: "YYYY-MM-DD HH:MM:SS") |
| page_size | integer | No | Number of records per page (default: 20) |
| page | integer | No | Page number (default: 1) |

### Request Example
```python
from api import get_ended_meetings

result = get_ended_meetings(
    userid="your_userid",
    instanceid=1,
    start_time="2026-03-01 00:00:00",
    end_time="2026-03-10 23:59:59",
    page_size=10,
    page=1
)
```

### Response Structure
```json
{
  "meeting_list": [
    {
      "meeting_id": "1234567890",
      "meeting_code": "123456789",
      "subject": "Q1 Planning",
      "start_time": "2026-03-01 10:00:00",
      "end_time": "2026-03-01 11:30:00",
      "participants_count": 15
    },
    {
      "meeting_id": "0987654321",
      "meeting_code": "987654321",
      "subject": "Team Retrospective",
      "start_time": "2026-03-05 15:00:00",
      "end_time": "2026-03-05 16:00:00",
      "participants_count": 8
    }
  ],
  "total_count": 100,
  "current_page": 1,
  "current_size": 20
}
```

### Response Fields

- **meeting_list**: Array of ended meeting objects
  - **meeting_id**: Unique meeting identifier
  - **meeting_code**: Meeting access code
  - **subject**: Meeting title
  - **start_time**: Actual start time
  - **end_time**: Actual end time
  - **participants_count**: Total number of participants who attended
- **total_count**: Total number of ended meetings
- **current_page**: Current page number
- **current_size**: Number of meetings returned

### Use Cases

- Generate historical reports
- Analyze meeting patterns over time
- Track attendance trends
- Archive completed meetings

---

## Get Real-time Participants

Retrieve the list of participants currently active in an ongoing meeting.

### Endpoint
```
GET /v1/meetings/{meetingId}/realtime/participants
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | The unique meeting ID (path parameter) |
| userid | string | Yes | User ID making the request (query parameter) |
| instanceid | integer | No | Instance ID (default: 1) |

### Request Example
```python
from api import get_realtime_participants

result = get_realtime_participants(
    meeting_id="1234567890",
    userid="your_userid",
    instanceid=1
)
```

### Response Structure
```json
{
  "meeting_id": "1234567890",
  "meeting_code": "123456789",
  "participants": [
    {
      "userid": "user123",
      "user_name": "John Doe",
      "join_time": "2026-03-10 14:30:00",
      "device": "PC",
      "audio_state": "on",
      "video_state": "on"
    },
    {
      "userid": "user456",
      "user_name": "Jane Smith",
      "join_time": "2026-03-10 14:32:00",
      "device": "Mobile",
      "audio_state": "on",
      "video_state": "off"
    }
  ],
  "total_count": 8
}
```

### Response Fields

- **meeting_id**: The unique meeting identifier
- **meeting_code**: The meeting access code
- **participants**: Array of current participant objects
  - **userid**: Participant's user ID
  - **user_name**: Participant's display name
  - **join_time**: When the participant joined
  - **device**: Device type (PC, Mobile, etc.)
  - **audio_state**: Audio status (on/off)
  - **video_state**: Video status (on/off)
- **total_count**: Current number of active participants

### Use Cases

- Monitor meeting attendance in real-time
- Check who is currently in the meeting
- Display live participant list
- Track audio/video usage

---

## Get Waiting Room Participants

Retrieve the list of participants waiting to join the meeting.

### Endpoint
```
GET /v1/meetings/{meetingId}/waiting-room-participants
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | The unique meeting ID (path parameter) |
| userid | string | Yes | User ID making the request (query parameter) |
| instanceid | integer | No | Instance ID (default: 1) |

### Request Example
```python
from api import get_waiting_room_participants

result = get_waiting_room_participants(
    meeting_id="1234567890",
    userid="your_userid",
    instanceid=1
)
```

### Response Structure
```json
{
  "meeting_id": "1234567890",
  "waiting_room_participants": [
    {
      "userid": "user789",
      "user_name": "Bob Wilson",
      "join_time": "2026-03-10 14:35:00",
      "device": "PC"
    },
    {
      "userid": "user101",
      "user_name": "Alice Chen",
      "join_time": "2026-03-10 14:36:00",
      "device": "Mobile"
    }
  ],
  "total_count": 2
}
```

### Response Fields

- **meeting_id**: The unique meeting identifier
- **waiting_room_participants**: Array of waiting participant objects
  - **userid**: Participant's user ID
  - **user_name**: Participant's display name
  - **join_time**: When the participant entered the waiting room
  - **device**: Device type (PC, Mobile, etc.)
- **total_count**: Number of participants in the waiting room

### Use Cases

- Manage waiting room admission
- Monitor who is waiting to join
- Automate participant admission
- Track waiting times

---

## Authentication

All API calls require proper authentication using the Tencent Meeting API credentials. The `TencentMeetingClient` from the `tencent-meeting-auth` skill automatically handles authentication using TC3-HMAC-SHA256 signature method.

### Prerequisites

1. Configure your API credentials (SecretId and SecretKey)
2. Ensure the `tencent-meeting-auth` skill is properly set up
3. Import and use the client from `api.py`

### Error Handling

All API functions will raise exceptions if:
- Authentication fails
- Invalid parameters are provided
- Network errors occur
- API rate limits are exceeded

It's recommended to wrap API calls in try-except blocks:

```python
try:
    result = get_participant_details("1234567890", "your_userid")
    print("Success:", result)
except Exception as e:
    print("Error:", str(e))
```

---

## Common Patterns

### Generate Attendance Report

```python
# Get meeting participants
participants = get_participant_details("1234567890", "your_userid")

# Process attendance data
for participant in participants["participants"]:
    print(f"{participant['user_name']}: {participant['join_time']} - {participant['left_time']}")
```

### Find Recent Meetings

```python
# Get meetings from the last 7 days
import datetime

end_time = datetime.datetime.now()
start_time = end_time - datetime.timedelta(days=7)

meetings = get_user_meeting_list(
    userid="your_userid",
    start_time=start_time.strftime("%Y-%m-%d %H:%M:%S"),
    end_time=end_time.strftime("%Y-%m-%d %H:%M:%S")
)

print(f"Found {meetings['total_count']} meetings")
```

### Monitor Active Meeting

```python
# Get current participants
current = get_realtime_participants("1234567890", "your_userid")
print(f"Currently {current['total_count']} participants in the meeting")

# Check waiting room
waiting = get_waiting_room_participants("1234567890", "your_userid")
print(f"{waiting['total_count']} participants waiting to join")
```

---

## Rate Limits

Please be aware of Tencent Meeting API rate limits:
- Consult the official Tencent Meeting API documentation for current rate limits
- Implement appropriate retry logic with exponential backoff
- Cache responses when possible to reduce API calls

---

## Additional Resources

- [Tencent Meeting API Official Documentation](https://cloud.tencent.com/document/product/1095)
- [tencent-meeting-auth Skill](../tencent-meeting-auth/SKILL.md) - Authentication setup
- [Python Client Implementation](../tencent-meeting-auth/scripts/client.py)
