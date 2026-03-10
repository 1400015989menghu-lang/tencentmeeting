---
name: tencent-meeting-report
description: Tencent Meeting reports and analytics - query participant details, attendance records, user meeting history, real-time member lists, and waiting room status. Use when users want attendance reports, participant lists, meeting history, or real-time meeting status. Triggers on "attendance", "participant list", "meeting history", "who attended", "meeting report", "real-time members", "waiting room".
---

# Tencent Meeting Report

## Overview

This skill provides comprehensive reporting and analytics capabilities for Tencent Meeting. Query participant details, generate attendance reports, track meeting history, monitor real-time attendees, and manage waiting room participants.

## Quick Start

### Prerequisites

1. Ensure the `tencent-meeting-auth` skill is properly configured with your API credentials
2. Have your User ID and Instance ID ready (typically instanceid=1 for most users)
3. Know the meeting ID for the meeting you want to query

### Basic Usage Examples

**Get attendance report for a meeting:**
```python
from scripts.api import get_participant_details

# Get all participants with join/leave times
result = get_participant_details(
    meeting_id="1234567890",
    userid="your_userid"
)

print(f"Meeting: {result['subject']}")
print(f"Total participants: {result['total_count']}")

for participant in result['participants']:
    print(f"{participant['user_name']}: {participant['join_time']} - {participant['left_time']}")
```

**Check who's currently in a meeting:**
```python
from scripts.api import get_realtime_participants

# Get current attendees
result = get_realtime_participants(
    meeting_id="1234567890",
    userid="your_userid"
)

print(f"Currently {result['total_count']} people in the meeting:")
for participant in result['participants']:
    audio = "🔊" if participant['audio_state'] == 'on' else "🔇"
    video = "📹" if participant['video_state'] == 'on' else "📷"
    print(f"{audio} {video} {participant['user_name']}")
```

**View your meeting history:**
```python
from scripts.api import get_ended_meetings

# Get meetings from the last 30 days
result = get_ended_meetings(
    userid="your_userid",
    start_time="2026-02-08 00:00:00",
    end_time="2026-03-10 23:59:59",
    page_size=20
)

print(f"Found {result['total_count']} meetings:")
for meeting in result['meeting_list']:
    print(f"- {meeting['subject']} ({meeting['start_time']}): {meeting['participants_count']} attendees")
```

## Core Functions

### 1. Get Participant Details

Retrieve detailed attendance information for a completed meeting, including who attended, when they joined, and when they left.

**Function:** `get_participant_details(meeting_id, userid, instanceid=1)`

**Use cases:**
- Generate attendance reports
- Verify who attended a meeting
- Calculate meeting duration for billing
- Track participant engagement patterns

**Example:**
```python
from scripts.api import get_participant_details

result = get_participant_details("1234567890", "your_userid")

# Export to CSV
import csv
with open('attendance.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Name', 'User ID', 'Join Time', 'Leave Time', 'Device'])
    for p in result['participants']:
        writer.writerow([p['user_name'], p['userid'], p['join_time'], p['left_time'], p['device']])
```

### 2. Get User Meeting List

Query all meetings for a specific user within a time range, including both upcoming and completed meetings.

**Function:** `get_user_meeting_list(userid, instanceid=1, start_time=None, end_time=None, page_size=20, page=1)`

**Use cases:**
- View personal meeting schedule
- Export meeting calendar
- Track meeting frequency
- Find specific meetings by date

**Example:**
```python
from scripts.api import get_user_meeting_list

# Get this week's meetings
result = get_user_meeting_list(
    userid="your_userid",
    start_time="2026-03-10 00:00:00",
    end_time="2026-03-16 23:59:59"
)

for meeting in result['meeting_list']:
    print(f"{meeting['start_time']}: {meeting['subject']} (Status: {meeting['status']})")
```

### 3. Get Ended Meetings

Retrieve historical data for all completed meetings, including participant counts and duration.

**Function:** `get_ended_meetings(userid, instanceid=1, start_time=None, end_time=None, page_size=20, page=1)`

**Use cases:**
- Generate historical reports
- Analyze meeting patterns
- Track attendance trends over time
- Archive meeting records

**Example:**
```python
from scripts.api import get_ended_meetings

# Get last quarter's meetings
result = get_ended_meetings(
    userid="your_userid",
    start_time="2026-01-01 00:00:00",
    end_time="2026-03-31 23:59:59",
    page_size=100
)

# Calculate average attendance
total_participants = sum(m['participants_count'] for m in result['meeting_list'])
avg_attendance = total_participants / len(result['meeting_list'])
print(f"Average attendance: {avg_attendance:.1f} people")
```

### 4. Get Real-time Participants

Monitor who is currently in an active meeting, including their audio/video status.

**Function:** `get_realtime_participants(meeting_id, userid, instanceid=1)`

**Use cases:**
- Display live participant list
- Monitor meeting attendance in real-time
- Track audio/video usage
- Build meeting dashboards

**Example:**
```python
from scripts.api import get_realtime_participants

result = get_realtime_participants("1234567890", "your_userid")

active_video = sum(1 for p in result['participants'] if p['video_state'] == 'on')
active_audio = sum(1 for p in result['participants'] if p['audio_state'] == 'on')

print(f"Total: {result['total_count']} | Video ON: {active_video} | Audio ON: {active_audio}")
```

