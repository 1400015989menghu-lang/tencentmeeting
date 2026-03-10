---
name: tencent-meeting-meeting
description: Tencent Meeting pre-meeting management - create, modify, cancel, and query meetings. Manage participants, registration, layouts, backgrounds, and documents. Use when users want to schedule meetings, modify meeting details, invite participants, or check meeting information. Triggers on "create meeting", "schedule meeting", "cancel meeting", "modify meeting", "query meeting", "meeting participants", "meeting registration".
---

# Tencent Meeting Pre-Meeting Management

## Overview

This skill provides comprehensive pre-meeting management capabilities for Tencent Meeting, including creating scheduled and quick meetings, modifying meeting details, canceling meetings, and querying meeting information. It wraps the Tencent Meeting REST API with Python functions that handle authentication automatically.

**Use this skill when you need to:**
- Schedule new meetings (scheduled or quick meetings)
- Modify existing meeting details (time, participants, settings)
- Cancel meetings with reason codes
- Query meeting details by ID or meeting code
- List all meetings for a specific user
- Manage meeting participants, passwords, and settings
- Configure meeting options like auto-mute, waiting rooms, and live streaming

## Quick Start

### Prerequisites

Ensure environment variables are set (handled by the `tencent-meeting-auth` skill):
```bash
export TENCENT_MEETING_APP_ID="your_app_id"
export TENCENT_MEETING_SDK_ID="your_sdk_id"
export TENCENT_MEETING_SECRET_ID="your_secret_id"
export TENCENT_MEETING_SECRET_KEY="your_secret_key"
```

### Basic Usage

```python
# Import the API functions
import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-meeting/scripts")
from api import create_meeting, cancel_meeting, modify_meeting, query_meeting_by_id

# Create a scheduled meeting
response = create_meeting(
    userid="user123",
    instanceid=1,  # 1=PC, 2=Mac, 3=Android, 4=iOS, 5=Web
    subject="Weekly Team Standup",
    type=0,  # 0=scheduled, 1=quick meeting
    start_time="2026-03-15 10:00:00",
    end_time="2026-03-15 11:00:00",
    password="123456"
)

meeting_id = response['meeting_info_list'][0]['meeting_id']
meeting_code = response['meeting_info_list'][0]['meeting_code']
print(f"Meeting created! Code: {meeting_code}")
```

## Core Functions

### 1. Create Meeting

Creates a new scheduled or quick meeting with full configuration options.

```python
from api import create_meeting

# Scheduled meeting with advanced settings
response = create_meeting(
    userid="user123",
    instanceid=1,
    subject="Q1 Planning Session",
    type=0,  # scheduled meeting
    start_time="2026-03-20 14:00:00",
    end_time="2026-03-20 16:00:00",
    password="654321",
    hosts=[
        {"userid": "user123", "nick_name": "John Doe"}
    ],
    invitees=[
        {"userid": "user456", "nick_name": "Jane Smith"},
        {"userid": "user789", "nick_name": "Bob Johnson"}
    ],
    settings={
        "mute_enable_join": True,           # Auto-mute on join
        "allow_unmute_self": True,          # Allow self-unmute
        "allow_in_before_host": True,       # Join before host
        "auto_in_waiting_room": False,      # Skip waiting room
        "auto_record_type": "cloud",        # Cloud recording
        "allow_screen_shared_watermark": True
    },
    enable_live=True,
    live_config={
        "live_subject": "Q1 Planning Live Stream",
        "enable_live_im": True,
        "enable_live_replay": True
    }
)

# Quick meeting (starts immediately)
quick_meeting = create_meeting(
    userid="user123",
    instanceid=1,
    subject="Emergency Discussion",
    type=1,  # quick meeting
    start_time="2026-03-10 10:00:00",
    end_time="2026-03-10 10:30:00"
)
```

**Parameters:**
- **Required**: `userid`, `instanceid`, `subject`, `type`, `start_time`, `end_time`
- **Optional**: `hosts`, `invitees` (max 300), `password` (4-6 digits), `meeting_type`, `settings`, `enable_live`, `live_config`

**Meeting Types:**
- `type=0`: Scheduled meeting (starts at specified time)
- `type=1`: Quick meeting (starts immediately)

**Instance Types:**
- `1`: PC, `2`: Mac, `3`: Android, `4`: iOS, `5`: Web, `6`: iPad, `7`: Android Pad, `8`: Mini Program

---

### 2. Modify Meeting

Updates an existing meeting's details. Only include parameters you want to change.

