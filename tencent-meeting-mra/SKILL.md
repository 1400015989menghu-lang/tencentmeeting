---
name: tencent-meeting-mra
description: Tencent Meeting MRA (Meeting Room Connector / 会议室连接器) management - query MRA connection status, switch video layouts, control raise-hand actions, and initiate/terminate MRA calls. Use when users need to manage H.323/SIP room connectors in meetings. Triggers on "MRA", "meeting room connector", "会议室连接器", "H.323", "SIP", "MRA layout", "MRA call".
---

# Tencent Meeting MRA

## Overview

This skill provides comprehensive management of Tencent Meeting MRA (Meeting Room Connector / 会议室连接器) devices, enabling seamless integration of H.323 and SIP-based hardware video conferencing endpoints with Tencent Meeting cloud meetings. You can query connection status, control video layouts, manage participant interactions, and initiate or terminate MRA calls programmatically.

## Quick Start

### Prerequisites

This skill requires the **tencent-meeting-auth** skill for authentication. Ensure you have:
- Tencent Meeting API credentials (SecretId and SecretKey)
- The `tencent-meeting-auth` skill installed
- Python 3.6 or higher

### Basic Usage Examples

#### 1. Check MRA Device Status

```python
from scripts.api import query_mra_status

# Query current MRA connection status
status = query_mra_status(
    meeting_id="1234567890",
    operator_id="your_user_id"
)

print(f"Connected devices: {len(status['mra_devices'])}")
for device in status['mra_devices']:
    print(f"Device: {device['dial_string']}, Status: {device['connection_status']}")
```

#### 2. Call an MRA Device

```python
from scripts.api import call_mra

# Connect a conference room to the meeting
result = call_mra(
    meeting_id="1234567890",
    operator_id="your_user_id",
    dial_string="conferenceroom@company.com",  # SIP URI
    action=1  # 1 = Call, 2 = Hang up
)

# Or connect via H.323 IP address
result = call_mra(
    meeting_id="1234567890",
    operator_id="your_user_id",
    dial_string="192.168.1.100",
    action=1
)
```

#### 3. Switch Video Layout

```python
from scripts.api import switch_layout

# Switch to gallery view (grid layout)
result = switch_layout(
    meeting_id="1234567890",
    operator_id="your_user_id",
    layout_type=1  # 1=Gallery, 2=Speaker, 3=Floating
)

# Switch to speaker view for presentations
result = switch_layout(
    meeting_id="1234567890",
    operator_id="your_user_id",
    layout_type=2
)
```

#### 4. Manage Raise Hand

```python
from scripts.api import set_raise_hand

# Raise hand for an MRA participant
result = set_raise_hand(
    meeting_id="1234567890",
    operator_id="your_user_id",
    ms_open_id="mra_participant_id",
    action=1  # 1=Raise hand, 2=Lower hand
)
```

---

## Function Reference

### `query_mra_status(meeting_id, operator_id, operator_id_type=1)`

Query the connection status of all MRA devices in a meeting.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 3=ms_open_id)

**Returns:** Dictionary containing MRA device status information

**Example:**
```python
status = query_mra_status("1234567890", "user123")
```

---

### `switch_layout(meeting_id, operator_id, layout_type, operator_id_type=1)`

Switch the video layout for MRA devices in the meeting.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `layout_type` (int): Layout type
  - `1` - Gallery view (宫格视图)
  - `2` - Speaker view (演讲者视图)
  - `3` - Floating window view (浮窗视图)
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 3=ms_open_id)

**Returns:** Dictionary confirming layout change

**Example:**
```python
result = switch_layout("1234567890", "user123", 1)  # Gallery view
```

---

### `set_raise_hand(meeting_id, operator_id, ms_open_id, action, operator_id_type=1)`

Control the raise hand status for an MRA participant.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `ms_open_id` (str): MRA participant's ms_open_id
- `action` (int): Action to perform
  - `1` - Raise hand (举手)
  - `2` - Lower hand (放下手)
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 3=ms_open_id)

**Returns:** Dictionary confirming the action

**Example:**
```python
result = set_raise_hand("1234567890", "user123", "mra_001", 1)  # Raise
```

---

### `call_mra(meeting_id, operator_id, dial_string, action, operator_id_type=1)`

Initiate a call to or hang up an MRA device.

**Parameters:**
- `meeting_id` (str): Meeting ID
- `operator_id` (str): Operator user ID
- `dial_string` (str): MRA device dial string (H.323/SIP address)
- `action` (int): Action to perform
  - `1` - Call (呼叫)
  - `2` - Hang up (挂断)
