# Copyright: (c) 2024, Dell Technologies

"""Remote Support Contact operations"""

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

# Getting Remote Support Contact configurations
remote_support_contact_list = CONN.config_mgmt.get_remote_support_contact_list()
print(remote_support_contact_list)

# Getting Remote Support Contact instance details
remote_support_contact_details = CONN.config_mgmt.get_remote_support_contact_details(
    remote_support_contact_id=remote_support_contact_list[0]["id"],
)
print(remote_support_contact_details)

# Modifying the Remote Support Contact details
modify_dict = {
    "first_name": "abc",
    "last_name": "xyz",
    "email": "abc_xyz@dell.com",
    "phone": "111-222-333-444",
}

resp_modify = CONN.config_mgmt.modify_remote_support_contact_details(
    remote_support_contact_id=remote_support_contact_list[0]["id"],
    modify_parameters=modify_dict,
)
print(resp_modify)
