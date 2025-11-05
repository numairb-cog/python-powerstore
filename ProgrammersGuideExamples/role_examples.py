# Copyright: (c) 2024, Dell Technologies

"""Role operations"""

# pylint: disable=duplicate-code

import os
from dotenv import load_dotenv

load_dotenv()

from PyPowerStore import powerstore_conn

CONN = powerstore_conn.PowerStoreConn(
    username=os.getenv('POWERSTORE_USERNAME'),
    password=os.getenv('POWERSTORE_PASSWORD'),
    server_ip=os.getenv('POWERSTORE_IP'),
    verify=os.getenv('POWERSTORE_VERIFY_SSL', 'True').lower() == 'true',
    application_type=os.getenv('POWERSTORE_APP_TYPE', 'PyPowerStore'),
    timeout=float(os.getenv('POWERSTORE_TIMEOUT', '180.0')),
)
print(CONN)

# Get roles list
roles_list = CONN.config_mgmt.get_roles()
print(roles_list)

# Get role details
role_details = CONN.config_mgmt.get_role_details(role_id=roles_list[0]["id"])
print(role_details)

# Get role details by name
role_details = CONN.config_mgmt.get_role_by_name(name=roles_list[0]["name"])
print(role_details)
