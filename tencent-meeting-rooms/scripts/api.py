#!/usr/bin/env python3
"""
Tencent Meeting Rooms API wrapper functions.
This module provides Python functions for managing Tencent Meeting Rooms.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


def list_rooms(operator_id, operator_id_type=1, page=1, page_size=20, room_name=None):
    """
    List meeting rooms with optional filtering.

    Args:
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1
        page (int): Page number. Default: 1
        page_size (int): Number of items per page. Default: 20
        room_name (str, optional): Room name for search filtering

    Returns:
        dict: Response containing room list and pagination info
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "page": page,
        "page_size": page_size
    }

    if room_name:
        params["room_name"] = room_name

    return client.get("/v1/rooms", params=params)


def get_room_detail(room_id, operator_id, operator_id_type=1):
    """
    Get detailed information for a specific meeting room.

    Args:
        room_id (str): Meeting room ID
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1

    Returns:
        dict: Room detail information
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.get(f"/v1/rooms/{room_id}", params=params)


def book_room(operator_id, room_id, meeting_id, start_time, end_time, subject, operator_id_type=1):
    """
    Book a meeting room for a specific time period.

    Args:
        operator_id (str): Operator user ID
        room_id (str): Meeting room ID to book
        meeting_id (str): Meeting ID
        start_time (int): Start time (Unix timestamp in seconds)
        end_time (int): End time (Unix timestamp in seconds)
        subject (str): Meeting subject/title
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1

    Returns:
        dict: Booking confirmation response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "room_id": room_id,
        "meeting_id": meeting_id,
        "start_time": start_time,
        "end_time": end_time,
        "subject": subject
    }

    return client.post("/v1/rooms/book", json=body)


def release_room(room_id, operator_id, meeting_id, operator_id_type=1):
    """
    Release a booked meeting room.

    Args:
        room_id (str): Meeting room ID to release
        operator_id (str): Operator user ID
        meeting_id (str): Meeting ID associated with the booking
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1

    Returns:
        dict: Release confirmation response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "meeting_id": meeting_id
    }

    return client.post(f"/v1/rooms/{room_id}/release", json=body)


def update_room_info(room_id, operator_id, operator_id_type=1, room_name=None, city=None, building=None, floor=None):
    """
    Update meeting room information.

    Args:
        room_id (str): Meeting room ID to update
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1
        room_name (str, optional): New room name
        city (str, optional): City location
        building (str, optional): Building name
        floor (str, optional): Floor number/name

    Returns:
        dict: Update confirmation response
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    # Add optional fields if provided
    if room_name is not None:
        body["room_name"] = room_name
    if city is not None:
        body["city"] = city
    if building is not None:
        body["building"] = building
    if floor is not None:
        body["floor"] = floor

    return client.put(f"/v1/rooms/{room_id}", json=body)


def list_devices(room_id, operator_id, operator_id_type=1):
    """
    List all devices in a meeting room.

    Args:
        room_id (str): Meeting room ID
        operator_id (str): Operator user ID
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1

    Returns:
        dict: List of devices in the room
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.get(f"/v1/rooms/{room_id}/devices", params=params)


def get_room_schedule(room_id, operator_id, start_time, end_time, operator_id_type=1):
    """
    Get meeting room schedule for a specific time period.

    Args:
        room_id (str): Meeting room ID
        operator_id (str): Operator user ID
        start_time (int): Start time for schedule query (Unix timestamp in seconds)
        end_time (int): End time for schedule query (Unix timestamp in seconds)
        operator_id_type (int): Operator ID type (1=userid, 2=open_id, 4=ms_open_id). Default: 1

    Returns:
        dict: Room schedule with bookings in the specified time range
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "start_time": start_time,
        "end_time": end_time
    }

    return client.get(f"/v1/rooms/{room_id}/schedule", params=params)


if __name__ == "__main__":
    print("Tencent Meeting Rooms API wrapper")
    print("Import this module to use the API functions")
