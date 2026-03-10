---
name: tencent-meeting-control
description: Tencent Meeting in-meeting controls - set co-hosts, mute/remove participants, manage live streaming, real-time transcription, check-in/attendance, and voting/polls. Use during active meetings to control participants, enable transcription, manage live broadcasts, or run polls. Triggers on "mute", "co-host", "remove participant", "transcription", "live stream", "check-in", "poll", "vote", "meeting control".
---

# Tencent Meeting Control

## Overview

Control active Tencent meetings with comprehensive participant management, real-time transcription, live streaming, attendance tracking, and voting capabilities. This skill provides in-meeting control APIs for hosts and co-hosts to manage meeting dynamics in real-time.

## Quick Start

All examples use the Python API wrapper from `/home/node/.claude/skills/tencent-meeting-control/scripts/api.py`.

### Meeting Control

#### Set Co-host Privileges

```python
from scripts.api import set_co_host

# Set user as co-host
response = set_co_host(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,  # 1=userid, 4=open_id
    instanceid=1,
    user_id="user_456",
    user_instanceid=1,
    action=1  # 1=set, 2=revoke
)

# Revoke co-host privileges
response = set_co_host(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    user_id="user_456",
    user_instanceid=1,
    action=2  # 2=revoke
)
```

#### Mute Participant

```python
from scripts.api import mute_user

# Mute a specific user
response = mute_user(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    user_id="noisy_user_789",
    user_instanceid=1,
    mute=True
)

# Unmute a user
response = mute_user(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    user_id="user_789",
    user_instanceid=1,
    mute=False
)
```

#### Mute All Participants

```python
from scripts.api import mute_all

# Mute everyone, allow self-unmute
response = mute_all(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    mute=True,
    allow_unmute_self=True
)

# Mute everyone, prevent self-unmute
response = mute_all(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    mute=True,
    allow_unmute_self=False
)
```

#### Remove Participant

```python
from scripts.api import remove_user

# Remove a user from the meeting
response = remove_user(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    instanceid=1,
    user_id="disruptive_user_999",
    user_instanceid=1
)
```

### Real-time Transcription

#### Start/Stop AI Transcription

```python
from scripts.api import start_transcription, stop_transcription

# Start real-time transcription
response = start_transcription(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)

# Stop transcription
response = stop_transcription(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)
```

### Live Streaming

#### Configure and Get Live URLs

```python
from scripts.api import update_live_config, get_live_urls

# Configure live streaming
live_config = {
    "enable_live_im": True,  # Enable live chat
    "enable_live_replay": True,  # Enable replay
    "live_subject": "Q4 All-Hands Meeting",
    "live_summary": "Quarterly review and announcements",
    "live_password": "secure123"  # Optional password
}

response = update_live_config(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    live_config=live_config
)

# Get live streaming URLs
response = get_live_urls(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)

# Response includes web and RTMP URLs
for url_info in response.get('live_urls', []):
    print(f"{url_info['live_type']}: {url_info['live_url']}")
```

### Check-in / Attendance

#### Manage Meeting Attendance

```python
from scripts.api import start_check_in, stop_check_in, get_check_in_list

# Start check-in (5 minutes duration)
response = start_check_in(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    duration=300  # seconds
)

# Get check-in status
response = get_check_in_list(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)

print(f"Attendance: {response['checked_in_count']}/{response['total_count']}")
for participant in response['participants']:
    status = participant['status']
    name = participant['username']
    print(f"{name}: {status}")

# Stop check-in early
response = stop_check_in(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)
```

### Voting / Polls

#### Create and Manage Polls

```python
from scripts.api import create_vote, get_vote_list

# Create a poll
response = create_vote(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1,
    poll_topic="What time should we meet next week?",
    poll_options=[
        "Monday 9:00 AM",
        "Tuesday 2:00 PM",
        "Wednesday 4:00 PM",
        "Thursday 10:00 AM"
    ],
    is_anonymous=False
)

poll_id = response['poll_id']
print(f"Poll created: {poll_id}")

# Get poll results
response = get_vote_list(
    meeting_id="1234567890",
    operator_id="host_user_123",
    operator_id_type=1
)

for poll in response['polls']:
    print(f"\nPoll: {poll['poll_topic']}")
    print(f"Status: {poll['status']}")
    print(f"Total votes: {poll['total_votes']}")

    for option in poll['poll_options']:
        print(f"  {option['option_text']}: {option['vote_count']} votes")
```

