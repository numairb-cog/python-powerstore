# Copyright: (c) 2025, Dell Technologies

"""Local User Operations"""

# pylint: disable=invalid-name,assignment-from-none,duplicate-code

import os
from PyPowerStore import powerstore_conn

CONN = powerstore_conn.PowerStoreConn(
    username=os.getenv('POWERSTORE_USERNAME'),
    password=os.getenv('POWERSTORE_PASSWORD'),
    server_ip=os.getenv('POWERSTORE_SERVER_IP'),
    verify=True,
    application_type="<Application>",
)

pprint ((CONN.metrics.get_performance_metrics(
    entity="performance_metrics_by_appliance", entity_id="A1",
                                     interval="Five_Sec")))
