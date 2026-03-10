#!/usr/bin/env python3
"""
Tencent Meeting PSTN (电话管理) API Functions

This module provides Python functions for managing phone calls in Tencent Meeting,
including batch outbound calling, querying call status, and exporting call details.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient
from typing import List, Dict, Any, Optional


def batch_outbound_call(
    meeting_id: str,
    operator_id: str,
    operator_id_type: int,
    phone_numbers: List[Dict[str, str]],
    client: Optional[TencentMeetingClient] = None
) -> Dict[str, Any]:
    """
    Batch outbound call to multiple phone numbers.

    Args:
        meeting_id: Meeting ID
        operator_id: Operator ID (user ID making the call)
        operator_id_type: Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        phone_numbers: List of phone number dictionaries, each containing:
            - area: Area code (e.g., "86" for China)
            - phone: Phone number
            - extension_code: Extension code (optional)
        client: Optional TencentMeetingClient instance

    Returns:
        API response containing call results

    Example:
        >>> phone_numbers = [
        ...     {"area": "86", "phone": "13800138000"},
        ...     {"area": "86", "phone": "13900139000", "extension_code": "123"}
        ... ]
        >>> result = batch_outbound_call(
        ...     meeting_id="1234567890",
        ...     operator_id="user123",
        ...     operator_id_type=1,
        ...     phone_numbers=phone_numbers
        ... )
    """
    if client is None:
        client = TencentMeetingClient()

    endpoint = f"/v1/meetings/{meeting_id}/phone/callout"
    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "phone_numbers": phone_numbers
    }

    return client.post(endpoint, json=body)


def query_call_status(
    meeting_id: str,
    operator_id: str,
    operator_id_type: int,
    client: Optional[TencentMeetingClient] = None
) -> Dict[str, Any]:
    """
    Query the status of outbound calls.

    Args:
        meeting_id: Meeting ID
        operator_id: Operator ID (user ID who made the calls)
        operator_id_type: Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        client: Optional TencentMeetingClient instance

    Returns:
        API response containing list of call statuses

    Example:
        >>> result = query_call_status(
        ...     meeting_id="1234567890",
        ...     operator_id="user123",
        ...     operator_id_type=1
        ... )
    """
    if client is None:
        client = TencentMeetingClient()

    endpoint = f"/v1/meetings/{meeting_id}/phone/callout"
    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.get(endpoint, params=params)


def query_pstn_ms_open_id(
    meeting_id: str,
    operator_id: str,
    operator_id_type: int,
    phone: str,
    client: Optional[TencentMeetingClient] = None
) -> Dict[str, Any]:
    """
    Query the ms_open_id for a PSTN participant.

    Args:
        meeting_id: Meeting ID
        operator_id: Operator ID
        operator_id_type: Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        phone: Phone number to query
        client: Optional TencentMeetingClient instance

    Returns:
        API response containing the ms_open_id for the phone participant

    Example:
        >>> result = query_pstn_ms_open_id(
        ...     meeting_id="1234567890",
        ...     operator_id="user123",
        ...     operator_id_type=1,
        ...     phone="13800138000"
        ... )
    """
    if client is None:
        client = TencentMeetingClient()

    endpoint = f"/v1/meetings/{meeting_id}/phone/ms-open-id"
    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "phone": phone
    }

    return client.get(endpoint, params=params)


def export_call_details(
    meeting_id: str,
    operator_id: str,
    operator_id_type: int,
    start_time: str,
    end_time: str,
    client: Optional[TencentMeetingClient] = None
) -> Dict[str, Any]:
    """
    Export call detail records for a meeting.

    Args:
        meeting_id: Meeting ID
        operator_id: Operator ID
        operator_id_type: Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        start_time: Start time in Unix timestamp (seconds)
        end_time: End time in Unix timestamp (seconds)
        client: Optional TencentMeetingClient instance

    Returns:
        API response containing call detail records

    Example:
        >>> result = export_call_details(
        ...     meeting_id="1234567890",
        ...     operator_id="user123",
        ...     operator_id_type=1,
        ...     start_time="1640000000",
        ...     end_time="1640086400"
        ... )
    """
    if client is None:
        client = TencentMeetingClient()

    endpoint = f"/v1/meetings/{meeting_id}/phone/call-detail"
    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "start_time": start_time,
        "end_time": end_time
    }

    return client.get(endpoint, params=params)


if __name__ == "__main__":
    # Example usage
    print("Tencent Meeting PSTN API Functions")
    print("Import this module to use the functions:")
    print("  - batch_outbound_call()")
    print("  - query_call_status()")
    print("  - query_pstn_ms_open_id()")
    print("  - export_call_details()")
