---
name: tencent-meeting-account
description: Tencent Meeting account and enterprise administration - manage users (create, delete, update, query), departments (create, update, delete, list), and roles (assign, remove, list). Use for enterprise user lifecycle management, organizational structure, and permission control. Triggers on "create user", "delete user", "department management", "role assignment", "user list", "enterprise admin", "organization management".
---

# Tencent Meeting Account Management

## Overview

This skill provides comprehensive enterprise administration capabilities for Tencent Meeting, covering user lifecycle management, organizational structure (departments), and role-based permission control. Use this skill when you need to programmatically manage users, organize departments, or assign roles within your Tencent Meeting enterprise account.

## Quick Start

All functions are available in `scripts/api.py` and automatically handle authentication via the `tencent-meeting-auth` skill. Detailed API documentation is available in `references/api-docs.md`.

### User Management

#### Create a New User

```python
from api import create_user

# Create a basic user
result = create_user(
    userid="john.doe",
    username="John Doe",
    email="john.doe@company.com",
    phone="13800138000"
)

# Create a user with full details
result = create_user(
    userid="jane.smith",
    username="Jane Smith",
    email="jane.smith@company.com",
    phone="13900139000",
    area="86",
    staff_id="EMP12345",
    job_title="Senior Product Manager"
)
```

#### Update User Information

```python
from api import update_user

# Update username and email
result = update_user(
    userid="john.doe",
    operator_id="admin001",
    operator_id_type="1",
    username="John Smith",
    email="john.smith@company.com"
)
```

#### Query User Information

```python
from api import get_user_info, get_user_detail

# Get basic user info
user = get_user_info(
    userid="john.doe",
    operator_id="admin001",
    operator_id_type="1"
)

# Get detailed user info (includes departments, roles, etc.)
user_detail = get_user_detail(
    userid="john.doe",
    operator_id="admin001",
    operator_id_type="1"
)
```

#### List All Users

```python
from api import list_users

# Get first page of users (50 per page)
users = list_users(
    page=1,
    page_size=50,
    operator_id="admin001",
    operator_id_type="1"
)

# Iterate through all pages
page = 1
all_users = []
while True:
    result = list_users(page, 50, "admin001", "1")
    all_users.extend(result.get("users", []))
    if len(result.get("users", [])) < 50:
        break
    page += 1
```

#### Delete a User

```python
from api import delete_user

result = delete_user(
    userid="john.doe",
    operator_id="admin001",
    operator_id_type="1"
)
```

### Department Management

#### Create Department Hierarchy

```python
from api import create_department

# Create a top-level department
engineering = create_department(
    operator_id="admin001",
    operator_id_type="1",
    name="Engineering",
    parent_id="root"  # Use your root department ID
)

# Create a sub-department
backend_team = create_department(
    operator_id="admin001",
    operator_id_type="1",
    name="Backend Team",
    parent_id=engineering["department_id"]
)
```

#### Update Department

```python
from api import update_department

result = update_department(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1",
    name="Engineering Division"
)
```

#### Query Departments

```python
from api import get_department_detail, list_departments, list_department_users

# Get department details
dept = get_department_detail(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)

# List all child departments
children = list_departments(
    operator_id="admin001",
    operator_id_type="1",
    parent_id="dept123"
)

# List all users in a department
dept_users = list_department_users(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)
```

#### Delete Department

```python
from api import delete_department

result = delete_department(
    department_id="dept123",
    operator_id="admin001",
    operator_id_type="1"
)
```

### Role Management

#### List Available Roles

```python
from api import list_roles

# Get all available roles in the system
roles = list_roles(
    operator_id="admin001",
    operator_id_type="1"
)

# Typical roles might include:
# - admin: Administrator
# - user: Regular user
# - meeting_admin: Meeting administrator
# etc.
```

#### Assign Role to User

```python
from api import add_role_to_member

# Make a user an administrator
result = add_role_to_member(
    userid="john.doe",
    operator_id="admin001",
    operator_id_type="1",
    role_code="admin"
)
```

#### Remove Role from User

```python
from api import remove_role

# Remove admin role from user
result = remove_role(
    userid="john.doe",
    role_code="admin",
    operator_id="admin001",
    operator_id_type="1"
)
```

## Common Workflows

### Onboarding New Employee

```python
from api import create_user, add_role_to_member

# Step 1: Create user account
user = create_user(
    userid="new.employee",
    username="New Employee",
    email="new.employee@company.com",
    phone="13800138000",
    staff_id="EMP99999",
    job_title="Software Engineer"
)

# Step 2: Assign appropriate role
add_role_to_member(
    userid="new.employee",
    operator_id="admin001",
    operator_id_type="1",
    role_code="user"
)
```

### Reorganizing Departments

```python
from api import create_department, list_department_users, update_user

# Create new department structure
new_dept = create_department(
    operator_id="admin001",
    operator_id_type="1",
    name="Product Division",
    parent_id="root"
)

# Get all users from old department
old_users = list_department_users(
    department_id="old_dept_123",
    operator_id="admin001",
    operator_id_type="1"
)

# Update users to new department (implementation depends on your API structure)
# Note: You may need to use additional APIs to move users between departments
```

### Bulk User Import

```python
from api import create_user
import csv

# Read from CSV file
with open('new_users.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            result = create_user(
                userid=row['userid'],
                username=row['username'],
                email=row['email'],
                phone=row['phone'],
                staff_id=row.get('staff_id'),
                job_title=row.get('job_title')
            )
            print(f"Created user: {row['username']}")
        except Exception as e:
            print(f"Error creating user {row['username']}: {e}")
```

### Audit User Permissions

```python
from api import list_users, get_user_detail

# Get all users
users = list_users(
    page=1,
    page_size=100,
    operator_id="admin001",
    operator_id_type="1"
)

# Check each user's roles and departments
for user in users.get('users', []):
    detail = get_user_detail(
        userid=user['userid'],
        operator_id="admin001",
        operator_id_type="1"
    )
    print(f"User: {user['username']}")
    print(f"  Roles: {detail.get('roles', [])}")
    print(f"  Departments: {detail.get('departments', [])}")
```

## Important Notes

### operator_id_type Values

The `operator_id_type` parameter specifies the type of identifier:
- `"1"`: userid (most common)
- `"2"`: open_id
- `"4"`: ms_open_id

### Authentication Requirements

All API calls require proper authentication credentials from the `tencent-meeting-auth` skill:
- `SECRET_ID`: Your API secret ID
- `SECRET_KEY`: Your API secret key
- `APP_ID`: Your application ID
- `SDK_ID`: Your SDK ID

Ensure these are properly configured as environment variables before using this skill.

### Error Handling

Always implement proper error handling in production code:

```python
from api import create_user

try:
    result = create_user(
        userid="test.user",
        username="Test User",
        email="test@company.com",
        phone="13800138000"
    )
    print("Success:", result)
except Exception as e:
    print("Error:", str(e))
    # Handle error appropriately
```

## Resources

### scripts/
- `api.py`: Complete Python API wrapper with all user, department, and role management functions

### references/
- `api-docs.md`: Comprehensive API documentation with detailed endpoint descriptions, parameters, and examples
