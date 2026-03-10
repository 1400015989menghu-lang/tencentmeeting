#!/usr/bin/env python3
"""
Tencent Meeting Reports API wrapper functions.
This module provides functions to query meeting reports, participant details, and attendance records.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def get_participant_details(meeting_id, userid, instanceid=1):
    """
    Get participant details for a specific meeting.

    Args:
        meeting_id (str): The meeting ID
        userid (str): User ID making the request
        instanceid (int): Instance ID (default: 1)

    Returns:
        dict: Response containing participant list with join/leave times

    Example response:
        {
            "meeting_id": "1234567890",
            "meeting_code": "123456789",
            "subject": "Weekly Team Meeting",
            "participants": [
                {
                    "userid": "user123",
                    "user_name": "John Doe",
                    "join_time": "2026-03-10 10:00:00",
                    "left_time": "2026-03-10 11:00:00",
                    "device": "PC"
                }
            ],
            "total_count": 10,
            "has_remaining": false
        }
    """
    client = TencentMeetingClient()
    params = {
        "userid": userid,
        "instanceid": instanceid
    }
    return client.get(f"/v1/meetings/{meeting_id}/participants", params=params)


def get_user_meeting_list(userid, instanceid=1, start_time=None, end_time=None, page_size=20, page=1):
    """
    Get list of meetings for a specific user.

    Args:
        userid (str): User ID to query
        instanceid (int): Instance ID (default: 1)
        start_time (str): Start time filter (format: "YYYY-MM-DD HH:MM:SS")
        end_time (str): End time filter (format: "YYYY-MM-DD HH:MM:SS")
        page_size (int): Number of records per page (default: 20)
        page (int): Page number (default: 1)

    Returns:
        dict: Response containing user's meeting list

    Example response:
        {
            "meeting_list": [
                {
                    "meeting_id": "1234567890",
                    "meeting_code": "123456789",
                    "subject": "Project Review",
                    "start_time": "2026-03-10 14:00:00",
                    "end_time": "2026-03-10 15:00:00",
                    "status": "MEETING_STATE_ENDED"
                }
            ],
            "total_count": 50,
            "current_page": 1,
            "current_size": 20
        }
    """
    client = TencentMeetingClient()
    params = {
        "userid": userid,
        "instanceid": instanceid,
        "page_size": page_size,
        "page": page
    }
    if start_time:
        params["start_time"] = start_time
    if end_time:
        params["end_time"] = end_time

    return client.get("/v1/meetings", params=params)


def get_ended_meetings(userid, instanceid=1, start_time=None, end_time=None, page_size=20, page=1):
    """
    Get list of ended/historical meetings.

    Args:
        userid (str): User ID to query
        instanceid (int): Instance ID (default: 1)
        start_time (str): Start time filter (format: "YYYY-MM-DD HH:MM:SS")
        end_time (str): End time filter (format: "YYYY-MM-DD HH:MM:SS")
        page_size (int): Number of records per page (default: 20)
        page (int): Page number (default: 1)

    Returns:
        dict: Response containing ended meetings list

    Example response:
        {
            "meeting_list": [
                {
                    "meeting_id": "1234567890",
                    "meeting_code": "123456789",
                    "subject": "Q1 Planning",
                    "start_time": "2026-03-01 10:00:00",
                    "end_time": "2026-03-01 11:30:00",
                    "participants_count": 15
                }
            ],
            "total_count": 100,
            "current_page": 1,
            "current_size": 20
        }
    """
    client = TencentMeetingClient()
    params = {
        "userid": userid,
        "instanceid": instanceid,
        "page_size": page_size,
        "page": page
    }
    if start_time:
        params["start_time"] = start_time
    if end_time:
        params["end_time"] = end_time

    return client.get("/v1/history/meetings", params=params)


def get_realtime_participants(meeting_id, userid, instanceid=1):
    """
    Get real-time participants currently in the meeting.

    Args:
        meeting_id (str): The meeting ID
        userid (str): User ID making the request
        instanceid (int): Instance ID (default: 1)

    Returns:
        dict: Response containing current attendees

    Example response:
        {
            "meeting_id": "1234567890",
            "meeting_code": "123456789",
            "participants": [
                {
                    "userid": "user123",
                    "user_name": "John Doe",
                    "join_time": "2026-03-10 14:30:00",
                    "device": "PC",
                    "audio_state": "on",
                    "video_state": "on"
                }
            ],
            "total_count": 8
        }
    """
    client = TencentMeetingClient()
    params = {
        "userid": userid,
        "instanceid": instanceid
    }
    return client.get(f"/v1/meetings/{meeting_id}/realtime/participants", params=params)


def get_waiting_room_participants(meeting_id, userid, instanceid=1):
    """
    Get participants in the waiting room.

    Args:
        meeting_id (str): The meeting ID
        userid (str): User ID making the request
        instanceid (int): Instance ID (default: 1)

    Returns:
        dict: Response containing waiting room participants

    Example response:
        {
            "meeting_id": "1234567890",
            "waiting_room_participants": [
                {
                    "userid": "user456",
                    "user_name": "Jane Smith",
                    "join_time": "2026-03-10 14:35:00",
                    "device": "Mobile"
                }
            ],
            "total_count": 2
        }
    """
    client = TencentMeetingClient()
    params = {
        "userid": userid,
        "instanceid": instanceid
    }
    return client.get(f"/v1/meetings/{meeting_id}/waiting-room-participants", params=params)


if __name__ == "__main__":
    # Example usage
    print("Tencent Meeting Reports API - Example Usage")
    print("=" * 50)

    # Example: Get participant details
    # result = get_participant_details("1234567890", "your_userid")
    # print("Participant Details:", result)

    # Example: Get user meeting list
    # result = get_user_meeting_list("your_userid", start_time="2026-03-01 00:00:00")
    # print("Meeting List:", result)

    # Example: Get ended meetings
    # result = get_ended_meetings("your_userid", page_size=10)
    # print("Ended Meetings:", result)

    # Example: Get real-time participants
    # result = get_realtime_participants("1234567890", "your_userid")
    # print("Real-time Participants:", result)

    # Example: Get waiting room participants
    # result = get_waiting_room_participants("1234567890", "your_userid")
    # print("Waiting Room:", result)

    print("\nUncomment the examples above and replace with actual IDs to test.")
