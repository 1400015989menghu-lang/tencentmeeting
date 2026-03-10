---
name: tencent-meeting-rooms
description: Tencent Meeting Rooms (会议室) management - list, book, release, and query meeting rooms. Check room schedules, device info, and room availability. Use when users want to book conference rooms, check room availability, manage room information. Triggers on "book room", "meeting room", "会议室", "room schedule", "room availability", "conference room".
---

# Tencent Meeting Rooms

## Overview

This skill provides comprehensive management capabilities for Tencent Meeting Rooms (会议室). It enables you to list available rooms, check room schedules, book and release rooms, query room details and devices, and update room information through the Tencent Meeting REST API.

Use this skill when users need to:
- Book a meeting room for a specific time
- Check room availability or schedules
- Release a booked room
- Query room details and devices
- Update room information
- Search for rooms by name or location

## Quick Start

### 1. List Available Rooms

Find all meeting rooms with optional filtering:

```python
from scripts.api import list_rooms

# List all rooms (first page)
result = list_rooms(
    operator_id="user123",
    operator_id_type=1,
    page=1,
    page_size=20
)

# Search for rooms by name
result = list_rooms(
    operator_id="user123",
    operator_id_type=1,
    page=1,
    page_size=20,
    room_name="Conference"
)
```

### 2. Check Room Availability

Get the schedule for a specific room to check availability:

```python
from scripts.api import get_room_schedule
import time

# Check schedule for today
start_time = int(time.time())
end_time = start_time + 86400  # +24 hours

schedule = get_room_schedule(
    room_id="100001",
    operator_id="user123",
    start_time=start_time,
    end_time=end_time
)
```

### 3. Book a Room

Reserve a meeting room for a specific time period:

```python
from scripts.api import book_room
import time

# Book room for 2 hours from now
start_time = int(time.time()) + 3600  # 1 hour from now
end_time = start_time + 7200  # 2 hours duration

result = book_room(
    operator_id="user123",
    room_id="100001",
    meeting_id="7654321234567890123",
    start_time=start_time,
    end_time=end_time,
    subject="Project Planning Meeting"
)
```

### 4. Release a Booked Room

Cancel a room booking and make it available again:

```python
from scripts.api import release_room

result = release_room(
    room_id="100001",
    operator_id="user123",
    meeting_id="7654321234567890123"
)
```

### 5. Get Room Details

Retrieve detailed information about a specific room:

```python
from scripts.api import get_room_detail

room = get_room_detail(
    room_id="100001",
    operator_id="user123"
)

print(f"Room: {room['room_name']}")
print(f"Location: {room['city']} - {room['building']} - {room['floor']}")
print(f"Capacity: {room['capacity']}")
```

### 6. Check Room Devices

List all devices available in a meeting room:

```python
from scripts.api import list_devices

devices = list_devices(
    room_id="100001",
    operator_id="user123"
)

for device in devices['devices']:
    print(f"{device['device_name']}: {device['device_type']} - {device['status']}")
```

## Function Reference

All functions are available in `/home/node/.claude/skills/tencent-meeting-rooms/scripts/api.py`:

### list_rooms(operator_id, operator_id_type=1, page=1, page_size=20, room_name=None)
List all meeting rooms with optional filtering by room name.

**Parameters:**
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 4=ms_open_id)
- `page` (int): Page number (default: 1)
- `page_size` (int): Items per page (default: 20, max: 100)
- `room_name` (str, optional): Filter by room name (partial match)

**Returns:** Dict with room list and pagination info

---

### get_room_detail(room_id, operator_id, operator_id_type=1)
Get detailed information for a specific meeting room.

**Parameters:**
- `room_id` (str): Meeting room ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (default: 1)

**Returns:** Dict with room details including capacity, location, facilities

---

### book_room(operator_id, room_id, meeting_id, start_time, end_time, subject, operator_id_type=1)
Book a meeting room for a specific time period.

**Parameters:**
- `operator_id` (str): Operator user ID
- `room_id` (str): Room ID to book
- `meeting_id` (str): Meeting ID
- `start_time` (int): Start time (Unix timestamp in seconds)
- `end_time` (int): End time (Unix timestamp in seconds)
- `subject` (str): Meeting subject/title
- `operator_id_type` (int): ID type (default: 1)

**Returns:** Dict with booking confirmation

**Important:** Times must be Unix timestamps in seconds (not milliseconds). Convert local time to UTC.

