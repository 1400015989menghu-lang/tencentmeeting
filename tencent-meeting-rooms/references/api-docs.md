# Tencent Meeting Rooms API Documentation

This document provides detailed API documentation for Tencent Meeting Rooms (会议室) management.

## Base Information

- **Base URL**: https://api.meeting.qq.com
- **Authentication**: Required via TencentMeetingClient (uses OAuth 2.0 or API key)
- **Content-Type**: application/json

## Common Parameters

### operator_id_type Values
- `1`: userid (default)
- `2`: open_id
- `4`: ms_open_id

### Time Format
All time parameters use Unix timestamps in seconds (not milliseconds).

---

## API Endpoints

### 1. List Rooms

**Endpoint**: `GET /v1/rooms`

List all meeting rooms with optional filtering by room name.

**Query Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |
| page | integer | Yes | Page number (starting from 1) |
| page_size | integer | Yes | Number of items per page (max 100) |
| room_name | string | No | Room name for search filtering (partial match) |

**Response Example**:
```json
{
  "total_count": 50,
  "current_page": 1,
  "page_size": 20,
  "rooms": [
    {
      "room_id": "100001",
      "room_name": "Conference Room A",
      "city": "Shenzhen",
      "building": "Tencent Building",
      "floor": "10F",
      "capacity": 20,
      "status": "available"
    }
  ]
}
```

---

### 2. Get Room Detail

**Endpoint**: `GET /v1/rooms/{roomId}`

Get detailed information for a specific meeting room.

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| roomId | string | Yes | Meeting room ID |

**Query Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |

**Response Example**:
```json
{
  "room_id": "100001",
  "room_name": "Conference Room A",
  "city": "Shenzhen",
  "building": "Tencent Building",
  "floor": "10F",
  "capacity": 20,
  "status": "available",
  "devices": [
    {
      "device_id": "DEV001",
      "device_type": "display",
      "device_name": "Smart Display"
    }
  ],
  "facilities": ["projector", "whiteboard", "video_conference"]
}
```

---

### 3. Book Room

**Endpoint**: `POST /v1/rooms/book`

Book a meeting room for a specific time period.

**Request Body**:
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "room_id": "100001",
  "meeting_id": "7654321234567890123",
  "start_time": 1678886400,
  "end_time": 1678890000,
  "subject": "Project Planning Meeting"
}
```

**Request Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |
| room_id | string | Yes | Meeting room ID to book |
| meeting_id | string | Yes | Meeting ID |
| start_time | integer | Yes | Start time (Unix timestamp in seconds) |
| end_time | integer | Yes | End time (Unix timestamp in seconds) |
| subject | string | Yes | Meeting subject/title |

**Response Example**:
```json
{
  "booking_id": "BK123456",
  "room_id": "100001",
  "meeting_id": "7654321234567890123",
  "status": "confirmed",
  "start_time": 1678886400,
  "end_time": 1678890000
}
```

**Error Codes**:
- `400001`: Room not available for the requested time
- `400002`: Invalid time range
- `403001`: No permission to book this room

---

### 4. Release Room

**Endpoint**: `POST /v1/rooms/{roomId}/release`

Release a booked meeting room, making it available again.

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| roomId | string | Yes | Meeting room ID |

**Request Body**:
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "meeting_id": "7654321234567890123"
}
```

**Request Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |
| meeting_id | string | Yes | Meeting ID associated with the booking |

**Response Example**:
```json
{
  "room_id": "100001",
  "meeting_id": "7654321234567890123",
  "status": "released",
  "release_time": 1678890000
}
```

---

### 5. Update Room Info

**Endpoint**: `PUT /v1/rooms/{roomId}`

Update meeting room information (name, location details).

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| roomId | string | Yes | Meeting room ID |

**Request Body**:
```json
{
  "operator_id": "user123",
  "operator_id_type": 1,
  "room_name": "Conference Room A - Updated",
  "city": "Shenzhen",
  "building": "Tencent Building",
  "floor": "10F"
}
```

