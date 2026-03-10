---
name: tencent-meeting-webinar
description: Tencent Meeting webinar (网络研讨会) management - create, modify, query, and cancel webinars. Manage webinar registration configuration and approval. Use when users want to host webinars, online seminars, large-scale presentations with audience registration. Triggers on "webinar", "网络研讨会", "online seminar", "webinar registration", "panelist management".
---

# Tencent Meeting Webinar

## Overview

This skill provides comprehensive webinar management capabilities for Tencent Meeting (腾讯会议). Webinars are specialized online events designed for large-scale presentations, product launches, training sessions, and seminars where presenters (hosts and panelists) deliver content to a larger audience. Unlike regular meetings, webinars support advanced features like registration management, Q&A sessions, and role-based access control.

## Quick Start

### Prerequisites

Before using this skill, ensure you have:

1. **Authentication Setup**: The `tencent-meeting-auth` skill must be configured with your API credentials:
   - `TENCENT_MEETING_SECRET_ID`
   - `TENCENT_MEETING_SECRET_KEY`
   - `TENCENT_MEETING_APP_ID`

2. **Python Environment**: Python 3.6+ with required dependencies

### Basic Workflow

**1. Create a Webinar**

```python
import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-webinar/scripts")
from api import create_webinar

# Create a public webinar with auto-admission
response = create_webinar(
    userid="your_user_id",
    instanceid=1,  # 1=PC, 2=Mac, 5=Web
    subject="Product Launch 2024",
    start_time="1709200800",  # Unix timestamp in seconds
    end_time="1709204400",
    description="Annual product launch event",
    admission_type=0,  # 0=auto admit, 1=need approval
    enable_qa=True
)

print(f"Webinar created! Meeting ID: {response['meeting_id']}")
print(f"Join URL: {response['join_url']}")
```

**2. Add Hosts and Panelists**

```python
# Create webinar with designated speakers
response = create_webinar(
    userid="organizer_id",
    instanceid=1,
    subject="Executive Briefing",
    start_time="1709200800",
    end_time="1709204400",
    hosts=[
        {"userid": "host1_id"},
        {"userid": "host2_id"}
    ],
    panelists=[
        {"userid": "speaker1_id"},
        {"userid": "speaker2_id"},
        {"userid": "speaker3_id"}
    ]
)
```

**3. Configure Registration**

```python
from api import update_registration_config

# Set up custom registration form
update_registration_config(
    meeting_id="123456789012345678",
    operator_id="your_user_id",
    operator_id_type=1,
    instanceid=1,
    enroll_config={
        "approval_type": 1,  # Manual approval
        "is_collect_question": True,
        "enroll_question_list": [
            {
                "question_title": "Company Name",
                "is_required": True,
                "question_type": 1  # Text input
            },
            {
                "question_title": "Job Title",
                "is_required": True,
                "question_type": 1
            },
            {
                "question_title": "How did you hear about this webinar?",
                "is_required": False,
                "question_type": 2,  # Single choice
                "option_list": [
                    "Social Media",
                    "Email",
                    "Website",
                    "Friend/Colleague"
                ]
            }
        ]
    }
)
```

**4. Approve Registrations**

```python
from api import approve_registration

# Approve specific registration applications
approve_registration(
    meeting_id="123456789012345678",
    operator_id="your_user_id",
    operator_id_type=1,
    instanceid=1,
    enroll_id_list=["enroll_001", "enroll_002", "enroll_003"],
    action=1  # 1=approve, 2=reject
)
```

**5. Query Webinar Details**

```python
from api import query_webinar

# Get webinar information
details = query_webinar(
    meeting_id="123456789012345678",
    operator_id="your_user_id",
    operator_id_type=1,
    instanceid=1
)

print(f"Subject: {details['subject']}")
print(f"Start Time: {details['start_time']}")
print(f"Registration Count: {details['enroll_count']}")
```

**6. Modify Webinar**

```python
from api import modify_webinar

# Reschedule webinar
modify_webinar(
    meeting_id="123456789012345678",
    userid="your_user_id",
    instanceid=1,
    start_time="1709287200",  # New start time
    end_time="1709290800"     # New end time
)
```

**7. Cancel Webinar**