```python
from api import modify_meeting

# Change meeting time
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    start_time="2026-03-20 15:00:00",  # New start time
    end_time="2026-03-20 17:00:00"     # New end time
)

# Update subject and add participants
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    subject="Q1 Planning Session - Updated",
    invitees=[
        {"userid": "user456"},
        {"userid": "user789"},
        {"userid": "user999"}  # New participant
    ]
)

# Change password
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    password="999888"  # New 6-digit password
)

# Remove password
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    password=""  # Empty string removes password
)

# Update meeting settings
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    settings={
        "mute_enable_join": False,
        "allow_in_before_host": False
    }
)
```

**Parameters:**
- **Required**: `meetingId`, `userid`, `instanceid`
- **Optional**: Any fields from create_meeting that you want to update

**Important Notes:**
- Only provide parameters you want to change
- Cannot modify meetings that have already started
- Time changes must not conflict with other meetings

---

### 3. Cancel Meeting

Cancels a scheduled meeting with a reason code and optional details.

```python
from api import cancel_meeting

# Cancel with reason
cancel_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    reason_code=1,  # Need to reschedule
    reason_detail="Rescheduling to accommodate more participants"
)

# Cancel recurring meeting instance
cancel_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    reason_code=2,  # Cancelled by organizer
    meeting_type=1,
    sub_meeting_id="sub_123456"
)
```

**Reason Codes:**
- `1`: Need to reschedule
- `2`: Cancelled by organizer
- `3`: Participant cannot attend
- `4`: Technical issues
- `5`: Other reasons

**Parameters:**
- **Required**: `meetingId`, `userid`, `instanceid`, `reason_code`
- **Optional**: `meeting_type`, `sub_meeting_id`, `reason_detail`

---

### 4. Query Meeting by ID

Retrieves detailed meeting information using the meeting ID.

```python
from api import query_meeting_by_id

response = query_meeting_by_id(
    meetingId="1234567890123456789",
    instanceid=1,
    operator_id="user123",
    operator_id_type=1  # 1=userid, 2=uuid, 3=ms_open_id, 4=rooms_id
)

meeting = response['meeting_info_list'][0]
print(f"Subject: {meeting['subject']}")
print(f"Code: {meeting['meeting_code']}")
print(f"Join URL: {meeting['join_url']}")
print(f"Status: {meeting['status']}")
print(f"Start: {meeting['start_time']}")
print(f"Hosts: {len(meeting['hosts'])}")
print(f"Invitees: {len(meeting['invitees'])}")
```

**Meeting Status Values:**
- `MEETING_STATE_INVALID`: Invalid state
- `MEETING_STATE_INIT`: Not started yet
- `MEETING_STATE_STARTED`: Currently in progress
- `MEETING_STATE_ENDED`: Meeting has ended
- `MEETING_STATE_CANCELLED`: Meeting was cancelled
- `MEETING_STATE_RECYCLED`: Meeting was deleted

---

### 5. Query Meeting by Code

Retrieves meeting information using the 9-digit meeting code.

```python
from api import query_meeting_by_code

response = query_meeting_by_code(
    meeting_code="123456789",
    userid="user123",
    instanceid=1,
    operator_id="user123",
    operator_id_type=1
)

meeting = response['meeting_info_list'][0]
print(f"Found meeting: {meeting['subject']}")
```

**Use Cases:**
- Looking up meeting details when only the meeting code is known
- Validating meeting codes before joining
- Checking if a meeting code is active

---

### 6. Query User Meetings

Lists all meetings associated with a specific user.

```python
from api import query_user_meetings

response = query_user_meetings(
    userid="user123",
    instanceid=1
)

print(f"Total meetings: {response['meeting_number']}")

for meeting in response['meeting_info_list']:
    print(f"- {meeting['subject']}")
    print(f"  Code: {meeting['meeting_code']}")
    print(f"  Time: {meeting['start_time']} - {meeting['end_time']}")
    print(f"  Status: {meeting['status']}")
    print()
```

**Use Cases:**
- Getting a user's meeting schedule
- Finding upcoming meetings
- Checking for time conflicts
- Generating meeting reports

---

## Common Workflows

### Workflow 1: Schedule a Team Meeting with Participants