**Request Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |
| room_name | string | No | New room name |
| city | string | No | City location |
| building | string | No | Building name |
| floor | string | No | Floor number/name |

**Response Example**:
```json
{
  "room_id": "100001",
  "room_name": "Conference Room A - Updated",
  "city": "Shenzhen",
  "building": "Tencent Building",
  "floor": "10F",
  "update_time": 1678890000
}
```

---

### 6. List Devices

**Endpoint**: `GET /v1/rooms/{roomId}/devices`

List all devices available in a meeting room.

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| roomId | string | Yes | Meeting room ID |

**Query Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |

**Response Example**:
```json
{
  "room_id": "100001",
  "devices": [
    {
      "device_id": "DEV001",
      "device_type": "display",
      "device_name": "Smart Display",
      "status": "online",
      "model": "Samsung QM85R"
    },
    {
      "device_id": "DEV002",
      "device_type": "camera",
      "device_name": "Conference Camera",
      "status": "online",
      "model": "Logitech Rally"
    },
    {
      "device_id": "DEV003",
      "device_type": "microphone",
      "device_name": "Microphone Array",
      "status": "online",
      "model": "Shure MXA910"
    }
  ]
}
```

**Device Types**:
- `display`: Display screens/monitors
- `camera`: Video cameras
- `microphone`: Audio devices
- `speaker`: Audio output devices
- `controller`: Room control panels

---

### 7. Get Room Schedule

**Endpoint**: `GET /v1/rooms/{roomId}/schedule`

Get meeting room schedule (bookings) for a specific time period.

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| roomId | string | Yes | Meeting room ID |

**Query Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | integer | Yes | Operator ID type (1/2/4) |
| start_time | integer | Yes | Start time for query (Unix timestamp in seconds) |
| end_time | integer | Yes | End time for query (Unix timestamp in seconds) |

**Response Example**:
```json
{
  "room_id": "100001",
  "room_name": "Conference Room A",
  "schedules": [
    {
      "meeting_id": "7654321234567890123",
      "subject": "Project Planning Meeting",
      "start_time": 1678886400,
      "end_time": 1678890000,
      "organizer": "user123",
      "status": "confirmed"
    },
    {
      "meeting_id": "7654321234567890124",
      "subject": "Team Standup",
      "start_time": 1678893600,
      "end_time": 1678895400,
      "organizer": "user456",
      "status": "confirmed"
    }
  ]
}
```

**Schedule Status**:
- `confirmed`: Booking confirmed
- `pending`: Booking pending approval
- `cancelled`: Booking cancelled
- `completed`: Meeting completed

---

## Common Error Codes

| Error Code | Description | Solution |
|-----------|-------------|----------|
| 400001 | Room not available | Check room schedule and choose different time |
| 400002 | Invalid time range | Ensure end_time > start_time |
| 401001 | Authentication failed | Check credentials and tokens |
| 403001 | No permission | Verify user has permission to manage rooms |
| 404001 | Room not found | Verify room_id is correct |
| 404002 | Meeting not found | Verify meeting_id is correct |
| 429001 | Rate limit exceeded | Reduce request frequency |

---

## Usage Notes

1. **Time Zone**: All timestamps are in UTC. Convert local time to UTC before making requests.

2. **Booking Conflicts**: The API will return an error if attempting to book a room that's already reserved for the requested time period.

3. **Permissions**: Users must have appropriate permissions to book, release, or modify room information.

4. **Room Availability**: Check room schedule before booking to ensure availability.

5. **Pagination**: When listing rooms, use page and page_size parameters to handle large result sets.

6. **Search Filtering**: The room_name parameter supports partial matching for flexible searches.

---

## Python Function Reference

All API endpoints are wrapped in Python functions in `scripts/api.py`:

- `list_rooms()` - List meeting rooms
- `get_room_detail()` - Get room details
- `book_room()` - Book a room
- `release_room()` - Release a room booking
- `update_room_info()` - Update room information
- `list_devices()` - List room devices
- `get_room_schedule()` - Get room schedule

Each function handles authentication automatically via TencentMeetingClient.
