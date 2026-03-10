#!/usr/bin/env python3
"""
Tencent Meeting MRA (Meeting Room Connector / 会议室连接器) API wrapper.

This module provides functions to interact with Tencent Meeting's MRA endpoints,
enabling management of H.323/SIP meeting room connectors.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def query_mra_status(meeting_id, operator_id, operator_id_type=1):
    """
    Query MRA connection status for a meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator ID (user ID)
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 3=ms_open_id). Default: 1

    Returns:
        dict: MRA status information including connection state and details

    Example:
        status = query_mra_status("1234567890", "user123")
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    response = client.get(f"/v1/mra/{meeting_id}/status", params=params)
    return response


def switch_layout(meeting_id, operator_id, layout_type, operator_id_type=1):
    """
    Switch the default video layout for MRA.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator ID (user ID)
        layout_type (int): Layout type to switch to
            - 1: Gallery view (宫格视图)
            - 2: Speaker view (演讲者视图)
            - 3: Floating window view (浮窗视图)
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 3=ms_open_id). Default: 1

    Returns:
        dict: Response confirming layout switch

    Example:
        result = switch_layout("1234567890", "user123", 1)  # Switch to gallery view
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "layout_type": layout_type
    }

    response = client.put(f"/v1/mra/{meeting_id}/layout", json=body)
    return response


def set_raise_hand(meeting_id, operator_id, ms_open_id, action, operator_id_type=1):
    """
    Set raise hand action for an MRA participant.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator ID (user ID)
        ms_open_id (str): MRA participant's ms_open_id
        action (int): Action to perform
            - 1: Raise hand (举手)
            - 2: Lower hand (放下手)
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 3=ms_open_id). Default: 1

    Returns:
        dict: Response confirming the raise hand action

    Example:
        result = set_raise_hand("1234567890", "user123", "mra_participant_id", 1)  # Raise hand
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "ms_open_id": ms_open_id,
        "action": action
    }

    response = client.post(f"/v1/mra/{meeting_id}/raise-hand", json=body)
    return response


def call_mra(meeting_id, operator_id, dial_string, action, operator_id_type=1):
    """
    Call or hang up an MRA device.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator ID (user ID)
        dial_string (str): MRA device dial string (H.323/SIP address)
        action (int): Action to perform
            - 1: Call (呼叫)
            - 2: Hang up (挂断)
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 3=ms_open_id). Default: 1

    Returns:
        dict: Response confirming the call/hangup action

    Example:
        # Call an MRA device
        result = call_mra("1234567890", "user123", "room001@example.com", 1)

        # Hang up an MRA device
        result = call_mra("1234567890", "user123", "room001@example.com", 2)
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "dial_string": dial_string,
        "action": action
    }

    response = client.post(f"/v1/mra/{meeting_id}/call", json=body)
    return response


if __name__ == "__main__":
    import json

    # Example usage
    print("Tencent Meeting MRA API Module")
    print("Import this module to use MRA management functions:")
    print("  - query_mra_status()")
    print("  - switch_layout()")
    print("  - set_raise_hand()")
    print("  - call_mra()")
