#!/usr/bin/env python3
"""
Tencent Meeting Recording API
Wrapper functions for Tencent Meeting recording management endpoints.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def list_recordings(
    operator_id: str,
    operator_id_type: int,
    start_time: int,
    end_time: int,
    page: int = 1,
    page_size: int = 20,
    meeting_id: str = None,
    meeting_code: str = None,
    media_set_type: int = None,
    query_record_type: int = None
):
    """
    List recordings within a time range.

    Args:
        operator_id: Operator ID (user ID or open ID)
        operator_id_type: Operator ID type (1=user_id, 2=open_id)
        start_time: Start time (Unix timestamp in seconds)
        end_time: End time (Unix timestamp in seconds)
        page: Page number (default: 1)
        page_size: Records per page (default: 20, max: 50)
        meeting_id: Optional meeting ID filter
        meeting_code: Optional meeting code filter
        media_set_type: Optional media type (0=all, 1=video only, 2=audio only)
        query_record_type: Optional query type (0=all, 1=cloud recordings only)

    Returns:
        dict: Response containing recording list
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "start_time": start_time,
        "end_time": end_time,
        "page": page,
        "page_size": page_size
    }

    # Add optional parameters
    if meeting_id:
        params["meeting_id"] = meeting_id
    if meeting_code:
        params["meeting_code"] = meeting_code
    if media_set_type is not None:
        params["media_set_type"] = media_set_type
    if query_record_type is not None:
        params["query_record_type"] = query_record_type

    return client.request("GET", "/v1/records", params=params)


def get_recording_address(
    meeting_record_id: str,
    operator_id: str,
    operator_id_type: int,
    page: int = 1,
    page_size: int = 20
):
    """
    Get recording playback and download addresses.

    Args:
        meeting_record_id: Meeting recording ID
        operator_id: Operator ID (user ID or open ID)
        operator_id_type: Operator ID type (1=user_id, 2=open_id)
        page: Page number (default: 1)
        page_size: Records per page (default: 20, max: 50)

    Returns:
        dict: Response containing view_address, download_address, audio_address
    """
    client = TencentMeetingClient()

    params = {
        "meeting_record_id": meeting_record_id,
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "page": page,
        "page_size": page_size
    }

    return client.request("GET", "/v1/addresses", params=params)


def delete_recording(
    record_file_id: str,
    operator_id: str,
    operator_id_type: int,
    meeting_id: str
):
    """
    Delete a recording file.

    Args:
        record_file_id: Recording file ID to delete
        operator_id: Operator ID (user ID or open ID)
        operator_id_type: Operator ID type (1=user_id, 2=open_id)
        meeting_id: Meeting ID

    Returns:
        dict: Response confirming deletion
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "meeting_id": meeting_id
    }

    return client.request("DELETE", f"/v1/records/{record_file_id}", params=params)


def update_sharing_settings(
    meeting_record_id: str,
    sharing_config: dict,
    operator_id: str = None,
    operator_id_type: int = None
):
    """
    Update recording sharing settings.

    Args:
        meeting_record_id: Meeting recording ID
        sharing_config: Sharing configuration dict, e.g.:
            {
                "enable_sharing": true,
                "sharing_auth_mode": 0,  # 0=password, 1=no password, 2=enterprise only
                "sharing_password": "123456",
                "sharing_expire": 1234567890  # Unix timestamp
            }
        operator_id: Optional operator ID
        operator_id_type: Optional operator ID type

    Returns:
        dict: Response confirming settings update
    """
    client = TencentMeetingClient()

    body = {
        "meeting_record_id": meeting_record_id,
        "sharing_config": sharing_config
    }

    if operator_id:
        body["operator_id"] = operator_id
    if operator_id_type is not None:
        body["operator_id_type"] = operator_id_type

    return client.request("PUT", "/v1/records/settings", json_body=body)


def get_smart_summary(
    meeting_record_id: str,
    operator_id: str,
    operator_id_type: int
):
    """
    Get AI-generated smart meeting summary.

    Args:
        meeting_record_id: Meeting recording ID
        operator_id: Operator ID (user ID or open ID)
        operator_id_type: Operator ID type (1=user_id, 2=open_id)

    Returns:
        dict: Response containing AI-generated meeting summary and minutes
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", f"/v1/records/{meeting_record_id}/summary", params=params)


if __name__ == "__main__":
    # Example usage
    print("Tencent Meeting Recording API")
    print("Import this module to use the recording management functions")
