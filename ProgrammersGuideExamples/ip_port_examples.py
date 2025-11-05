# Copyright: (c) 2024, Dell Technologies

"""IP Port Operations"""

# pylint: disable=duplicate-code

from ProgrammersGuideExamples.examples_common import create_conn

CONN = create_conn()
print(CONN)

# Get IP port details by ip_port_id
IP_PORT_DETAILS = CONN.config_mgmt.get_ip_port_details(ip_port_id="IP_PORT1")
print(IP_PORT_DETAILS)