```python
from api import cancel_webinar

# Cancel the webinar
cancel_webinar(
    meeting_id="123456789012345678",
    userid="your_user_id",
    instanceid=1,
    reason_code=1  # 1=host cancelled
)
```

## Common Use Cases

### Use Case 1: Public Product Launch

Scenario: Host a public webinar for a product launch with automatic admission.

```python
# Step 1: Create webinar
response = create_webinar(
    userid="marketing_team_id",
    instanceid=5,  # Web
    subject="Introducing Our New Product Line",
    start_time="1709294400",
    end_time="1709298000",
    description="Join us for the exclusive launch of our latest innovations",
    admission_type=0,  # Auto admit
    enable_qa=True,
    panelists=[
        {"userid": "ceo_id"},
        {"userid": "product_manager_id"}
    ]
)

# Step 2: Share the join URL
print(f"Share this link: {response['join_url']}")
```

### Use Case 2: Exclusive Training Session

Scenario: Internal training session requiring approval for external participants.

```python
# Step 1: Create webinar with approval required
response = create_webinar(
    userid="hr_team_id",
    instanceid=1,
    subject="Leadership Training Workshop",
    start_time="1709380800",
    end_time="1709391600",
    admission_type=1,  # Need approval
    hosts=[{"userid": "trainer_id"}]
)

meeting_id = response["meeting_id"]

# Step 2: Configure registration with custom questions
update_registration_config(
    meeting_id=meeting_id,
    operator_id="hr_team_id",
    operator_id_type=1,
    instanceid=1,
    enroll_config={
        "approval_type": 1,
        "is_collect_question": True,
        "enroll_question_list": [
            {
                "question_title": "Employee ID",
                "is_required": True,
                "question_type": 1
            },
            {
                "question_title": "Department",
                "is_required": True,
                "question_type": 1
            }
        ]
    }
)

# Step 3: Review and approve registrations
# (After receiving applications)
approve_registration(
    meeting_id=meeting_id,
    operator_id="hr_team_id",
    operator_id_type=1,
    instanceid=1,
    enroll_id_list=["enroll_123", "enroll_124"],
    action=1  # Approve
)
```

### Use Case 3: Multi-Speaker Conference

Scenario: Large conference with multiple speakers and panelists.

```python
# Create conference with multiple hosts and panelists
response = create_webinar(
    userid="event_organizer_id",
    instanceid=1,
    subject="Tech Innovation Summit 2024",
    start_time="1709510400",
    end_time="1709528400",  # 5-hour event
    description="Annual summit featuring industry leaders and innovators",
    admission_type=0,
    enable_qa=True,
    hosts=[
        {"userid": "moderator1_id"},
        {"userid": "moderator2_id"}
    ],
    panelists=[
        {"userid": "keynote_speaker1_id"},
        {"userid": "keynote_speaker2_id"},
        {"userid": "panel1_expert1_id"},
        {"userid": "panel1_expert2_id"},
        {"userid": "panel2_expert1_id"},
        {"userid": "panel2_expert2_id"}
    ]
)

# Later: Add more panelists if needed
modify_webinar(
    meeting_id=response["meeting_id"],
    userid="event_organizer_id",
    instanceid=1,
    panelists=[
        # Include all existing panelists plus new ones
        {"userid": "keynote_speaker1_id"},
        {"userid": "keynote_speaker2_id"},
        # ... existing panelists ...
        {"userid": "panel3_expert1_id"}  # New addition
    ]
)
```

## API Functions Reference

### Core Webinar Management

| Function | Purpose | Key Parameters |
|----------|---------|----------------|
| `create_webinar()` | Create a new webinar | userid, subject, start_time, end_time |
| `modify_webinar()` | Update webinar settings | meeting_id, userid, optional fields |
| `query_webinar()` | Get webinar details | meeting_id, operator_id |
| `cancel_webinar()` | Cancel a webinar | meeting_id, userid, reason_code |

### Registration Management

| Function | Purpose | Key Parameters |
|----------|---------|----------------|
| `get_registration_config()` | Retrieve registration settings | meeting_id, operator_id |
| `update_registration_config()` | Configure registration form | meeting_id, enroll_config |
| `approve_registration()` | Approve/reject registrations | meeting_id, enroll_id_list, action |

## Key Concepts

### Roles in Webinars

