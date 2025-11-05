# Copyright: (c) 2024, Dell Technologies

"""Discovered Appliance operations"""

# pylint: disable=duplicate-code

import os
from PyPowerStore import powerstore_conn

CONN = powerstore_conn.PowerStoreConn(
    username=os.getenv('POWERSTORE_USERNAME'),
    password=os.getenv('POWERSTORE_PASSWORD'),
    server_ip=os.getenv('POWERSTORE_SERVER_IP'),
    verify=True,
    application_type="<Application>",
)
print(CONN)

# Get Discovered appliances list
discovered_appliances_list = CONN.config_mgmt.get_discovered_appliances()
print(discovered_appliances_list)