---

### release_room(room_id, operator_id, meeting_id, operator_id_type=1)
Release a booked meeting room.

**Parameters:**
- `room_id` (str): Room ID to release
- `operator_id` (str): Operator user ID
- `meeting_id` (str): Meeting ID associated with booking
- `operator_id_type` (int): ID type (default: 1)

**Returns:** Dict with release confirmation

---

### update_room_info(room_id, operator_id, operator_id_type=1, room_name=None, city=None, building=None, floor=None)
Update meeting room information.

**Parameters:**
- `room_id` (str): Room ID to update
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (default: 1)
- `room_name` (str, optional): New room name
- `city` (str, optional): City location
- `building` (str, optional): Building name
- `floor` (str, optional): Floor number/name

**Returns:** Dict with update confirmation

---

### list_devices(room_id, operator_id, operator_id_type=1)
List all devices in a meeting room.

**Parameters:**
- `room_id` (str): Room ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (default: 1)

**Returns:** Dict with list of devices (displays, cameras, microphones, etc.)

---

### get_room_schedule(room_id, operator_id, start_time, end_time, operator_id_type=1)
Get meeting room schedule for a specific time period.

**Parameters:**
- `room_id` (str): Room ID
- `operator_id` (str): Operator user ID
- `start_time` (int): Query start time (Unix timestamp in seconds)
- `end_time` (int): Query end time (Unix timestamp in seconds)
- `operator_id_type` (int): ID type (default: 1)

**Returns:** Dict with room schedule and bookings

---

## Common Workflows

### Finding and Booking an Available Room

```python
from scripts.api import list_rooms, get_room_schedule, book_room
import time

# 1. Search for conference rooms
rooms = list_rooms(
    operator_id="user123",
    room_name="Conference"
)

# 2. Check schedule for first room
room_id = rooms['rooms'][0]['room_id']
start_time = int(time.time()) + 3600  # 1 hour from now
end_time = start_time + 7200  # 2 hours duration

schedule = get_room_schedule(
    room_id=room_id,
    operator_id="user123",
    start_time=start_time,
    end_time=end_time
)

# 3. If available (no conflicting bookings), book the room
if not schedule['schedules']:
    booking = book_room(
        operator_id="user123",
        room_id=room_id,
        meeting_id="7654321234567890123",
        start_time=start_time,
        end_time=end_time,
        subject="Team Meeting"
    )
    print(f"Room booked: {booking['booking_id']}")
```

### Checking Room Equipment

```python
from scripts.api import get_room_detail, list_devices

# Get room info
room = get_room_detail(
    room_id="100001",
    operator_id="user123"
)

# List devices
devices = list_devices(
    room_id="100001",
    operator_id="user123"
)

print(f"Room: {room['room_name']}")
print(f"Capacity: {room['capacity']} people")
print("\nAvailable devices:")
for device in devices['devices']:
    print(f"  - {device['device_name']} ({device['device_type']})")
```

## Time Handling

All API endpoints use Unix timestamps in **seconds** (not milliseconds):

```python
import time
from datetime import datetime, timedelta

# Current time
now = int(time.time())

# Future time (2 hours from now)
future = now + (2 * 3600)

# Convert from datetime
dt = datetime(2025, 3, 15, 14, 30)  # March 15, 2025 at 2:30 PM
timestamp = int(dt.timestamp())

# Convert to datetime
dt_from_ts = datetime.fromtimestamp(now)
```

**Important:** All times are in UTC. Convert local times to UTC before making API calls.

## Error Handling

Common errors and solutions:

- **400001 - Room not available**: Room is already booked for the requested time. Check schedule and choose a different time or room.
- **400002 - Invalid time range**: Ensure end_time > start_time and times are valid Unix timestamps.
- **403001 - No permission**: User doesn't have permission to manage this room.
- **404001 - Room not found**: Verify the room_id is correct.
- **404002 - Meeting not found**: Verify the meeting_id is correct.

## Dependencies

This skill requires the `tencent-meeting-auth` skill for API authentication. All functions automatically use the TencentMeetingClient which handles request signing with TC3-HMAC-SHA256.

## Additional Resources

- **API Documentation**: See `/home/node/.claude/skills/tencent-meeting-rooms/references/api-docs.md` for detailed API specs
- **Python Functions**: See `/home/node/.claude/skills/tencent-meeting-rooms/scripts/api.py` for implementation details
