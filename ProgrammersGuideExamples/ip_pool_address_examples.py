# Copyright: (c) 2024, Dell Technologies

"""IP Pool Address Operations"""

# pylint: disable=duplicate-code

from ProgrammersGuideExamples.examples_common import create_conn

CONN = create_conn()
print(CONN)

# Retrieve the IP's which are associated with particular network
filters = {"network_id": "eq." + "NW6"}
IP_POOL_LIST = CONN.config_mgmt.get_ip_pool_address(filter_dict=filters)
print(IP_POOL_LIST)
