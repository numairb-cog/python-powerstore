# Copyright: (c) 2024, Dell Technologies

"""IP Pool Address Operations"""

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

# Retrieve the IP's which are associated with particular network
filters = {"network_id": "eq." + "NW6"}
IP_POOL_LIST = CONN.config_mgmt.get_ip_pool_address(filter_dict=filters)
print(IP_POOL_LIST)
