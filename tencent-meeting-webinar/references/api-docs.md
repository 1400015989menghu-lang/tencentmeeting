# Tencent Meeting Webinar API Documentation

Complete API reference for Tencent Meeting Webinar (网络研讨会) REST APIs.

## Table of Contents

- [Authentication](#authentication)
- [API Endpoints](#api-endpoints)
  - [Create Webinar](#create-webinar)
  - [Modify Webinar](#modify-webinar)
  - [Query Webinar](#query-webinar)
  - [Cancel Webinar](#cancel-webinar)
  - [Get Registration Config](#get-registration-config)
  - [Update Registration Config](#update-registration-config)
  - [Approve Registration](#approve-registration)
- [Common Parameters](#common-parameters)
- [Error Codes](#error-codes)

## Authentication

All webinar API calls require authentication using the TC3-HMAC-SHA256 signature method. The `TencentMeetingClient` from the `tencent-meeting-auth` skill handles this automatically.

**Required Environment Variables:**
- `TENCENT_MEETING_SECRET_ID` - Your API Secret ID
- `TENCENT_MEETING_SECRET_KEY` - Your API Secret Key
- `TENCENT_MEETING_APP_ID` - Your App ID (SDKID)

## API Endpoints

### Create Webinar

**Endpoint:** `POST /v1/webinars`

**Description:** Creates a new webinar with specified configuration.

**Request Body:**

```json
{
  "userid": "string",
  "instanceid": 1,
  "subject": "string",
  "start_time": "1609459200",
  "end_time": "1609462800",
  "hosts": [
    {
      "userid": "string"
    }
  ],
  "panelists": [
    {
      "userid": "string"
    }
  ],
  "admission_type": 0,
  "description": "string",
  "enable_qa": true
}
```

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| userid | string | Yes | User ID of the webinar creator |
| instanceid | int | Yes | Device type (1=PC, 2=Mac, 3=Android, 4=iOS, 5=Web, 6=iPad, 7=AndroidPad, 8=Mini) |
| subject | string | Yes | Webinar subject/title |
| start_time | string | Yes | Start time (Unix timestamp in seconds or ISO format) |
| end_time | string | Yes | End time (Unix timestamp in seconds or ISO format) |
| hosts | array | No | List of host user objects |
| panelists | array | No | List of panelist user objects |
| admission_type | int | No | Admission type (0=auto admit, 1=need approval) |
| description | string | No | Webinar description |
| enable_qa | bool | No | Enable Q&A feature |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "meeting_code": "123456789",
  "subject": "Product Launch Webinar",
  "start_time": "1609459200",
  "end_time": "1609462800",
  "join_url": "https://meeting.tencent.com/dm/xxxx",
  "hosts": [...],
  "panelists": [...]
}
```

---

### Modify Webinar

**Endpoint:** `PUT /v1/webinars/{meetingId}`

**Description:** Modifies an existing webinar's configuration.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar to modify |

**Request Body:**

```json
{
  "userid": "string",
  "instanceid": 1,
  "subject": "string",
  "start_time": "1609459200",
  "end_time": "1609462800",
  "hosts": [
    {
      "userid": "string"
    }
  ],
  "panelists": [
    {
      "userid": "string"
    }
  ]
}
```

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| userid | string | Yes | User ID of the operator |
| instanceid | int | Yes | Device type |
| subject | string | No | New webinar subject/title |
| start_time | string | No | New start time |
| end_time | string | No | New end time |
| hosts | array | No | New list of hosts |
| panelists | array | No | New list of panelists |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "subject": "Updated Product Launch Webinar",
  "start_time": "1609459200",
  "end_time": "1609462800"
}
```

---

### Query Webinar

**Endpoint:** `GET /v1/webinars/{meetingId}`

**Description:** Retrieves detailed information about a specific webinar.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar |

**Query Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | int | Yes | Operator ID type (1=userid, 2=open_id, 4=ms_open_id) |
| instanceid | int | Yes | Device type |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "meeting_code": "123456789",
  "subject": "Product Launch Webinar",
  "start_time": "1609459200",
  "end_time": "1609462800",
  "description": "Annual product launch event",
  "admission_type": 1,
  "enable_qa": true,
  "hosts": [
    {
      "userid": "user123",
      "username": "John Doe"
    }
  ],
  "panelists": [
    {
      "userid": "user456",
      "username": "Jane Smith"
    }
  ],
  "enroll_count": 150,
  "join_url": "https://meeting.tencent.com/dm/xxxx"
}
```

---

### Cancel Webinar

**Endpoint:** `POST /v1/webinars/{meetingId}/cancel`

**Description:** Cancels a scheduled webinar.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar to cancel |

**Request Body:**

```json
{
  "userid": "string",
  "instanceid": 1,
  "reason_code": 1
}
```

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| userid | string | Yes | User ID of the operator |
| instanceid | int | Yes | Device type |
| reason_code | int | Yes | Cancellation reason (1=host cancelled, 2=timeout, 3=host ended early, 4=no attendees, 5=system error) |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "status": "cancelled",
  "cancel_time": "1609458000"
}
```

---

### Get Registration Config

**Endpoint:** `GET /v1/webinars/{meetingId}/enroll/config`

**Description:** Retrieves the registration configuration for a webinar.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar |

**Query Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | int | Yes | Operator ID type (1=userid, 2=open_id, 4=ms_open_id) |
| instanceid | int | Yes | Device type |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "approval_type": 1,
  "is_collect_question": true,
  "enroll_question_list": [
    {
      "question_id": "1",
      "question_title": "Company Name",
      "is_required": true,
      "question_type": 1
    },
    {
      "question_id": "2",
      "question_title": "Job Title",
      "is_required": false,
      "question_type": 1
    }
  ]
}
```

---

### Update Registration Config

**Endpoint:** `PUT /v1/webinars/{meetingId}/enroll/config`

**Description:** Updates the registration configuration for a webinar.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar |

**Request Body:**

```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "enroll_config": {
    "approval_type": 1,
    "is_collect_question": true,
    "enroll_question_list": [
      {
        "question_title": "Company Name",
        "is_required": true,
        "question_type": 1
      }
    ]
  }
}
```

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | int | Yes | Operator ID type |
| instanceid | int | Yes | Device type |
| enroll_config | object | Yes | Registration configuration object |
| enroll_config.approval_type | int | No | Approval type (0=auto approve, 1=manual approval) |
| enroll_config.is_collect_question | bool | No | Whether to collect custom questions |
| enroll_config.enroll_question_list | array | No | List of custom registration questions |

**Question Object:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| question_title | string | Yes | Question text |
| is_required | bool | No | Whether answer is required |
| question_type | int | Yes | Question type (1=text, 2=single choice, 3=multiple choice) |
| option_list | array | No | Options for choice questions |

**Response:**

```json
{
  "meeting_id": "123456789012345678",
  "enroll_config": {
    "approval_type": 1,
    "is_collect_question": true,
    "enroll_question_list": [...]
  }
}
```

---

### Approve Registration

**Endpoint:** `PUT /v1/webinars/{meetingId}/enroll/approve`

**Description:** Approves or rejects webinar registration applications.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| meetingId | string | Yes | Meeting ID of the webinar |

**Request Body:**

```json
{
  "operator_id": "string",
  "operator_id_type": 1,
  "instanceid": 1,
  "enroll_id_list": [
    "enroll_id_1",
    "enroll_id_2"
  ],
  "action": 1
}
```

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| operator_id | string | Yes | Operator user ID |
| operator_id_type | int | Yes | Operator ID type |
| instanceid | int | Yes | Device type |
| enroll_id_list | array | Yes | List of registration IDs to process |
| action | int | Yes | Action (1=approve, 2=reject) |

**Response:**

```json
{
  "success_list": [
    {
      "enroll_id": "enroll_id_1",
      "status": "approved"
    }
  ],
  "failed_list": [
    {
      "enroll_id": "enroll_id_2",
      "error_code": 123,
      "error_msg": "Already processed"
    }
  ]
}
```

---

## Common Parameters

### Device Type (instanceid)

| Value | Description |
|-------|-------------|
| 1 | PC |
| 2 | Mac |
| 3 | Android |
| 4 | iOS |
| 5 | Web |
| 6 | iPad |
| 7 | Android Pad |
| 8 | Mini Program |

### Operator ID Type

| Value | Description |
|-------|-------------|
| 1 | userid (Tencent Meeting user ID) |
| 2 | open_id (Open platform user ID) |
| 4 | ms_open_id (Microsoft integrated user ID) |

### Admission Type

| Value | Description |
|-------|-------------|
| 0 | Auto admit - participants join directly |
| 1 | Need approval - host must approve each participant |

### Cancellation Reason Code

| Value | Description |
|-------|-------------|
| 1 | Host cancelled the meeting |
| 2 | Meeting timeout (no one joined) |
| 3 | Host ended meeting early |
| 4 | No attendees |
| 5 | System error |

### Approval Action

| Value | Description |
|-------|-------------|
| 1 | Approve registration |
| 2 | Reject registration |

### Question Type

| Value | Description |
|-------|-------------|
| 1 | Text input |
| 2 | Single choice |
| 3 | Multiple choice |

---

## Error Codes

Common error codes returned by the API:

| Error Code | Description | Solution |
|------------|-------------|----------|
| 10001 | Invalid parameters | Check request parameters |
| 10002 | Meeting not found | Verify meeting_id is correct |
| 10003 | Permission denied | Ensure operator has permission |
| 10004 | Meeting already started | Cannot modify started meetings |
| 10005 | Meeting already ended | Cannot modify ended meetings |
| 20001 | Authentication failed | Check Secret ID and Key |
| 20002 | Signature expired | Regenerate signature |
| 30001 | Rate limit exceeded | Reduce request frequency |
| 40001 | User not found | Verify userid exists |
| 50001 | Registration not enabled | Enable registration first |
| 50002 | Registration closed | Registration period ended |
| 50003 | Already registered | User already registered |

---

## Best Practices

### 1. Time Format

- Use Unix timestamps in seconds (not milliseconds)
- Ensure start_time < end_time
- Webinar duration should be between 15 minutes and 24 hours

### 2. User Management

- Hosts have full control over the webinar
- Panelists can present but cannot manage settings
- Clearly define roles before the webinar starts

### 3. Registration Configuration

- Configure registration settings before sharing join URL
- Test registration flow before the event
- Set up approval workflow if manual review is needed

### 4. Error Handling

- Always check response status codes
- Implement retry logic for transient errors
- Log error details for debugging

### 5. Rate Limiting

- Maximum 20 requests per second per App ID
- Maximum 100 webinars created per day
- Implement exponential backoff for rate limit errors

---

## Example Use Cases

### Use Case 1: Public Webinar with Auto-Admission

```python
# Create a webinar that auto-admits all registered participants
response = create_webinar(
    userid="host123",
    instanceid=1,
    subject="Product Launch 2024",
    start_time="1609459200",
    end_time="1609462800",
    admission_type=0,  # Auto admit
    enable_qa=True
)
```

### Use Case 2: Exclusive Webinar with Manual Approval

```python
# Create a webinar requiring host approval for each registration
response = create_webinar(
    userid="host123",
    instanceid=1,
    subject="Executive Briefing",
    start_time="1609459200",
    end_time="1609462800",
    admission_type=1,  # Need approval
    panelists=[
        {"userid": "speaker1"},
        {"userid": "speaker2"}
    ]
)

# Configure registration with custom questions
update_registration_config(
    meeting_id=response["meeting_id"],
    operator_id="host123",
    operator_id_type=1,
    instanceid=1,
    enroll_config={
        "approval_type": 1,
        "is_collect_question": True,
        "enroll_question_list": [
            {
                "question_title": "Company Name",
                "is_required": True,
                "question_type": 1
            }
        ]
    }
)

# Approve specific registrations
approve_registration(
    meeting_id=response["meeting_id"],
    operator_id="host123",
    operator_id_type=1,
    instanceid=1,
    enroll_id_list=["enroll_001", "enroll_002"],
    action=1  # Approve
)
```

### Use Case 3: Rescheduling a Webinar

```python
# Modify webinar time
modify_webinar(
    meeting_id="123456789012345678",
    userid="host123",
    instanceid=1,
    start_time="1609545600",  # New start time
    end_time="1609549200"     # New end time
)
```

---

## Additional Resources

- [Tencent Meeting Official Documentation](https://cloud.tencent.com/document/product/1095)
- [API Authentication Guide](tencent-meeting-auth skill)
- [Best Practices for Webinar Management](https://cloud.tencent.com/document/product/1095/best-practices)
