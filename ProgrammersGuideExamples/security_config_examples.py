# Copyright: (c) 2024, Dell Technologies

"""Security config operations"""

# pylint: disable=duplicate-code

from PyPowerStore import powerstore_conn

# WARNING: DO NOT COMMIT REAL CREDENTIALS TO VERSION CONTROL
# This file contains placeholder credentials for demonstration purposes only.
# Replace the placeholder values below with your actual credentials when running
# this example, but NEVER commit files containing real credentials to git.
# Consider using environment variables or a secure credential manager instead.

CONN = powerstore_conn.PowerStoreConn(
    username="<username>",
    password="<password>",
    server_ip="<IP>",
    verify=False,
    application_type="<Application>",
    timeout=180.0,
)
print(CONN)

security_config_list = CONN.config_mgmt.get_security_configs()
print(security_config_list)

security_config_details = CONN.config_mgmt.get_security_config_details(
    security_config_id=security_config_list[0]["id"],
)
print(security_config_details)

security_config_details = CONN.config_mgmt.modify_security_config(
    security_config_id=security_config_list[0]["id"], protocol_mode="TLSv1_2",
)
print(security_config_details)
