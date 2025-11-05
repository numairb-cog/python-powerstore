# Copyright: (c) 2024, Dell Technologies

"""IP Port Operations"""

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

# Get IP port details by ip_port_id
IP_PORT_DETAILS = CONN.config_mgmt.get_ip_port_details(ip_port_id="IP_PORT1")
print(IP_PORT_DETAILS)
