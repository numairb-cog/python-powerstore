# Copyright: (c) 2024, Dell Technologies

"""Security config operations"""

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
