#!/usr/bin/env python3
"""
Tencent Meeting Pre-Meeting Management API Wrapper.

This module provides high-level Python functions for managing Tencent Meeting
pre-meeting operations including creating, modifying, canceling, and querying meetings.

Environment variables required (handled by TencentMeetingClient):
  TENCENT_MEETING_APP_ID
  TENCENT_MEETING_SDK_ID
  TENCENT_MEETING_SECRET_ID
  TENCENT_MEETING_SECRET_KEY

Usage:
    from api import create_meeting, cancel_meeting, modify_meeting, query_meeting_by_id

    # Create a scheduled meeting
    resp = create_meeting(
        userid="user123",
        instanceid=1,
        subject="Team Standup",
        type=0,  # scheduled
        start_time="2026-03-15 10:00:00",
        end_time="2026-03-15 11:00:00"
    )
    print(resp)
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def create_meeting(
    userid,
    instanceid,
    subject,
    type,
    start_time,
    end_time,
    hosts=None,
    invitees=None,
    password=None,
    meeting_type=None,
    settings=None,
    enable_live=None,
    **kwargs
):
    """
    Create a new meeting (scheduled or quick meeting).

    Args:
        userid (str): User ID of the meeting host
        instanceid (int): User terminal device type (1=PC, 2=Mac, 3=Android, etc.)
        subject (str): Meeting subject/title
        type (int): Meeting type - 0=scheduled meeting, 1=quick meeting
        start_time (str): Meeting start time in "YYYY-MM-DD HH:MM:SS" format (seconds rounded down)
        end_time (str): Meeting end time in "YYYY-MM-DD HH:MM:SS" format (seconds rounded down)
        hosts (list, optional): List of host user objects with userid/ms_open_id
        invitees (list, optional): List of invitee user objects (max 300)
        password (str, optional): Meeting password (4-6 digits)
        meeting_type (int, optional): 0=normal, 1=recurring, 5=personal_room_id
        settings (dict, optional): Meeting settings including mute controls, watermarks, etc.
        enable_live (bool, optional): Enable live streaming
        **kwargs: Additional optional parameters supported by the API

    Returns:
        dict: Response containing meeting_number, meeting_id, meeting_code, join_url, etc.

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid,
        "subject": subject,
        "type": type,
        "start_time": start_time,
        "end_time": end_time,
    }

    # Add optional parameters
    if hosts is not None:
        body["hosts"] = hosts
    if invitees is not None:
        body["invitees"] = invitees
    if password is not None:
        body["password"] = password
    if meeting_type is not None:
        body["meeting_type"] = meeting_type
    if settings is not None:
        body["settings"] = settings
    if enable_live is not None:
        body["enable_live"] = enable_live

    # Merge any additional kwargs
    body.update(kwargs)

    return client.request("POST", "/v1/meetings", json_body=body)


def cancel_meeting(
    meetingId,
    userid,
    instanceid,
    reason_code,
    meeting_type=None,
    sub_meeting_id=None,
    reason_detail=None,
    **kwargs
):
    """
    Cancel an existing meeting.

    Args:
        meetingId (str): Meeting ID (unique identifier)
        userid (str): User ID of the operator
        instanceid (int): User terminal device type
        reason_code (int): Cancellation reason code (1-5, see docs for meanings)
        meeting_type (int, optional): 0=normal, 1=recurring, 5=personal_room_id
        sub_meeting_id (str, optional): Sub-meeting ID for recurring meetings
        reason_detail (str, optional): Detailed cancellation reason
        **kwargs: Additional optional parameters

    Returns:
        dict: Response confirming cancellation

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid,
        "reason_code": reason_code,
    }

    if meeting_type is not None:
        body["meeting_type"] = meeting_type
    if sub_meeting_id is not None:
        body["sub_meeting_id"] = sub_meeting_id
    if reason_detail is not None:
        body["reason_detail"] = reason_detail

    body.update(kwargs)

    uri = f"/v1/meetings/{meetingId}/cancel"
    return client.request("POST", uri, json_body=body)


def modify_meeting(
    meetingId,
    userid,
    instanceid,
    subject=None,
    hosts=None,
    invitees=None,
    start_time=None,
    end_time=None,
    password=None,
    settings=None,
    meeting_type=None,
    enable_live=None,
    **kwargs
):
    """
    Modify an existing meeting.

    Args:
        meetingId (str): Meeting ID to modify
        userid (str): User ID of the operator
        instanceid (int): User terminal device type
        subject (str, optional): New meeting subject
        hosts (list, optional): Updated list of hosts
        invitees (list, optional): Updated list of invitees (max 300)
        start_time (str, optional): New start time
        end_time (str, optional): New end time
        password (str, optional): New password (4-6 digits)
        settings (dict, optional): Updated meeting settings
        meeting_type (int, optional): 0=normal, 1=recurring, 5=personal_room_id
        enable_live (bool, optional): Enable/disable live streaming
        **kwargs: Additional optional parameters

    Returns:
        dict: Response with updated meeting details

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid,
    }

    # Add optional parameters that are being modified
    if subject is not None:
        body["subject"] = subject
    if hosts is not None:
        body["hosts"] = hosts
    if invitees is not None:
        body["invitees"] = invitees
    if start_time is not None:
        body["start_time"] = start_time
    if end_time is not None:
        body["end_time"] = end_time
    if password is not None:
        body["password"] = password
    if settings is not None:
        body["settings"] = settings
    if meeting_type is not None:
        body["meeting_type"] = meeting_type
    if enable_live is not None:
        body["enable_live"] = enable_live

    body.update(kwargs)

    uri = f"/v1/meetings/{meetingId}"
    return client.request("PUT", uri, json_body=body)


def query_meeting_by_id(meetingId, instanceid, operator_id, operator_id_type):
    """
    Query meeting details by meeting ID.

    Args:
        meetingId (str): Meeting ID to query
        instanceid (int): User terminal device type
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, etc.)

    Returns:
        dict: Meeting details including meeting_number, subject, hosts, invitees, etc.

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    params = {
        "instanceid": instanceid,
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
    }

    uri = f"/v1/meetings/{meetingId}"
    return client.request("GET", uri, params=params)


def query_meeting_by_code(meeting_code, userid, instanceid, operator_id, operator_id_type):
    """
    Query meeting details by meeting code.

    Args:
        meeting_code (str): Meeting code (9-digit code displayed in meeting)
        userid (str): User ID making the query
        instanceid (int): User terminal device type
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type

    Returns:
        dict: Meeting details

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    params = {
        "meeting_code": meeting_code,
        "userid": userid,
        "instanceid": instanceid,
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
    }

    return client.request("GET", "/v1/meetings", params=params)


def query_user_meetings(userid, instanceid):
    """
    Query all meetings for a specific user.

    Args:
        userid (str): User ID to query meetings for
        instanceid (int): User terminal device type

    Returns:
        dict: List of meetings associated with the user

    Raises:
        requests.HTTPError: On API error
    """
    client = TencentMeetingClient()

    params = {
        "userid": userid,
        "instanceid": instanceid,
    }

    return client.request("GET", "/v1/meetings", params=params)


if __name__ == "__main__":
    import json
    print("Tencent Meeting API wrapper loaded successfully.")
    print("\nAvailable functions:")
    print("  - create_meeting()")
    print("  - cancel_meeting()")
    print("  - modify_meeting()")
    print("  - query_meeting_by_id()")
    print("  - query_meeting_by_code()")
    print("  - query_user_meetings()")
