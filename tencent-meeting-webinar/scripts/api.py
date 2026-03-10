"""
Tencent Meeting Webinar API Functions

This module provides Python functions for managing Tencent Meeting webinars (网络研讨会).
All functions use the TencentMeetingClient from tencent-meeting-auth skill for authentication.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def create_webinar(
    userid,
    instanceid,
    subject,
    start_time,
    end_time,
    hosts=None,
    panelists=None,
    admission_type=None,
    description=None,
    enable_qa=None
):
    """
    Create a new webinar (网络研讨会).

    Args:
        userid (str): User ID of the webinar creator
        instanceid (int): User's device type (1=PC, 2=Mac, 3=Android, 4=iOS, 5=Web, 6=iPad, 7=AndroidPad, 8=Mini)
        subject (str): Webinar subject/title
        start_time (str): Start time in Unix timestamp (seconds) or ISO format
        end_time (str): End time in Unix timestamp (seconds) or ISO format
        hosts (list, optional): List of host user objects with userid
        panelists (list, optional): List of panelist user objects with userid
        admission_type (int, optional): Admission type (0=auto admit, 1=need approval)
        description (str, optional): Webinar description
        enable_qa (bool, optional): Enable Q&A feature

    Returns:
        dict: Response containing meeting_id, meeting_code, and other webinar details
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid,
        "subject": subject,
        "start_time": start_time,
        "end_time": end_time
    }

    # Add optional parameters
    if hosts is not None:
        body["hosts"] = hosts
    if panelists is not None:
        body["panelists"] = panelists
    if admission_type is not None:
        body["admission_type"] = admission_type
    if description is not None:
        body["description"] = description
    if enable_qa is not None:
        body["enable_qa"] = enable_qa

    response = client.request("POST", "/v1/webinars", body=body)
    return response


def modify_webinar(
    meeting_id,
    userid,
    instanceid,
    subject=None,
    start_time=None,
    end_time=None,
    hosts=None,
    panelists=None
):
    """
    Modify an existing webinar.

    Args:
        meeting_id (str): Meeting ID of the webinar to modify
        userid (str): User ID of the operator
        instanceid (int): User's device type
        subject (str, optional): New webinar subject/title
        start_time (str, optional): New start time
        end_time (str, optional): New end time
        hosts (list, optional): New list of host user objects
        panelists (list, optional): New list of panelist user objects

    Returns:
        dict: Response with updated webinar details
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid
    }

    # Add optional parameters
    if subject is not None:
        body["subject"] = subject
    if start_time is not None:
        body["start_time"] = start_time
    if end_time is not None:
        body["end_time"] = end_time
    if hosts is not None:
        body["hosts"] = hosts
    if panelists is not None:
        body["panelists"] = panelists

    response = client.request("PUT", f"/v1/webinars/{meeting_id}", body=body)
    return response


def query_webinar(meeting_id, operator_id, operator_id_type, instanceid):
    """
    Query webinar details.

    Args:
        meeting_id (str): Meeting ID of the webinar
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        instanceid (int): User's device type

    Returns:
        dict: Webinar details including subject, time, hosts, panelists, registration info
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid
    }

    response = client.request("GET", f"/v1/webinars/{meeting_id}", params=params)
    return response


def cancel_webinar(meeting_id, userid, instanceid, reason_code):
    """
    Cancel a webinar.

    Args:
        meeting_id (str): Meeting ID of the webinar to cancel
        userid (str): User ID of the operator
        instanceid (int): User's device type
        reason_code (int): Reason code for cancellation (1=host cancelled, 2=timeout, etc.)

    Returns:
        dict: Confirmation of cancellation
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "instanceid": instanceid,
        "reason_code": reason_code
    }

    response = client.request("POST", f"/v1/webinars/{meeting_id}/cancel", body=body)
    return response


def get_registration_config(meeting_id, operator_id, operator_id_type, instanceid):
    """
    Get webinar registration configuration.

    Args:
        meeting_id (str): Meeting ID of the webinar
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        instanceid (int): User's device type

    Returns:
        dict: Registration configuration including required fields, approval settings
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid
    }

    response = client.request("GET", f"/v1/webinars/{meeting_id}/enroll/config", params=params)
    return response


def update_registration_config(
    meeting_id,
    operator_id,
    operator_id_type,
    instanceid,
    enroll_config
):
    """
    Update webinar registration configuration.

    Args:
        meeting_id (str): Meeting ID of the webinar
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        instanceid (int): User's device type
        enroll_config (dict): Registration configuration object with fields like:
            - is_collect_question (bool): Whether to collect custom questions
            - enroll_question_list (list): List of custom registration questions
            - approval_type (int): Approval type (0=auto, 1=manual)

    Returns:
        dict: Updated registration configuration
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "enroll_config": enroll_config
    }

    response = client.request("PUT", f"/v1/webinars/{meeting_id}/enroll/config", body=body)
    return response


def approve_registration(
    meeting_id,
    operator_id,
    operator_id_type,
    instanceid,
    enroll_id_list,
    action
):
    """
    Approve or reject webinar registration applications.

    Args:
        meeting_id (str): Meeting ID of the webinar
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id)
        instanceid (int): User's device type
        enroll_id_list (list): List of registration IDs to process
        action (int): Action to take (1=approve, 2=reject)

    Returns:
        dict: Result of the approval/rejection operation
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "instanceid": instanceid,
        "enroll_id_list": enroll_id_list,
        "action": action
    }

    response = client.request("PUT", f"/v1/webinars/{meeting_id}/enroll/approve", body=body)
    return response
