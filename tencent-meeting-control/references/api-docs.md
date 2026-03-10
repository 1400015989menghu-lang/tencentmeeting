# Tencent Meeting In-Meeting Control API Documentation

This document provides detailed API specifications for Tencent Meeting in-meeting control operations.

## Table of Contents

1. [Meeting Control APIs](#meeting-control-apis)
2. [Transcription APIs](#transcription-apis)
3. [Live Streaming APIs](#live-streaming-apis)
4. [Check-in APIs](#check-in-apis)
5. [Voting APIs](#voting-apis)
6. [Common Parameters](#common-parameters)

---

## Meeting Control APIs

### Set Co-host

Set or revoke co-host privileges for a meeting participant.

**Endpoint:** `PUT /v1/meetings/{meetingId}/co-hosts`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "user": {
    "userid": "string",
    "instanceid": 1
  },
  "action": 1
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `instanceid` (integer, required): Instance ID for the operator
- `user` (object, required): Target user information
  - `userid` (string, required): Target user's ID
  - `instanceid` (integer, required): Target user's instance ID
- `action` (integer, required): 1=set co-host, 2=revoke co-host

**Response:**
```json
{
  "meeting_id": "string",
  "co_host_list": [
    {
      "userid": "string",
      "instanceid": 1
    }
  ]
}
```

---

### Remove User

Remove a participant from the meeting.

**Endpoint:** `POST /v1/meetings/{meetingId}/dismiss`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "user": {
    "userid": "string",
    "instanceid": 1
  }
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `instanceid` (integer, required): Instance ID for the operator
- `user` (object, required): User to remove
  - `userid` (string, required): Target user's ID
  - `instanceid` (integer, required): Target user's instance ID

**Response:**
```json
{
  "meeting_id": "string",
  "dismissed_user": {
    "userid": "string",
    "instanceid": 1
  }
}
```

---

### Mute User

Mute or unmute a specific participant.

**Endpoint:** `POST /v1/meetings/{meetingId}/mute`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "user": {
    "userid": "string",
    "instanceid": 1
  },
  "mute": true
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `instanceid` (integer, required): Instance ID for the operator
- `user` (object, required): User to mute/unmute
  - `userid` (string, required): Target user's ID
  - `instanceid` (integer, required): Target user's instance ID
- `mute` (boolean, required): true=mute, false=unmute

**Response:**
```json
{
  "meeting_id": "string",
  "user": {
    "userid": "string",
    "instanceid": 1
  },
  "muted": true
}
```

---

### Mute All

Mute or unmute all participants in the meeting.

**Endpoint:** `POST /v1/meetings/{meetingId}/mute-all`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "mute": true,
  "allow_unmute_self": false
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `instanceid` (integer, required): Instance ID for the operator
- `mute` (boolean, required): true=mute all, false=unmute all
- `allow_unmute_self` (boolean, required): Whether participants can unmute themselves

**Response:**
```json
{
  "meeting_id": "string",
  "all_muted": true,
  "allow_unmute_self": false
}
```

---

## Transcription APIs

### Start Transcription

Start real-time AI transcription/automatic speech recognition (ASR) for the meeting.

**Endpoint:** `POST /v1/meetings/{meetingId}/asr/start`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "asr_status": "started"
}
```

---

### Stop Transcription

Stop real-time AI transcription for the meeting.

**Endpoint:** `POST /v1/meetings/{meetingId}/asr/stop`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "asr_status": "stopped"
}
```

---

## Live Streaming APIs

### Update Live Configuration

Update live streaming configuration for the meeting.

**Endpoint:** `PUT /v1/meetings/{meetingId}/live_play/config`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "live_config": {
    "enable_live_im": true,
    "enable_live_replay": true,
    "live_subject": "Meeting Live Stream",
    "live_summary": "Description of the live stream",
    "live_password": "optional_password"
  }
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `live_config` (object, required): Live streaming configuration
  - `enable_live_im` (boolean, optional): Enable live chat
  - `enable_live_replay` (boolean, optional): Enable replay after meeting
  - `live_subject` (string, optional): Live stream title
  - `live_summary` (string, optional): Live stream description
  - `live_password` (string, optional): Password protection for live stream

**Response:**
```json
{
  "meeting_id": "string",
  "live_config": {
    "enable_live_im": true,
    "enable_live_replay": true,
    "live_subject": "Meeting Live Stream",
    "live_summary": "Description of the live stream"
  }
}
```

---

### Get Live URLs

Retrieve live streaming URLs for the meeting.

**Endpoint:** `GET /v1/meetings/{meetingId}/live_play/live-urls`

**Query Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "live_urls": [
    {
      "live_url": "https://meeting.tencent.com/l/...",
      "live_type": "web"
    },
    {
      "live_url": "rtmp://...",
      "live_type": "rtmp"
    }
  ]
}
```

---

## Check-in APIs

### Start Check-in

Start attendance check-in for meeting participants.

**Endpoint:** `POST /v1/meetings/{meetingId}/check-in/start`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "duration": 300
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `duration` (integer, required): Check-in duration in seconds

**Response:**
```json
{
  "meeting_id": "string",
  "check_in_id": "string",
  "status": "started",
  "duration": 300,
  "end_time": 1234567890
}
```

---

### Stop Check-in

Stop the ongoing check-in process.

**Endpoint:** `POST /v1/meetings/{meetingId}/check-in/stop`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "check_in_id": "string",
  "status": "stopped"
}
```

---

### Get Check-in List

Retrieve the list of participants who have checked in.

**Endpoint:** `GET /v1/meetings/{meetingId}/check-in/list`

**Query Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "check_in_id": "string",
  "total_count": 25,
  "checked_in_count": 20,
  "participants": [
    {
      "userid": "string",
      "instanceid": 1,
      "username": "John Doe",
      "check_in_time": 1234567890,
      "status": "checked_in"
    }
  ]
}
```

---

## Voting APIs

### Create Vote

Create a poll or vote in the meeting.

**Endpoint:** `POST /v1/meetings/{meetingId}/polls`

**Request Body:**
```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "poll_topic": "What time should we have the next meeting?",
  "poll_options": [
    "9:00 AM",
    "2:00 PM",
    "4:00 PM"
  ],
  "is_anonymous": false
}
```

**Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id
- `poll_topic` (string, required): Poll question/topic
- `poll_options` (array, required): List of poll options (strings)
- `is_anonymous` (boolean, required): Whether votes are anonymous

**Response:**
```json
{
  "meeting_id": "string",
  "poll_id": "string",
  "poll_topic": "What time should we have the next meeting?",
  "poll_options": [
    {
      "option_id": "1",
      "option_text": "9:00 AM"
    },
    {
      "option_id": "2",
      "option_text": "2:00 PM"
    },
    {
      "option_id": "3",
      "option_text": "4:00 PM"
    }
  ],
  "is_anonymous": false,
  "status": "active"
}
```

---

### Get Vote List

Retrieve all polls/votes in the meeting.

**Endpoint:** `GET /v1/meetings/{meetingId}/polls`

**Query Parameters:**
- `operator_id` (string, required): Operator's user ID
- `operator_id_type` (integer, required): ID type - 1=userid, 4=open_id

**Response:**
```json
{
  "meeting_id": "string",
  "total_count": 2,
  "polls": [
    {
      "poll_id": "string",
      "poll_topic": "What time should we have the next meeting?",
      "poll_options": [
        {
          "option_id": "1",
          "option_text": "9:00 AM",
          "vote_count": 5
        },
        {
          "option_id": "2",
          "option_text": "2:00 PM",
          "vote_count": 12
        },
        {
          "option_id": "3",
          "option_text": "4:00 PM",
          "vote_count": 8
        }
      ],
      "is_anonymous": false,
      "status": "completed",
      "total_votes": 25
    }
  ]
}
```

---

## Common Parameters

### Operator ID Types

The `operator_id_type` parameter specifies how the operator is identified:

- `1`: userid (Tencent Meeting user ID)
- `4`: open_id (Open platform ID)

### Instance ID

The `instanceid` parameter identifies the enterprise instance. Contact your Tencent Meeting administrator to obtain the correct instance ID for your organization.

### Meeting ID

All APIs require a `meetingId` in the URL path. This is the unique identifier for the meeting and can be obtained from:
- Meeting creation APIs
- Meeting query APIs
- Meeting join URLs

### Authentication

All requests must be authenticated using the TC3-HMAC-SHA256 signing method. Use the `TencentMeetingClient` from the `tencent-meeting-auth` skill, which handles authentication automatically.

### Error Responses

Standard error response format:

```json
{
  "error_code": "InvalidParameter",
  "error_message": "The operator does not have permission to perform this action",
  "request_id": "string"
}
```

Common error codes:
- `InvalidParameter`: Invalid request parameters
- `UnauthorizedOperation`: Operator lacks required permissions
- `ResourceNotFound`: Meeting or user not found
- `OperationDenied`: Operation not allowed in current meeting state
- `InternalError`: Server error

### Rate Limiting

API calls are subject to rate limiting. If you exceed the limit, you'll receive a `429 Too Many Requests` response. Implement exponential backoff when retrying failed requests.

### Best Practices

1. **Permission Checking**: Ensure the operator has sufficient permissions before making API calls
2. **State Validation**: Verify the meeting is in the correct state for the operation
3. **Error Handling**: Implement proper error handling for all API calls
4. **User Notifications**: When removing users or changing permissions, consider notifying affected participants
5. **Logging**: Log all administrative actions for audit purposes
6. **Testing**: Test all control operations in a development meeting before production use
