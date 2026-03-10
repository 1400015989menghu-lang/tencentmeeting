---
name: tencent-meeting-recording
description: Tencent Meeting recording management - query recording lists, get playback/download URLs, delete recordings, manage sharing permissions, and access smart meeting summaries. Use when users need recording links, download recordings, manage recording access, or get AI-generated meeting minutes. Triggers on "recording", "playback", "download recording", "meeting minutes", "smart summary", "recording share", "recording permission".
---

# Tencent Meeting Recording Management

## Overview

This skill provides comprehensive management of Tencent Meeting cloud recordings through Python functions that wrap the official API. It enables you to:

- Query and list recordings within date ranges
- Get playback and download URLs for recordings
- Delete recordings permanently
- Manage recording sharing settings (enable/disable, password protection, expiration)
- Access AI-generated smart meeting summaries and minutes

All functions automatically handle authentication using the `tencent-meeting-auth` skill.

## Quick Start

### Prerequisites

Ensure the `tencent-meeting-auth` skill is configured with valid credentials (SecretId and SecretKey).

### Example 1: List Recent Recordings

```python
import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-recording/scripts")
from api import list_recordings
import time

# Get all recordings from the last 7 days
end_time = int(time.time())
start_time = end_time - (7 * 24 * 60 * 60)

result = list_recordings(
    operator_id="your_user_id",
    operator_id_type=1,  # 1=user_id, 2=open_id
    start_time=start_time,
    end_time=end_time,
    page=1,
    page_size=20
)

print(f"Found {result['total_count']} recordings")
for meeting in result['record_meetings']:
    print(f"- {meeting['subject']} ({meeting['meeting_id']})")
```

### Example 2: Get Recording Download Link

```python
from api import get_recording_address

result = get_recording_address(
    meeting_record_id="rec_abc123",
    operator_id="your_user_id",
    operator_id_type=1
)

for record in result['record_files']:
    print(f"View online: {record['view_address']}")
    print(f"Download: {record['download_address']}")
    print(f"Audio only: {record['audio_address']}")
```

### Example 3: Share Recording with Password

```python
from api import update_sharing_settings
import time

# Enable sharing with password, expires in 7 days
expire_time = int(time.time()) + (7 * 24 * 60 * 60)

sharing_config = {
    "enable_sharing": True,
    "sharing_auth_mode": 0,  # 0=password, 1=no password, 2=enterprise only
    "sharing_password": "meeting2024",
    "sharing_expire": expire_time
}

result = update_sharing_settings(
    meeting_record_id="rec_abc123",
    sharing_config=sharing_config,
    operator_id="your_user_id",
    operator_id_type=1
)

print(f"Share URL: {result['sharing_url']}")
print(f"Password: meeting2024")
```

### Example 4: Get AI Meeting Summary

```python
from api import get_smart_summary

result = get_smart_summary(
    meeting_record_id="rec_abc123",
    operator_id="your_user_id",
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

## Function Reference

### 1. list_recordings()

Query recordings within a time range with optional filters.

**Parameters:**
- `operator_id` (string, required): User ID or open ID
- `operator_id_type` (int, required): 1=user_id, 2=open_id
- `start_time` (int, required): Start time (Unix timestamp in seconds)
- `end_time` (int, required): End time (Unix timestamp in seconds)
- `page` (int, optional): Page number (default: 1)
- `page_size` (int, optional): Records per page (default: 20, max: 50)
- `meeting_id` (string, optional): Filter by meeting ID
- `meeting_code` (string, optional): Filter by meeting code
- `media_set_type` (int, optional): 0=all, 1=video only, 2=audio only
- `query_record_type` (int, optional): 0=all, 1=cloud recordings only

**Returns:** Dictionary with `total_count`, `current_page`, `current_size`, and `record_meetings` array.

### 2. get_recording_address()

Get playback, download, and audio-only URLs for a recording.

**Parameters:**
- `meeting_record_id` (string, required): Recording ID
- `operator_id` (string, required): User ID or open ID
- `operator_id_type` (int, required): 1=user_id, 2=open_id
- `page` (int, optional): Page number (default: 1)
- `page_size` (int, optional): Records per page (default: 20, max: 50)

**Returns:** Dictionary with `meeting_id`, `subject`, and `record_files` array containing `view_address`, `download_address`, and `audio_address`.

### 3. delete_recording()

Permanently delete a recording file.

**Parameters:**
- `record_file_id` (string, required): Recording file ID to delete
- `operator_id` (string, required): User ID or open ID
- `operator_id_type` (int, required): 1=user_id, 2=open_id
- `meeting_id` (string, required): Meeting ID

**Returns:** Dictionary with `code` and `message` confirming deletion.

**Warning:** This action is irreversible. Deleted recordings cannot be recovered.

### 4. update_sharing_settings()

Configure recording sharing permissions.

**Parameters:**
- `meeting_record_id` (string, required): Recording ID
- `sharing_config` (dict, required): Sharing configuration object
  - `enable_sharing` (bool, required): Enable/disable sharing
  - `sharing_auth_mode` (int, optional): 0=password, 1=no password, 2=enterprise only
  - `sharing_password` (string, optional): Password (required if auth_mode=0)
  - `sharing_expire` (int, optional): Expiration time (Unix timestamp)
- `operator_id` (string, optional): User ID or open ID
- `operator_id_type` (int, optional): 1=user_id, 2=open_id

**Returns:** Dictionary with `sharing_url` if sharing is enabled.

### 5. get_smart_summary()

Retrieve AI-generated meeting summary with key points and action items.

**Parameters:**
- `meeting_record_id` (string, required): Recording ID
- `operator_id` (string, required): User ID or open ID
- `operator_id_type` (int, required): 1=user_id, 2=open_id

**Returns:** Dictionary with `summary` object containing:
- `overview`: High-level meeting summary
- `key_points`: Array of important discussion points
- `action_items`: Array of action items with descriptions, owners, and due dates
- `participants`: List of meeting attendees
- `transcript`: Full meeting transcript
- `chapters`: Timeline chapters with titles and timestamps

## Common Workflows

### Workflow 1: Export All Recordings to CSV

```python
from api import list_recordings, get_recording_address
import time
import csv

