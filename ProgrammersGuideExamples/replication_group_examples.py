# Copyright: (c) 2024, Dell Technologies

"""Replication Group operations"""

# pylint: disable=duplicate-code

import os
from dotenv import load_dotenv

from PyPowerStore import powerstore_conn

load_dotenv()

CONN = powerstore_conn.PowerStoreConn(
    username=os.getenv("POWERSTORE_USERNAME"),
    password=os.getenv("POWERSTORE_PASSWORD"),
    server_ip=os.getenv("POWERSTORE_SERVER_IP"),
    verify=os.getenv("POWERSTORE_VERIFY_SSL", "True").lower() == "true",
    application_type=os.getenv("POWERSTORE_APP_TYPE"),
    timeout=float(os.getenv("POWERSTORE_TIMEOUT", "120.0"))
)
print(CONN)

# Get Replication Group list
repl_group_list = CONN.protection.get_replication_groups()
print(repl_group_list)

# Get Replication Group details
repl_group_details = CONN.protection.get_replication_group_details(
    repl_group_list[0]["id"],
)
print(repl_group_details)

# Get Replication Group by name
repl_group_details = CONN.protection.get_replication_group_details_by_name(
    repl_group_list[0]["name"],
)
print(repl_group_details)
