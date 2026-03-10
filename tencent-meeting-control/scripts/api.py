"""
Tencent Meeting In-Meeting Control API Functions

This module provides Python functions for controlling active Tencent meetings,
including participant management, transcription, live streaming, check-in, and voting.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


# ============================================================================
# Meeting Control - Participant Management
# ============================================================================

def set_co_host(meeting_id, operator_id, operator_id_type, instanceid, user_id, user_instanceid, action):
    """
    Set or revoke co-host privileges for a user.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        instanceid (int): Instance ID
        user_id (str): Target user's ID
        user_instanceid (int): Target user's instance ID
        action (int): 1=set co-host, 2=revoke co-host

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "user": {
            "userid": user_id,
            "instanceid": user_instanceid
        },
        "action": action
    }

    return client.request(
        method="PUT",
        path=f"/v1/meetings/{meeting_id}/co-hosts",
        body=body
    )


def remove_user(meeting_id, operator_id, operator_id_type, instanceid, user_id, user_instanceid):
    """
    Remove a user from the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        instanceid (int): Instance ID
        user_id (str): Target user's ID to remove
        user_instanceid (int): Target user's instance ID

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "user": {
            "userid": user_id,
            "instanceid": user_instanceid
        }
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/dismiss",
        body=body
    )


def mute_user(meeting_id, operator_id, operator_id_type, instanceid, user_id, user_instanceid, mute):
    """
    Mute or unmute a specific user.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        instanceid (int): Instance ID
        user_id (str): Target user's ID
        user_instanceid (int): Target user's instance ID
        mute (bool): True to mute, False to unmute

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "user": {
            "userid": user_id,
            "instanceid": user_instanceid
        },
        "mute": mute
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/mute",
        body=body
    )


def mute_all(meeting_id, operator_id, operator_id_type, instanceid, mute, allow_unmute_self):
    """
    Mute or unmute all participants in the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        instanceid (int): Instance ID
        mute (bool): True to mute all, False to unmute all
        allow_unmute_self (bool): Whether participants can unmute themselves

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "mute": mute,
        "allow_unmute_self": allow_unmute_self
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/mute-all",
        body=body
    )


# ============================================================================
# Transcription Control
# ============================================================================

def start_transcription(meeting_id, operator_id, operator_id_type):
    """
    Start real-time AI transcription for the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/asr/start",
        body=body
    )


def stop_transcription(meeting_id, operator_id, operator_id_type):
    """
    Stop real-time AI transcription for the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/asr/stop",
        body=body
    )


# ============================================================================
# Live Streaming Control
# ============================================================================

def update_live_config(meeting_id, operator_id, operator_id_type, live_config):
    """
    Update live streaming configuration.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        live_config (dict): Live streaming configuration object

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "live_config": live_config
    }

    return client.request(
        method="PUT",
        path=f"/v1/meetings/{meeting_id}/live_play/config",
        body=body
    )


def get_live_urls(meeting_id, operator_id, operator_id_type):
    """
    Get live streaming URLs for the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response with live streaming URLs
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="GET",
        path=f"/v1/meetings/{meeting_id}/live_play/live-urls",
        params=params
    )


# ============================================================================
# Check-in / Attendance Control
# ============================================================================

def start_check_in(meeting_id, operator_id, operator_id_type, duration):
    """
    Start check-in/attendance tracking.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        duration (int): Check-in duration in seconds

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "duration": duration
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/check-in/start",
        body=body
    )


def stop_check_in(meeting_id, operator_id, operator_id_type):
    """
    Stop check-in/attendance tracking.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/check-in/stop",
        body=body
    )


def get_check_in_list(meeting_id, operator_id, operator_id_type):
    """
    Get the list of participants who have checked in.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response with check-in list
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="GET",
        path=f"/v1/meetings/{meeting_id}/check-in/list",
        params=params
    )


# ============================================================================
# Voting / Polls Control
# ============================================================================

def create_vote(meeting_id, operator_id, operator_id_type, poll_topic, poll_options, is_anonymous):
    """
    Create a poll/vote in the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)
        poll_topic (str): Poll question/topic
        poll_options (list): List of poll options
        is_anonymous (bool): Whether the poll is anonymous

    Returns:
        dict: API response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "poll_topic": poll_topic,
        "poll_options": poll_options,
        "is_anonymous": is_anonymous
    }

    return client.request(
        method="POST",
        path=f"/v1/meetings/{meeting_id}/polls",
        body=body
    )


def get_vote_list(meeting_id, operator_id, operator_id_type):
    """
    Get the list of polls/votes in the meeting.

    Args:
        meeting_id (str): Meeting ID
        operator_id (str): Operator's user ID
        operator_id_type (int): Operator ID type (1=userid, 4=open_id)

    Returns:
        dict: API response with poll list
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request(
        method="GET",
        path=f"/v1/meetings/{meeting_id}/polls",
        params=params
    )
