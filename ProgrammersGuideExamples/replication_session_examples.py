# Copyright: (c) 2024, Dell Technologies

"""Replication session Operations"""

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

# Get replication session details using ID
RESP = CONN.protection.get_replication_session_details(
    session_id="24f4236f-f7b6-4ae1-8130-8463b256fae6",
)
print(RESP)

# Pause the replication session
RESP = CONN.protection.pause_replication_session(
    session_id="24f4236f-f7b6-4ae1-8130-8463b256fae6",
)
print(RESP)

# Failover the replication session
RESP = CONN.protection.failover_replication_session(
    session_id="24f4236f-f7b6-4ae1-8130-8463b256fae6",
)
print(RESP)

# Sync the replication session
RESP = CONN.protection.sync_replication_session(
    session_id="24f4236f-f7b6-4ae1-8130-8463b256fae6",
)
print(RESP)

# Modify the role of the replication session
RESP = CONN.protection.modify_replication_session(
    session_id="24f4236f-f7b6-4ae1-8130-8463b256fae6", role="Metro_Preferred",
)
print(RESP)