## Common Workflows

### Opening Presentation Workflow

```python
from scripts.api import mute_all, start_transcription, update_live_config

meeting_id = "1234567890"
operator_id = "host_user_123"
operator_id_type = 1
instanceid = 1

# 1. Mute all participants (allow self-unmute for Q&A later)
mute_all(meeting_id, operator_id, operator_id_type, instanceid,
         mute=True, allow_unmute_self=True)

# 2. Start transcription for accessibility
start_transcription(meeting_id, operator_id, operator_id_type)

# 3. Configure live streaming for remote attendees
live_config = {
    "enable_live_im": True,
    "enable_live_replay": True,
    "live_subject": "Company Announcement",
    "live_summary": "Important updates from leadership"
}
update_live_config(meeting_id, operator_id, operator_id_type, live_config)
```

### Training Session Workflow

```python
from scripts.api import start_check_in, set_co_host, create_vote

meeting_id = "1234567890"
operator_id = "trainer_123"
operator_id_type = 1
instanceid = 1

# 1. Start attendance check-in (10 minutes)
start_check_in(meeting_id, operator_id, operator_id_type, duration=600)

# 2. Promote teaching assistant to co-host
set_co_host(meeting_id, operator_id, operator_id_type, instanceid,
            user_id="assistant_456", user_instanceid=1, action=1)

# 3. Create comprehension check poll
create_vote(
    meeting_id, operator_id, operator_id_type,
    poll_topic="Rate your understanding of today's topic",
    poll_options=["Fully understand", "Mostly clear", "Need review", "Confused"],
    is_anonymous=True
)
```

### Large Webinar Workflow

```python
from scripts.api import (mute_all, remove_user, get_live_urls,
                         start_transcription, create_vote)

meeting_id = "1234567890"
operator_id = "moderator_123"
operator_id_type = 1
instanceid = 1

# 1. Lock down audio (no self-unmute for webinar)
mute_all(meeting_id, operator_id, operator_id_type, instanceid,
         mute=True, allow_unmute_self=False)

# 2. Enable transcription for accessibility
start_transcription(meeting_id, operator_id, operator_id_type)

# 3. Get streaming URLs for marketing page
urls = get_live_urls(meeting_id, operator_id, operator_id_type)

# 4. Remove disruptive participant if needed
# remove_user(meeting_id, operator_id, operator_id_type, instanceid,
#             user_id="spammer_999", user_instanceid=1)

# 5. Run audience engagement poll
create_vote(
    meeting_id, operator_id, operator_id_type,
    poll_topic="Which product feature interests you most?",
    poll_options=["Feature A", "Feature B", "Feature C", "All of them"],
    is_anonymous=False
)
```

## Parameter Reference

### Operator ID Type

- `1`: userid (Tencent Meeting user ID)
- `4`: open_id (Open platform ID)

### Instance ID

Enterprise instance identifier. Contact your Tencent Meeting administrator for your organization's instance ID.

### Co-host Actions

- `1`: Set as co-host
- `2`: Revoke co-host privileges

### Common Scenarios

| Scenario | APIs Needed |
|----------|------------|
| Moderate disruption | `mute_user`, `remove_user` |
| Delegate control | `set_co_host` |
| Record meeting content | `start_transcription` |
| Broadcast to external audience | `update_live_config`, `get_live_urls` |
| Track attendance | `start_check_in`, `get_check_in_list` |
| Gather feedback | `create_vote`, `get_vote_list` |
| Start presentation | `mute_all` (with `allow_unmute_self=True`) |
| Strict webinar control | `mute_all` (with `allow_unmute_self=False`) |

## API Details

For complete API specifications, see `/home/node/.claude/skills/tencent-meeting-control/references/api-docs.md`.

## Prerequisites

This skill requires the `tencent-meeting-auth` skill for API authentication. All functions automatically import and use `TencentMeetingClient` for authenticated requests.

## Notes

- Only meeting hosts and co-hosts can perform control operations
- Some operations may be restricted based on enterprise settings
- Rate limits apply to all API calls
- Check-in duration is specified in seconds
- Poll options must be an array of strings
- Live streaming configuration is optional but recommended for large meetings
- Transcription availability depends on meeting plan and language support
