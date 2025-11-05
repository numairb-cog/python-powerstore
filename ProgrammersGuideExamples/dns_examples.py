# Copyright: (c) 2024, Dell Technologies

"""DNS operations"""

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

# Getting DNS list
dns_list = CONN.config_mgmt.get_dns_list()
print(dns_list)

# Getting DNS instance details
dns_details = CONN.config_mgmt.get_dns_details(dns_id=dns_list[0]["id"])
print(dns_details)

# Modifying the DNS addresses
modify_dict = {"addresses": ["XX.XX.XX.XX", "XX.XX.XX.YY"]}

resp_modify = CONN.config_mgmt.modify_dns_details(
    dns_id=dns_list[0]["id"], modify_parameters=modify_dict,
)
print(resp_modify)