```python
from api import create_meeting

# Step 1: Prepare participant list
team_members = [
    {"userid": "alice", "nick_name": "Alice Chen"},
    {"userid": "bob", "nick_name": "Bob Wang"},
    {"userid": "charlie", "nick_name": "Charlie Liu"}
]

# Step 2: Create meeting with settings
response = create_meeting(
    userid="manager123",
    instanceid=1,
    subject="Sprint Planning Meeting",
    type=0,
    start_time="2026-03-15 09:00:00",
    end_time="2026-03-15 10:30:00",
    password="112233",
    invitees=team_members,
    settings={
        "mute_enable_join": True,
        "allow_unmute_self": True,
        "allow_in_before_host": True,
        "auto_record_type": "cloud"
    }
)

# Step 3: Extract meeting details
meeting_code = response['meeting_info_list'][0]['meeting_code']
join_url = response['meeting_info_list'][0]['join_url']

print(f"Meeting scheduled!")
print(f"Code: {meeting_code}")
print(f"URL: {join_url}")
print(f"Password: 112233")
```

---

### Workflow 2: Reschedule a Meeting

```python
from api import query_meeting_by_id, modify_meeting

# Step 1: Get current meeting details
response = query_meeting_by_id(
    meetingId="1234567890123456789",
    instanceid=1,
    operator_id="user123",
    operator_id_type=1
)

current_meeting = response['meeting_info_list'][0]
print(f"Current time: {current_meeting['start_time']}")

# Step 2: Update to new time
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    start_time="2026-03-16 14:00:00",
    end_time="2026-03-16 15:30:00"
)

print("Meeting rescheduled to 2026-03-16 14:00:00")
```

---

### Workflow 3: Add More Participants to Meeting

```python
from api import query_meeting_by_id, modify_meeting

# Step 1: Get current invitees
response = query_meeting_by_id(
    meetingId="1234567890123456789",
    instanceid=1,
    operator_id="user123",
    operator_id_type=1
)

current_invitees = response['meeting_info_list'][0]['invitees']
print(f"Current invitees: {len(current_invitees)}")

# Step 2: Add new participants
new_invitees = current_invitees + [
    {"userid": "david", "nick_name": "David Zhang"},
    {"userid": "emma", "nick_name": "Emma Li"}
]

# Step 3: Update meeting
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123",
    instanceid=1,
    invitees=new_invitees
)

print(f"Updated invitees: {len(new_invitees)}")
```

---

### Workflow 4: Check Today's Meetings

```python
from api import query_user_meetings
from datetime import datetime

response = query_user_meetings(
    userid="user123",
    instanceid=1
)

today = datetime.now().strftime("%Y-%m-%d")
today_meetings = [
    m for m in response['meeting_info_list']
    if m['start_time'].startswith(today)
]

print(f"Today's meetings ({today}):")
for meeting in today_meetings:
    print(f"- {meeting['start_time'][11:16]} {meeting['subject']}")
    print(f"  Code: {meeting['meeting_code']}")
```

---

### Workflow 5: Create Quick Meeting for Emergency

```python
from api import create_meeting
from datetime import datetime, timedelta

# Calculate immediate start and 30-min duration
now = datetime.now()
start = now.strftime("%Y-%m-%d %H:%M:00")
end = (now + timedelta(minutes=30)).strftime("%Y-%m-%d %H:%M:00")

response = create_meeting(
    userid="user123",
    instanceid=1,
    subject="Urgent: Production Issue Discussion",
    type=1,  # Quick meeting
    start_time=start,
    end_time=end,
    invitees=[
        {"userid": "sre_team"},
        {"userid": "dev_lead"}
    ]
)

meeting_code = response['meeting_info_list'][0]['meeting_code']
print(f"Emergency meeting started! Code: {meeting_code}")
```

---

## Meeting Settings Reference

### Common Settings Options

```python
settings = {
    # Audio Controls
    "mute_enable_join": True,           # Auto-mute participants on join
    "allow_unmute_self": True,          # Allow participants to unmute
    "mute_all": False,                  # Mute all participants

    # Join Controls
    "allow_in_before_host": True,       # Allow joining before host
    "auto_in_waiting_room": False,      # Auto-place in waiting room
    "only_allow_enterprise_user_join": False,  # Restrict to enterprise

    # Audio Notifications
    "play_ivr_on_join": True,           # Play sound when someone joins
    "play_ivr_on_leave": True,          # Play sound when someone leaves

    # Recording
    "auto_record_type": "cloud",        # "none", "local", "cloud"
    "participant_join_auto_record": True,     # Start when participant joins
    "enable_host_pause_auto_record": True,    # Allow host to pause

    # Security
    "allow_screen_shared_watermark": True,    # Watermark on shared screens
}
```

