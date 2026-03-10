# Tencent Meeting Account Management API Documentation

This document provides detailed information about the Tencent Meeting Account Management APIs, covering user management, department management, and role management.

## Table of Contents

- [User Management](#user-management)
- [Department Management](#department-management)
- [Role Management](#role-management)
- [Common Parameters](#common-parameters)

---

## User Management

### Create User

**Endpoint:** `POST /v1/users`

Creates a new user in the Tencent Meeting system.

**Request Body:**
```json
{
  "userid": "user123",
  "username": "John Doe",
  "email": "john.doe@example.com",
  "phone": "13800138000",
  "area": "86",
  "staff_id": "EMP001",
  "job_title": "Senior Engineer"
}
```

**Required Fields:**
- `userid` (string): Unique user identifier
- `username` (string): User's display name
- `email` (string): User's email address
- `phone` (string): User's phone number

**Optional Fields:**
- `area` (string): Area code for phone number (e.g., "86" for China)
- `staff_id` (string): Employee/staff ID
- `job_title` (string): User's job title

**Python Function:**
```python
from api import create_user

result = create_user(
    userid="user123",
    username="John Doe",
    email="john.doe@example.com",
    phone="13800138000",
    area="86",
    staff_id="EMP001",
    job_title="Senior Engineer"
)
```

---

### Delete User

**Endpoint:** `DELETE /v1/users/{userid}`

Deletes a user from the Tencent Meeting system.

**Path Parameters:**
- `userid` (string): User ID to delete

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID (e.g., "1" for userid)

**Python Function:**
```python
from api import delete_user

result = delete_user(
    userid="user123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### Update User

**Endpoint:** `PUT /v1/users/{userid}`

Updates user information in the Tencent Meeting system.

**Path Parameters:**
- `userid` (string): User ID to update

**Request Body:**
```json
{
  "operator_id": "admin001",
  "operator_id_type": "1",
  "username": "Jane Doe",
  "email": "jane.doe@example.com",
  "phone": "13900139000"
}
```

**Required Fields:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Optional Fields:**
- `username` (string): New username
- `email` (string): New email address
- `phone` (string): New phone number

**Python Function:**
```python
from api import update_user

result = update_user(
    userid="user123",
    operator_id="admin001",
    operator_id_type="1",
    username="Jane Doe",
    email="jane.doe@example.com"
)
```

---

### Get User Info

**Endpoint:** `GET /v1/users/{userid}`

Retrieves basic user information.

**Path Parameters:**
- `userid` (string): User ID to query

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import get_user_info

result = get_user_info(
    userid="user123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### Get User Detail

**Endpoint:** `GET /v1/users/{userid}/detail`

Retrieves detailed user information including departments, roles, and extended attributes.

**Path Parameters:**
- `userid` (string): User ID to query

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import get_user_detail

result = get_user_detail(
    userid="user123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### List Users

**Endpoint:** `GET /v1/users`

Retrieves a paginated list of users.

**Query Parameters:**
- `page` (integer): Page number (starting from 1)
- `page_size` (integer): Number of users per page
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import list_users

result = list_users(
    page=1,
    page_size=50,
    operator_id="admin001",
    operator_id_type="1"
)
```

---

## Department Management

### Create Department

**Endpoint:** `POST /v1/departments`

Creates a new department in the organizational structure.

**Request Body:**
```json
{
  "operator_id": "admin001",
  "operator_id_type": "1",
  "name": "Engineering",
  "parent_id": "dept_root"
}
```

**Required Fields:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID
- `name` (string): Department name
- `parent_id` (string): Parent department ID

**Python Function:**
```python
from api import create_department

result = create_department(
    operator_id="admin001",
    operator_id_type="1",
    name="Engineering",
    parent_id="dept_root"
)
```

---

### Update Department

**Endpoint:** `PUT /v1/departments/{departmentId}`

Updates department information.

**Path Parameters:**
- `departmentId` (string): Department ID to update

**Request Body:**
```json
{
  "operator_id": "admin001",
  "operator_id_type": "1",
  "name": "Engineering Department"
}
```

**Required Fields:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID
- `name` (string): New department name

**Python Function:**
```python
from api import update_department

result = update_department(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1",
    name="Engineering Department"
)
```

---

### Delete Department

**Endpoint:** `DELETE /v1/departments/{departmentId}`

Deletes a department from the organizational structure.

**Path Parameters:**
- `departmentId` (string): Department ID to delete

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import delete_department

result = delete_department(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### Get Department Detail

**Endpoint:** `GET /v1/departments/{departmentId}`

Retrieves detailed information about a department.

**Path Parameters:**
- `departmentId` (string): Department ID to query

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import get_department_detail

result = get_department_detail(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### List Departments

**Endpoint:** `GET /v1/departments`

Retrieves a list of departments under a parent department.

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID
- `parent_id` (string): Parent department ID

**Python Function:**
```python
from api import list_departments

result = list_departments(
    operator_id="admin001",
    operator_id_type="1",
    parent_id="dept_root"
)
```

---

### List Department Users

**Endpoint:** `GET /v1/departments/{departmentId}/users`

Retrieves a list of users belonging to a specific department.

**Path Parameters:**
- `departmentId` (string): Department ID to query

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import list_department_users

result = list_department_users(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

## Role Management

### List Roles

**Endpoint:** `GET /v1/roles`

Retrieves a list of all available roles in the system.

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import list_roles

result = list_roles(
    operator_id="admin001",
    operator_id_type="1"
)
```

---

### Add Role to Member

**Endpoint:** `POST /v1/users/{userid}/roles`

Assigns a role to a user.

**Path Parameters:**
- `userid` (string): User ID to assign role to

**Request Body:**
```json
{
  "operator_id": "admin001",
  "operator_id_type": "1",
  "role_code": "admin"
}
```

**Required Fields:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID
- `role_code` (string): Role code to assign

**Python Function:**
```python
from api import add_role_to_member

result = add_role_to_member(
    userid="user123",
    operator_id="admin001",
    operator_id_type="1",
    role_code="admin"
)
```

---

### Remove Role

**Endpoint:** `DELETE /v1/users/{userid}/roles/{roleCode}`

Removes a role from a user.

**Path Parameters:**
- `userid` (string): User ID to remove role from
- `roleCode` (string): Role code to remove

**Query Parameters:**
- `operator_id` (string): ID of the operator performing the action
- `operator_id_type` (string): Type of operator ID

**Python Function:**
```python
from api import remove_role

result = remove_role(
    userid="user123",
    role_code="admin",
    operator_id="admin001",
    operator_id_type="1"
)
```

---

## Common Parameters

### operator_id_type

The `operator_id_type` parameter specifies the type of identifier used for the operator:

- `"1"`: userid (most common)
- `"2"`: open_id
- `"4"`: ms_open_id

### Response Format

All API endpoints return responses in JSON format. Successful responses typically include:

```json
{
  "code": 0,
  "message": "success",
  "data": {
    // Response data specific to the endpoint
  }
}
```

Error responses include:

```json
{
  "code": <error_code>,
  "message": "<error_message>",
  "data": null
}
```

### Error Handling

When using the Python functions, errors from the API will be raised as exceptions. Always wrap your API calls in try-except blocks for production use:

```python
from api import create_user

try:
    result = create_user(
        userid="user123",
        username="John Doe",
        email="john.doe@example.com",
        phone="13800138000"
    )
    print("User created successfully:", result)
except Exception as e:
    print("Error creating user:", str(e))
```

### Authentication

All API calls require authentication using TC3-HMAC-SHA256 signature method. The authentication is handled automatically by the `TencentMeetingClient` class imported from the `tencent-meeting-auth` skill.

Ensure you have configured your credentials:
- `SECRET_ID`: Your Tencent Meeting API secret ID
- `SECRET_KEY`: Your Tencent Meeting API secret key
- `APP_ID`: Your Tencent Meeting application ID
- `SDK_ID`: Your Tencent Meeting SDK ID

These should be set as environment variables or configured in the client initialization.