# Get all recordings from last 30 days
end_time = int(time.time())
start_time = end_time - (30 * 24 * 60 * 60)

recordings = list_recordings(
    operator_id="your_user_id",
    operator_id_type=1,
    start_time=start_time,
    end_time=end_time,
    page_size=50
)

# Export to CSV
with open('recordings.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Meeting ID', 'Subject', 'Date', 'Download URL'])

    for meeting in recordings['record_meetings']:
        for record_file in meeting['record_files']:
            addresses = get_recording_address(
                meeting_record_id=record_file['record_file_id'],
                operator_id="your_user_id",
                operator_id_type=1
            )

            record_date = time.strftime(
                '%Y-%m-%d',
                time.localtime(record_file['record_start_time'])
            )

            writer.writerow([
                meeting['meeting_id'],
                meeting['subject'],
                record_date,
                addresses['record_files'][0]['download_address']
            ])

print("Export complete: recordings.csv")
```

### Workflow 2: Automated Meeting Report Generation

```python
from api import list_recordings, get_smart_summary
import time

def generate_meeting_report(meeting_id):
    # Find the recording
    recordings = list_recordings(
        operator_id="your_user_id",
        operator_id_type=1,
        meeting_id=meeting_id,
        start_time=int(time.time()) - (30 * 24 * 60 * 60),
        end_time=int(time.time())
    )

    if not recordings['record_meetings']:
        print(f"No recordings found for meeting {meeting_id}")
        return

    # Get AI summary
    record_file_id = recordings['record_meetings'][0]['record_files'][0]['record_file_id']
    summary = get_smart_summary(
        meeting_record_id=record_file_id,
        operator_id="your_user_id",
        operator_id_type=1
    )

    # Generate markdown report
    report = f"""# Meeting Report: {summary['subject']}

**Date:** {time.strftime('%Y-%m-%d %H:%M', time.localtime())}

## Overview
{summary['summary']['overview']}

## Key Discussion Points
"""
    for point in summary['summary']['key_points']:
        report += f"- {point}\n"

    report += "\n## Action Items\n"
    for item in summary['summary']['action_items']:
        due_date = time.strftime('%Y-%m-%d', time.localtime(item.get('due_date', 0)))
        report += f"- [ ] {item['description']} (@{item['owner']}) - Due: {due_date}\n"

    report += "\n## Participants\n"
    for participant in summary['summary']['participants']:
        report += f"- {participant['user_name']}\n"

    # Save report
    filename = f"meeting_report_{meeting_id}.md"
    with open(filename, 'w') as f:
        f.write(report)

    print(f"Report saved: {filename}")

# Usage
generate_meeting_report("1234567890")
```

### Workflow 3: Batch Share Recordings

```python
from api import list_recordings, update_sharing_settings
import time