### Live Streaming Configuration

```python
live_config = {
    "live_subject": "Product Launch Event",
    "live_summary": "Join us for the Q1 product launch",
    "live_password": "live2026",
    "enable_live_im": True,              # Enable live chat
    "enable_live_replay": True           # Enable replay after event
}

# Use with create or modify
create_meeting(
    ...,
    enable_live=True,
    live_config=live_config
)
```

---

## Error Handling

```python
import requests
from api import create_meeting

try:
    response = create_meeting(
        userid="user123",
        instanceid=1,
        subject="Test Meeting",
        type=0,
        start_time="2026-03-15 10:00:00",
        end_time="2026-03-15 11:00:00"
    )
    print("Meeting created successfully")

except requests.HTTPError as e:
    print(f"API Error: {e}")
    error_data = e.response.json()
    print(f"Error code: {error_data.get('error_code')}")
    print(f"Error message: {error_data.get('error_message')}")

    # Handle specific errors
    if error_data.get('error_code') == 190002:
        print("Time conflict detected. Please choose another time.")
    elif error_data.get('error_code') == 190005:
        print("Too many invitees. Maximum is 300.")

except Exception as e:
    print(f"Unexpected error: {e}")
```

---

## Limits and Best Practices

### API Limits
- **Maximum invitees**: 300 per meeting
- **Password**: Must be 4-6 digits
- **Subject length**: Maximum 200 characters
- **Meeting duration**: 15 minutes to 24 hours
- **API rate limit**: 100 requests per minute per AppId

### Best Practices

1. **Time Validation**: Always validate meeting times are in the future and don't conflict
2. **Participant Management**: Check participant count before adding (max 300)
3. **Password Security**: Use 6-digit passwords for important meetings
4. **Settings Optimization**: Only configure settings you need
5. **Error Handling**: Always wrap API calls in try-except blocks
6. **Status Checks**: Verify meeting status before modification or cancellation
7. **Time Format**: Use "YYYY-MM-DD HH:MM:SS" format, Beijing Time (UTC+8)
8. **Quick Meetings**: Use type=1 for immediate meetings, type=0 for scheduled

---

## Resources

### Scripts
- **`scripts/api.py`**: Main API wrapper with all meeting management functions

### References
- **`references/api-docs.md`**: Comprehensive API documentation with all endpoints, parameters, response formats, and error codes

---

## Dependencies

This skill requires the `tencent-meeting-auth` skill for authentication:
- Automatically imports `TencentMeetingClient` from the auth skill
- Environment variables are loaded and validated by the client
- Request signing (TC3-HMAC-SHA256) is handled automatically

---

## Quick Reference Card

| Task | Function | Key Parameters |
|------|----------|----------------|
| Create meeting | `create_meeting()` | userid, instanceid, subject, type, start_time, end_time |
| Modify meeting | `modify_meeting()` | meetingId, userid, instanceid, [fields to update] |
| Cancel meeting | `cancel_meeting()` | meetingId, userid, instanceid, reason_code |
| Query by ID | `query_meeting_by_id()` | meetingId, instanceid, operator_id, operator_id_type |
| Query by code | `query_meeting_by_code()` | meeting_code, userid, instanceid, operator_id, operator_id_type |
| List user meetings | `query_user_meetings()` | userid, instanceid |

---

## Examples for Common Use Cases

### "Schedule a meeting for tomorrow at 2pm"
```python
from api import create_meeting
response = create_meeting(
    userid="user123", instanceid=1,
    subject="Team Sync", type=0,
    start_time="2026-03-11 14:00:00",
    end_time="2026-03-11 15:00:00"
)
```

### "Cancel my 10am meeting"
```python
from api import query_user_meetings, cancel_meeting
# First find the meeting
meetings = query_user_meetings(userid="user123", instanceid=1)
meeting_10am = [m for m in meetings['meeting_info_list']
                if "10:00:00" in m['start_time']][0]
# Cancel it
cancel_meeting(
    meetingId=meeting_10am['meeting_id'],
    userid="user123", instanceid=1, reason_code=2
)
```

### "Add password to meeting"
```python
from api import modify_meeting
modify_meeting(
    meetingId="1234567890123456789",
    userid="user123", instanceid=1,
    password="123456"
)
```

### "What meetings do I have today?"
```python
from api import query_user_meetings
response = query_user_meetings(userid="user123", instanceid=1)
for m in response['meeting_info_list']:
    print(f"{m['start_time']}: {m['subject']}")
```