- **Host**: Full control over webinar settings, can manage participants, start/end webinar
- **Panelist**: Can present and share screen, but cannot manage settings
- **Attendee**: View-only participants, can interact via Q&A if enabled

### Admission Types

- **Type 0 (Auto Admit)**: Registered participants join directly without approval
- **Type 1 (Need Approval)**: Host must manually approve each registration

### Registration Questions

Three question types are supported:
1. **Text Input** (type=1): Open-ended text responses
2. **Single Choice** (type=2): Select one option from a list
3. **Multiple Choice** (type=3): Select multiple options from a list

### Device Types (instanceid)

Use the appropriate device type for your application:
- 1 = PC
- 2 = Mac
- 3 = Android
- 4 = iOS
- 5 = Web (recommended for web applications)
- 6 = iPad
- 7 = Android Pad
- 8 = Mini Program

## Best Practices

### Planning Your Webinar

1. **Set Clear Objectives**: Define the purpose and expected outcomes
2. **Test Registration Flow**: Create a test webinar and go through the registration process
3. **Schedule Appropriately**: Ensure sufficient time between creation and start time
4. **Choose the Right Admission Type**:
   - Public events → Auto admit (type=0)
   - Private/VIP events → Need approval (type=1)

### Managing Speakers

1. **Designate Hosts Early**: Add hosts when creating the webinar
2. **Brief Panelists**: Ensure panelists understand their role (can present but not manage)
3. **Prepare Backup Hosts**: Add multiple hosts in case of technical issues

### Registration Configuration

1. **Keep Forms Short**: 3-5 questions maximum for better completion rates
2. **Mark Critical Fields Required**: Only require essential information
3. **Use Choice Questions**: Single/multiple choice for better data analysis
4. **Test the Form**: Complete a test registration before going live

### Day-of-Event Operations

1. **Monitor Registrations**: Check registration count regularly
2. **Approve Promptly**: Process approvals quickly if using manual approval
3. **Have a Backup Plan**: Know how to cancel or reschedule if needed
4. **Enable Q&A**: Encourage engagement with enable_qa=True

### Error Handling

```python
try:
    response = create_webinar(
        userid="user123",
        instanceid=1,
        subject="My Webinar",
        start_time="1709200800",
        end_time="1709204400"
    )
except Exception as e:
    print(f"Error creating webinar: {e}")
    # Log error details
    # Implement retry logic if appropriate
```

## Time Format Guidelines

Always use Unix timestamps in seconds (not milliseconds):

```python
import time
from datetime import datetime, timedelta

# Get current timestamp
current_time = int(time.time())

# Schedule for tomorrow at 2 PM
tomorrow_2pm = datetime.now().replace(hour=14, minute=0, second=0) + timedelta(days=1)
start_time = str(int(tomorrow_2pm.timestamp()))

# End 2 hours later
end_time = str(int((tomorrow_2pm + timedelta(hours=2)).timestamp()))

create_webinar(
    userid="user123",
    instanceid=1,
    subject="Tomorrow's Webinar",
    start_time=start_time,
    end_time=end_time
)
```

## Troubleshooting

### Common Issues

**Issue**: "Meeting not found" error
- **Solution**: Verify the meeting_id is correct and the webinar hasn't been cancelled

**Issue**: "Permission denied" error
- **Solution**: Ensure the operator has permission to manage the webinar

**Issue**: Cannot modify webinar
- **Solution**: Check if webinar has already started or ended (cannot modify)

**Issue**: Registration not working
- **Solution**: Ensure registration is enabled and configured properly

**Issue**: Authentication failed
- **Solution**: Verify tencent-meeting-auth skill is properly configured

## Resources

### Scripts
- `/scripts/api.py` - Python functions for all webinar operations

### References
- `/references/api-docs.md` - Complete API documentation with examples

### Related Skills
- `tencent-meeting-auth` - Required for API authentication

## Rate Limits

Be aware of API rate limits:
- Maximum 20 requests per second per App ID
- Maximum 100 webinars created per day
- Implement exponential backoff for rate limit errors

## Additional Notes

- Webinar duration should be between 15 minutes and 24 hours
- Registration URLs remain valid until the webinar starts
- Cancelled webinars cannot be reactivated (create a new one instead)
- Q&A feature requires enable_qa=True at creation time
- Host and panelist roles can be modified before the webinar starts
