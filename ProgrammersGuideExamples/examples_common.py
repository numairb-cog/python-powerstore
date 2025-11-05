# Copyright: (c) 2025, Dell Technologies

"""Common utilities for ProgrammersGuideExamples"""

import os

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv():
        """No-op if python-dotenv is not installed"""


def create_conn():
    """Create and return a PowerStoreConn instance using environment variables.

    Environment variables:
        POWERSTORE_USERNAME: PowerStore username
        POWERSTORE_PASSWORD: PowerStore password
        POWERSTORE_IP: PowerStore IP address
        POWERSTORE_VERIFY_SSL: SSL verification (True/False, default: True)
        POWERSTORE_APP_TYPE: Application type (default: PyPowerStore)
        POWERSTORE_TIMEOUT: Connection timeout in seconds (default: 180.0)

    Returns:
        PowerStoreConn: Configured PowerStore connection instance
    """
    from PyPowerStore import powerstore_conn

    load_dotenv()

    return powerstore_conn.PowerStoreConn(
        username=os.getenv('POWERSTORE_USERNAME'),
        password=os.getenv('POWERSTORE_PASSWORD'),
        server_ip=os.getenv('POWERSTORE_IP'),
        verify=os.getenv('POWERSTORE_VERIFY_SSL', 'True').lower() == 'true',
        application_type=os.getenv('POWERSTORE_APP_TYPE', 'PyPowerStore'),
        timeout=float(os.getenv('POWERSTORE_TIMEOUT', '180.0')),
    )