- `operator_id_type` (int): ID type (1=userid, 2=open_id, 3=ms_open_id)

**Returns:** Dictionary confirming the call/hangup action

**Example:**
```python
# Call
result = call_mra("1234567890", "user123", "room@company.com", 1)
# Hang up
result = call_mra("1234567890", "user123", "room@company.com", 2)
```

---

## Common Workflows

### Complete MRA Connection Flow

```python
from scripts.api import call_mra, query_mra_status, switch_layout
import time

meeting_id = "1234567890"
operator_id = "user123"
room_address = "conferenceroom@company.com"

# Step 1: Initiate call to conference room
print("Calling conference room...")
call_mra(meeting_id, operator_id, room_address, 1)

# Step 2: Wait for connection
time.sleep(5)

# Step 3: Verify connection
status = query_mra_status(meeting_id, operator_id)
connected = any(
    d['dial_string'] == room_address and d['connection_status'] == 1
    for d in status['mra_devices']
)

if connected:
    print("Conference room connected successfully!")

    # Step 4: Set optimal layout
    switch_layout(meeting_id, operator_id, 1)  # Gallery view
    print("Layout set to gallery view")
else:
    print("Connection failed or still connecting")
```

### Managing Multiple MRA Devices

```python
from scripts.api import query_mra_status, call_mra

meeting_id = "1234567890"
operator_id = "user123"

# List all connected devices
status = query_mra_status(meeting_id, operator_id)
print(f"Total MRA devices: {len(status['mra_devices'])}")

for device in status['mra_devices']:
    print(f"- {device['dial_string']}: Status {device['connection_status']}")

    # Disconnect any failed devices
    if device['connection_status'] == 4:  # Failed
        print(f"  Disconnecting failed device: {device['dial_string']}")
        call_mra(meeting_id, operator_id, device['dial_string'], 2)
```

### Dynamic Layout Management

```python
from scripts.api import switch_layout, query_mra_status

meeting_id = "1234567890"
operator_id = "user123"

# Check number of participants
status = query_mra_status(meeting_id, operator_id)
device_count = len(status['mra_devices'])

# Choose layout based on participant count
if device_count <= 2:
    # Speaker view for small meetings
    switch_layout(meeting_id, operator_id, 2)
    print("Using speaker view (2 or fewer devices)")
elif device_count <= 9:
    # Gallery view for medium meetings
    switch_layout(meeting_id, operator_id, 1)
    print("Using gallery view (3-9 devices)")
else:
    # Floating view for large meetings
    switch_layout(meeting_id, operator_id, 3)
    print("Using floating view (10+ devices)")
```

---

## Best Practices

### 1. Connection Management
- Always verify MRA status before performing operations
- Allow 3-5 seconds after initiating a call before checking status
- Implement retry logic for failed connections

### 2. Layout Selection
- **Gallery view (1)**: Best for 3-9 participants, shows everyone equally
- **Speaker view (2)**: Best for presentations or 1-2 active speakers
- **Floating view (3)**: Best for large meetings (10+ participants)

### 3. Error Handling
Always wrap API calls in try-except blocks:

```python
try:
    result = call_mra(meeting_id, operator_id, dial_string, 1)
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
    # Implement retry or fallback logic
```

### 4. Dial String Formats
- **H.323**: Use IP addresses or hostnames
  - `"192.168.1.100"`
  - `"room001.company.local"`
- **SIP**: Use proper SIP URI format
  - `"room001@company.com"`
  - `"sip:conferenceroom@domain.com"`

---

## Troubleshooting

### Connection Issues
- Verify network connectivity between Tencent Meeting and MRA device
- Check dial string format (H.323 vs SIP)
- Ensure firewall rules allow H.323/SIP traffic
- Verify MRA device is powered on and registered

### Layout Not Changing
- Confirm operator has permissions to change layouts
- Check if meeting is in progress (some layouts require active meeting)
- Verify MRA devices support the selected layout type

### API Authentication Errors
- Ensure `tencent-meeting-auth` skill is properly configured
- Verify SecretId and SecretKey are correct
- Check API rate limits and quota

---

## Additional Resources

For detailed API specifications, parameter descriptions, and advanced usage, see:
- `/home/node/.claude/skills/tencent-meeting-mra/references/api-docs.md`

For authentication setup:
- See the `tencent-meeting-auth` skill documentation
