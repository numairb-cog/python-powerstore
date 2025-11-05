# Copyright: (c) 2024, Dell Technologies

"""Security config operations"""

# pylint: disable=duplicate-code

import os
from PyPowerStore import powerstore_conn

# SECURITY WARNING: Never commit real credentials to version control (important-comment)
# Use environment variables or a secure credential management system (important-comment)
#
# SSL Certificate Verification Options: (important-comment)
# For production with valid certificates: (important-comment)
#   verify=True
# For development with self-signed certificates (NOT recommended for production): (important-comment)
#   verify="/path/to/ca-bundle.crt"  # noqa: E501
# Only for isolated test environments (NEVER in production): (important-comment)
#   verify=False  # WARNING: Vulnerable to MITM attacks (important-comment)
CONN = powerstore_conn.PowerStoreConn(
    username=os.getenv("POWERSTORE_USERNAME"),
    password=os.getenv("POWERSTORE_PASSWORD"),
    server_ip=os.getenv("POWERSTORE_SERVER_IP"),
    verify=True,  # Always use True in production
    application_type=os.getenv("POWERSTORE_APP_TYPE"),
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
