PowerStoreConn
==============

The ``PowerStoreConn`` class is the main entry point for the PyPowerStore library. It acts as a facade that initializes and provides access to all functional modules.

Overview
--------

``PowerStoreConn`` establishes a connection to a PowerStore array and automatically initializes all modules with the same authentication session. This ensures efficient resource usage and consistent behavior across all operations.

Class Definition
----------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False,
        application_type='MyApp',
        timeout=120.0,
        enable_log=False,
        port_no=443
    )

Constructor Parameters
----------------------

**username** (str, required)
    PowerStore array username for authentication.

**password** (str, required)
    PowerStore array password for authentication.

**server_ip** (str, required)
    The IP address or hostname of the PowerStore array management interface.

**verify** (bool, optional)
    Whether to verify SSL certificates. Default: ``False``.
    
    - Set to ``True`` to enable SSL certificate verification
    - Set to ``False`` to skip verification (useful for self-signed certificates)

**application_type** (str, optional)
    An identifier for your application. This is logged by PowerStore and can help with tracking API usage. Default: ``None``.

**timeout** (float, optional)
    Request timeout in seconds. Default: ``120.0``.
    
    - Applies to all API requests
    - Includes connection time and read time

**enable_log** (bool, optional)
    Enable detailed logging for debugging. Default: ``False``.
    
    - Set to ``True`` to enable INFO level logging
    - Logs are written to the console
    - Useful for troubleshooting API calls

**port_no** (int, optional)
    Port number for the PowerStore REST API. Default: ``443``.

Available Modules
-----------------

Once initialized, ``PowerStoreConn`` provides access to the following module attributes:

provisioning
^^^^^^^^^^^^

Block and file storage provisioning operations.

.. code-block:: python

    conn.provisioning.get_volumes()
    conn.provisioning.create_volume(name='vol1', size=1073741824)

See: :doc:`provisioning`

protection
^^^^^^^^^^

Data protection through snapshots and replication.

.. code-block:: python

    conn.protection.create_snapshot_rule_by_interval(
        name='daily-snapshots',
        interval='One_Day',
        desired_retention=7
    )

See: :doc:`protection`

config_mgmt
^^^^^^^^^^^

System configuration management.

.. code-block:: python

    conn.config_mgmt.get_networks()
    conn.config_mgmt.get_cluster_details()

See: :doc:`configuration`

metrics
^^^^^^^

Performance metrics collection.

.. code-block:: python

    conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id='volume-123',
        interval='Five_Mins'
    )

See: :doc:`metrics`

file_interface
^^^^^^^^^^^^^^

File network interface management.

.. code-block:: python

    conn.file_interface.get_file_interface_list()

See: :doc:`file_services`

smb_server
^^^^^^^^^^

SMB server management.

.. code-block:: python

    conn.smb_server.get_smb_server_list()

See: :doc:`file_services`

nfs_server
^^^^^^^^^^

NFS server management.

.. code-block:: python

    conn.nfs_server.get_nfs_server_list()

See: :doc:`file_services`

file_dns
^^^^^^^^

File DNS configuration.

.. code-block:: python

    conn.file_dns.get_file_dns_list()

See: :doc:`file_services`

file_nis
^^^^^^^^

File NIS configuration.

.. code-block:: python

    conn.file_nis.get_file_nis_list()

See: :doc:`file_services`

snmp_server
^^^^^^^^^^^

SNMP monitoring configuration.

.. code-block:: python

    conn.snmp_server.get_snmp_managers()

See: :doc:`file_services`

Usage Examples
--------------

Basic Connection
^^^^^^^^^^^^^^^^

.. code-block:: python

    from PyPowerStore import powerstore_conn

    # Connect to PowerStore array
    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='Password123!',
        server_ip='192.168.1.100',
        verify=False
    )

    # Use the connection
    volumes = conn.provisioning.get_volumes()
    print(f"Found {len(volumes)} volumes")

With Application Tracking
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='Password123!',
        server_ip='192.168.1.100',
        verify=False,
        application_type='BackupService-v2.1'
    )

With SSL Verification
^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='Password123!',
        server_ip='powerstore.example.com',
        verify=True  # Requires valid SSL certificate
    )

With Debugging Enabled
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='Password123!',
        server_ip='192.168.1.100',
        verify=False,
        enable_log=True  # Enables detailed logging
    )

    # Now all API calls will be logged
    volumes = conn.provisioning.get_volumes()

Connection Lifecycle
--------------------

Authentication
^^^^^^^^^^^^^^

Authentication is handled automatically on the first API call:

.. code-block:: python

    # Connection is created but not yet authenticated
    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # First API call triggers authentication
    volumes = conn.provisioning.get_volumes()  # Login happens here
    
    # Subsequent calls reuse the authenticated session
    hosts = conn.provisioning.get_hosts()  # Uses existing session

Session Management
^^^^^^^^^^^^^^^^^^

PyPowerStore automatically manages session lifecycle:

- Creates session on first API call
- Tracks session creation time and idle timeout
- Automatically re-authenticates when session expires
- Handles session expiration transparently

You don't need to manually manage sessions or re-authenticate.

Resource Cleanup
^^^^^^^^^^^^^^^^

There is no explicit cleanup or disconnect method. The connection object can be garbage collected normally:

.. code-block:: python

    def provision_volume():
        conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
        volume = conn.provisioning.create_volume(name='vol', size=1073741824)
        return volume['id']
        # Connection is automatically cleaned up when function exits

Best Practices
--------------

Reuse Connections
^^^^^^^^^^^^^^^^^

Create one connection object and reuse it throughout your application:

.. code-block:: python

    # Good: Create once, reuse multiple times
    class PowerStoreManager:
        def __init__(self, username, password, server_ip):
            self.conn = powerstore_conn.PowerStoreConn(
                username, password, server_ip
            )
        
        def create_volume(self, name, size):
            return self.conn.provisioning.create_volume(name, size)
        
        def list_volumes(self):
            return self.conn.provisioning.get_volumes()

    # Bad: Creating new connection for each operation
    def create_volume(name, size):
        conn = powerstore_conn.PowerStoreConn(...)  # Inefficient
        return conn.provisioning.create_volume(name, size)

Error Handling
^^^^^^^^^^^^^^

Always wrap connection and API calls in try-except blocks:

.. code-block:: python

    from PyPowerStore import powerstore_conn
    from PyPowerStore.utils.exception import PowerStoreException

    try:
        conn = powerstore_conn.PowerStoreConn(
            username='admin',
            password='password',
            server_ip='192.168.1.100',
            verify=False
        )
        volumes = conn.provisioning.get_volumes()
    except PowerStoreException as e:
        print(f"PowerStore error: {e.msg}")
        print(f"HTTP status: {e.status_code}")
    except Exception as e:
        print(f"Unexpected error: {e}")

Timeout Configuration
^^^^^^^^^^^^^^^^^^^^^

Adjust timeout based on your network latency and operation complexity:

.. code-block:: python

    # For local networks with fast response times
    conn = powerstore_conn.PowerStoreConn(
        username, password, server_ip,
        timeout=30.0
    )

    # For WAN connections or slow operations
    conn = powerstore_conn.PowerStoreConn(
        username, password, server_ip,
        timeout=300.0  # 5 minutes
    )

See Also
--------

- :doc:`provisioning` - Block and file storage operations
- :doc:`protection` - Data protection and replication
- :doc:`configuration` - System configuration
- :doc:`../api_overview` - Architecture and patterns
- :doc:`../getting_started` - Installation and quick start