### 5. Get Waiting Room Participants

Check who is waiting to be admitted to the meeting.

**Function:** `get_waiting_room_participants(meeting_id, userid, instanceid=1)`

**Use cases:**
- Monitor waiting room
- Automate participant admission
- Track wait times
- Manage meeting access

**Example:**
```python
from scripts.api import get_waiting_room_participants

result = get_waiting_room_participants("1234567890", "your_userid")

if result['total_count'] > 0:
    print(f"{result['total_count']} people waiting:")
    for p in result['waiting_room_participants']:
        print(f"- {p['user_name']} (waiting since {p['join_time']})")
else:
    print("No one in waiting room")
```

## Common Workflows

### Generate Complete Meeting Report

Combine multiple API calls to create a comprehensive meeting report:

```python
from scripts.api import get_participant_details, get_realtime_participants, get_waiting_room_participants

meeting_id = "1234567890"
userid = "your_userid"

# Get all participant details
participants = get_participant_details(meeting_id, userid)

# Check current status
try:
    current = get_realtime_participants(meeting_id, userid)
    waiting = get_waiting_room_participants(meeting_id, userid)
    is_active = True
except:
    is_active = False

print(f"Meeting Report: {participants['subject']}")
print(f"Meeting ID: {participants['meeting_id']}")
print(f"Total Participants: {participants['total_count']}")

if is_active:
    print(f"Currently Active: {current['total_count']} in meeting, {waiting['total_count']} waiting")
else:
    print("Status: Ended")

print("\nAttendance Details:")
for p in participants['participants']:
    duration = calculate_duration(p['join_time'], p['left_time'])
    print(f"- {p['user_name']}: {duration} minutes")
```

### Weekly Meeting Analytics

Track meeting patterns and attendance over time:

```python
from scripts.api import get_ended_meetings
import datetime

userid = "your_userid"

# Get last 4 weeks of data
weeks = []
for i in range(4):
    end = datetime.datetime.now() - datetime.timedelta(weeks=i)
    start = end - datetime.timedelta(weeks=1)

    result = get_ended_meetings(
        userid=userid,
        start_time=start.strftime("%Y-%m-%d 00:00:00"),
        end_time=end.strftime("%Y-%m-%d 23:59:59")
    )

    total_meetings = result['total_count']
    total_participants = sum(m['participants_count'] for m in result['meeting_list'])
    avg_participants = total_participants / total_meetings if total_meetings > 0 else 0

    weeks.append({
        'week': f"Week {4-i}",
        'meetings': total_meetings,
        'avg_attendance': avg_participants
    })

print("Weekly Meeting Statistics:")
for week in weeks:
    print(f"{week['week']}: {week['meetings']} meetings, avg {week['avg_attendance']:.1f} attendees")
```

### Real-time Meeting Dashboard

Create a monitoring dashboard for active meetings:

```python
from scripts.api import get_realtime_participants, get_waiting_room_participants
import time

meeting_id = "1234567890"
userid = "your_userid"

print("Real-time Meeting Monitor")
print("=" * 50)

while True:
    try:
        # Get current state
        current = get_realtime_participants(meeting_id, userid)
        waiting = get_waiting_room_participants(meeting_id, userid)

        # Display status
        print(f"\r[{time.strftime('%H:%M:%S')}] In Meeting: {current['total_count']} | Waiting: {waiting['total_count']}", end='')

        time.sleep(10)  # Refresh every 10 seconds

    except KeyboardInterrupt:
        print("\nMonitoring stopped")
        break
    except Exception as e:
        print(f"\nError: {e}")
        break
```

## Tips and Best Practices

1. **Pagination**: When querying large datasets, use the `page_size` and `page` parameters to retrieve results in batches
2. **Time Filters**: Always specify time ranges when possible to improve query performance
3. **Error Handling**: Wrap API calls in try-except blocks to handle network errors and API rate limits
4. **Rate Limits**: Be mindful of API rate limits when making frequent requests
5. **Caching**: Cache results locally when building dashboards to reduce API calls
6. **Time Format**: All times use the format "YYYY-MM-DD HH:MM:SS" in the local timezone

## Troubleshooting

**Problem: "Authentication failed"**
- Solution: Verify that the `tencent-meeting-auth` skill is properly configured with valid credentials

**Problem: "Meeting not found"**
- Solution: Ensure the meeting ID is correct and the meeting exists in the system

**Problem: "No participants returned"**
- Solution: The meeting may not have ended yet, or participants data may not be available immediately after the meeting ends

**Problem: "Rate limit exceeded"**
- Solution: Implement exponential backoff and reduce the frequency of API calls

## Resources

### API Documentation
See `references/api-docs.md` for detailed API specifications, parameters, and response structures.

### Python Functions
All API wrapper functions are available in `scripts/api.py`.

### Dependencies
This skill requires the `tencent-meeting-auth` skill for authentication. Ensure it is properly installed and configured before using this skill.

---

For additional help or to report issues, consult the official Tencent Meeting API documentation.
