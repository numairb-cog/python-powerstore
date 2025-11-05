# Copyright: (c) 2024, Dell Technologies

"""Discovered Appliance operations"""

# pylint: disable=duplicate-code

from ProgrammersGuideExamples.examples_common import create_conn

CONN = create_conn()
print(CONN)

# Get Discovered appliances list
discovered_appliances_list = CONN.config_mgmt.get_discovered_appliances()
print(discovered_appliances_list)
