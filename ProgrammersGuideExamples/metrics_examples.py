# Copyright: (c) 2025, Dell Technologies

"""Local User Operations"""

# pylint: disable=invalid-name,assignment-from-none,duplicate-code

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

pprint ((CONN.metrics.get_performance_metrics(
    entity="performance_metrics_by_appliance", entity_id="A1",
                                     interval="Five_Sec")))