def batch_share_recordings(meeting_codes, password="default123", days_valid=7):
    """Share multiple recordings with the same password"""

    end_time = int(time.time())
    start_time = end_time - (30 * 24 * 60 * 60)
    expire_time = end_time + (days_valid * 24 * 60 * 60)

    sharing_config = {
        "enable_sharing": True,
        "sharing_auth_mode": 0,
        "sharing_password": password,
        "sharing_expire": expire_time
    }

    for meeting_code in meeting_codes:
        recordings = list_recordings(
            operator_id="your_user_id",
            operator_id_type=1,
            meeting_code=meeting_code,
            start_time=start_time,
            end_time=end_time
        )

        if recordings['record_meetings']:
            for meeting in recordings['record_meetings']:
                for record_file in meeting['record_files']:
                    result = update_sharing_settings(
                        meeting_record_id=record_file['record_file_id'],
                        sharing_config=sharing_config,
                        operator_id="your_user_id",
                        operator_id_type=1
                    )

                    print(f"Shared: {meeting['subject']}")
                    print(f"URL: {result['sharing_url']}")
                    print(f"Password: {password}\n")

# Usage
meeting_codes = ["123456789", "987654321", "555666777"]
batch_share_recordings(meeting_codes, password="team2024", days_valid=14)
```

### Workflow 4: Cleanup Old Recordings

```python
from api import list_recordings, delete_recording
import time

def cleanup_old_recordings(days_old=90, dry_run=True):
    """Delete recordings older than specified days"""

    end_time = int(time.time()) - (days_old * 24 * 60 * 60)
    start_time = end_time - (365 * 24 * 60 * 60)  # Look back up to 1 year

    recordings = list_recordings(
        operator_id="your_user_id",
        operator_id_type=1,
        start_time=start_time,
        end_time=end_time,
        page_size=50
    )

    deleted_count = 0
    for meeting in recordings['record_meetings']:
        for record_file in meeting['record_files']:
            record_date = time.strftime(
                '%Y-%m-%d',
                time.localtime(record_file['record_start_time'])
            )

            print(f"{'[DRY RUN] Would delete' if dry_run else 'Deleting'}: "
                  f"{meeting['subject']} from {record_date}")

            if not dry_run:
                delete_recording(
                    record_file_id=record_file['record_file_id'],
                    operator_id="your_user_id",
                    operator_id_type=1,
                    meeting_id=meeting['meeting_id']
                )
                deleted_count += 1

    print(f"\n{'Would delete' if dry_run else 'Deleted'} {deleted_count} recordings")

# First run with dry_run=True to preview
cleanup_old_recordings(days_old=90, dry_run=True)

# Then run for real
# cleanup_old_recordings(days_old=90, dry_run=False)
```

## Important Notes

1. **Time Format**: All timestamps must be Unix timestamps in seconds (not milliseconds)
2. **Operator ID Types**: Always specify correct `operator_id_type`:
   - `1` = user_id (Tencent Meeting user ID)
   - `2` = open_id (third-party integration ID)
3. **Pagination**: Maximum `page_size` is 50. For large result sets, iterate through pages
4. **Recording Availability**: Recordings may take a few minutes to become available after a meeting ends
5. **Smart Summaries**: AI summaries may take several minutes to generate. Not all meetings may have summaries available
6. **Rate Limits**: Respect API rate limits to avoid throttling. Implement appropriate delays between requests
7. **Authentication**: All functions automatically use credentials from the `tencent-meeting-auth` skill
8. **Deletion Warning**: Deleted recordings cannot be recovered. Always verify before deletion
9. **Sharing Security**: Use strong passwords and appropriate expiration times when sharing recordings
10. **Error Handling**: All functions may raise exceptions. Implement try-catch blocks in production code

## Additional Resources

For detailed API documentation including response structures, error codes, and more examples, see:

- `references/api-docs.md` - Comprehensive API documentation with detailed examples
- Tencent Meeting Official API Documentation: https://cloud.tencent.com/document/product/1095

## Troubleshooting

**Authentication Errors (401/403)**
- Verify credentials are configured in `tencent-meeting-auth` skill
- Check that SecretId and SecretKey are valid and not expired
- Ensure operator has permission to access the recordings

**Recording Not Found (404)**
- Verify the meeting_record_id or record_file_id is correct
- Check if recording is still processing (wait a few minutes after meeting ends)
- Confirm operator has access to the meeting's recordings

**Rate Limit Exceeded (429)**
- Implement delays between API calls (e.g., `time.sleep(0.5)`)
- Reduce page_size to make fewer requests
- Consider caching results to minimize API calls

**Empty Results**
- Check that start_time and end_time span the correct date range
- Verify the meeting actually has recordings (not all meetings are recorded)
- Ensure operator_id has permission to view the meetings
