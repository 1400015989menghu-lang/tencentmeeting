#!/usr/bin/env python3
"""
Tencent Meeting Account Management API
Provides Python functions for user, department, and role management.
"""

import sys
sys.path.insert(0, "/home/node/.claude/skills/tencent-meeting-auth/scripts")
from client import TencentMeetingClient


# ============================================================================
# User Management
# ============================================================================

def create_user(userid, username, email, phone, area=None, staff_id=None, job_title=None):
    """
    Create a new user in Tencent Meeting.

    Args:
        userid (str): Unique user ID
        username (str): User's display name
        email (str): User's email address
        phone (str): User's phone number
        area (str, optional): Area code for phone number
        staff_id (str, optional): Staff/employee ID
        job_title (str, optional): User's job title

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    body = {
        "userid": userid,
        "username": username,
        "email": email,
        "phone": phone
    }

    if area is not None:
        body["area"] = area
    if staff_id is not None:
        body["staff_id"] = staff_id
    if job_title is not None:
        body["job_title"] = job_title

    return client.request("POST", "/v1/users", json=body)


def delete_user(userid, operator_id, operator_id_type):
    """
    Delete a user from Tencent Meeting.

    Args:
        userid (str): User ID to delete
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID (e.g., "1" for userid)

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("DELETE", f"/v1/users/{userid}", params=params)


def update_user(userid, operator_id, operator_id_type, username=None, email=None, phone=None):
    """
    Update user information.

    Args:
        userid (str): User ID to update
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID
        username (str, optional): New username
        email (str, optional): New email
        phone (str, optional): New phone number

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    if username is not None:
        body["username"] = username
    if email is not None:
        body["email"] = email
    if phone is not None:
        body["phone"] = phone

    return client.request("PUT", f"/v1/users/{userid}", json=body)


def get_user_info(userid, operator_id, operator_id_type):
    """
    Get basic user information.

    Args:
        userid (str): User ID to query
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: User information
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", f"/v1/users/{userid}", params=params)


def get_user_detail(userid, operator_id, operator_id_type):
    """
    Get detailed user information.

    Args:
        userid (str): User ID to query
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: Detailed user information
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", f"/v1/users/{userid}/detail", params=params)


def list_users(page, page_size, operator_id, operator_id_type):
    """
    List users with pagination.

    Args:
        page (int): Page number (starting from 1)
        page_size (int): Number of users per page
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: List of users
    """
    client = TencentMeetingClient()

    params = {
        "page": page,
        "page_size": page_size,
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", "/v1/users", params=params)


# ============================================================================
# Department Management
# ============================================================================

def create_department(operator_id, operator_id_type, name, parent_id):
    """
    Create a new department.

    Args:
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID
        name (str): Department name
        parent_id (str): Parent department ID

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "name": name,
        "parent_id": parent_id
    }

    return client.request("POST", "/v1/departments", json=body)


def update_department(department_id, operator_id, operator_id_type, name):
    """
    Update department information.

    Args:
        department_id (str): Department ID to update
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID
        name (str): New department name

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "name": name
    }

    return client.request("PUT", f"/v1/departments/{department_id}", json=body)


def delete_department(department_id, operator_id, operator_id_type):
    """
    Delete a department.

    Args:
        department_id (str): Department ID to delete
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("DELETE", f"/v1/departments/{department_id}", params=params)


def get_department_detail(department_id, operator_id, operator_id_type):
    """
    Get department details.

    Args:
        department_id (str): Department ID to query
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: Department details
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", f"/v1/departments/{department_id}", params=params)


def list_departments(operator_id, operator_id_type, parent_id):
    """
    List departments under a parent department.

    Args:
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID
        parent_id (str): Parent department ID

    Returns:
        dict: List of departments
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "parent_id": parent_id
    }

    return client.request("GET", "/v1/departments", params=params)


def list_department_users(department_id, operator_id, operator_id_type):
    """
    List users in a department.

    Args:
        department_id (str): Department ID to query
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: List of users in the department
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", f"/v1/departments/{department_id}/users", params=params)


# ============================================================================
# Role Management
# ============================================================================

def list_roles(operator_id, operator_id_type):
    """
    List all available roles.

    Args:
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: List of roles
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("GET", "/v1/roles", params=params)


def add_role_to_member(userid, operator_id, operator_id_type, role_code):
    """
    Add a role to a user.

    Args:
        userid (str): User ID to assign role to
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID
        role_code (str): Role code to assign

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    body = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type,
        "role_code": role_code
    }

    return client.request("POST", f"/v1/users/{userid}/roles", json=body)


def remove_role(userid, role_code, operator_id, operator_id_type):
    """
    Remove a role from a user.

    Args:
        userid (str): User ID to remove role from
        role_code (str): Role code to remove
        operator_id (str): Operator's ID
        operator_id_type (str): Type of operator ID

    Returns:
        dict: Response from API
    """
    client = TencentMeetingClient()

    params = {
        "operator_id": operator_id,
        "operator_id_type": operator_id_type
    }

    return client.request("DELETE", f"/v1/users/{userid}/roles/{role_code}", params=params)


if __name__ == "__main__":
    print("Tencent Meeting Account Management API")
    print("Import this module to use the API functions.")
