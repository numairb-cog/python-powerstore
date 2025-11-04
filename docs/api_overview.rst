API Overview
============

This document provides a high-level overview of the PyPowerStore SDK architecture, authentication mechanisms, and common patterns.

Architecture
------------

PyPowerStore follows a layered facade pattern with dependency injection:

.. code-block:: text

    User Code
        ↓
    PowerStoreConn (facade)
        ↓
    Functional Modules (provisioning, protection, config_mgmt, etc.)
        ↓
    Client (HTTP transport) + AuthenticationManager (sessions)
        ↓
    PowerStore REST API

Main Components
^^^^^^^^^^^^^^^

**PowerStoreConn**
    The primary entry point and facade for the entire library. Instantiates all functional modules and provides a unified interface.

**Provisioning**
    The most important module, handling block storage operations (volumes, hosts, volume groups, NAS servers, filesystems).

**ProtectionFunctions**
    Manages data protection through snapshots, snapshot rules, protection policies, and replication.

**Configuration**
    Handles system-level configuration including networks, users, clusters, appliances, and security settings.

**MetricsFunctions**
    Collects performance metrics from PowerStore entities.

**File Service Modules**
    Specialized modules for file services: FileInterface, FileDNS, FileNIS, NFSServer, SMBServer, SNMPServer.

Module Initialization
^^^^^^^^^^^^^^^^^^^^^

When you create a ``PowerStoreConn`` instance, it automatically initializes all modules:

.. code-block:: python

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # All modules are now available:
    conn.provisioning    # Block storage operations
    conn.protection      # Data protection
    conn.config_mgmt     # System configuration
    conn.metrics         # Performance metrics
    conn.file_interface  # File network interfaces
    conn.smb_server      # SMB server management
    conn.nfs_server      # NFS server management
    conn.file_dns        # File DNS configuration
    conn.file_nis        # File NIS configuration
    conn.snmp_server     # SNMP monitoring

All modules share the same authentication session and server connection, ensuring efficient resource usage.

Authentication and Session Management
--------------------------------------

PyPowerStore uses token-based authentication with automatic session management.

Authentication Flow
^^^^^^^^^^^^^^^^^^^

1. First API call triggers login to ``/api/rest/login_session``
2. Stores authentication token (``DELL-EMC-TOKEN``) and session cookie
3. Includes token and cookie in all subsequent requests
4. Tracks session creation time and idle timeout
5. Automatically re-authenticates when session expires

Session Lifecycle
^^^^^^^^^^^^^^^^^

.. code-block:: python

    from PyPowerStore import powerstore_conn

    # Connection is established but not authenticated yet
    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # First API call triggers authentication
    volumes = conn.provisioning.get_volumes()  # Login happens here
    
    # Subsequent calls reuse the session
    hosts = conn.provisioning.get_hosts()  # Uses existing session
    
    # If idle_timeout expires, automatic re-authentication occurs
    # You don't need to handle this manually

Session Timeout
^^^^^^^^^^^^^^^

Sessions have an ``idle_timeout`` value returned from the login API. PyPowerStore automatically:

- Checks if ``current_time - creation_time > idle_timeout``
- Re-authenticates if the session has expired
- Continues the operation seamlessly

Common Patterns
---------------

CRUD Operations
^^^^^^^^^^^^^^^

Most entities in PyPowerStore follow a consistent CRUD pattern:

.. code-block:: python

    # CREATE
    entity = conn.module.create_entity(name='my-entity', **params)
    entity_id = entity['id']
    
    # READ (list)
    entities = conn.module.get_entities()
    
    # READ (by ID)
    details = conn.module.get_entity_details(entity_id=entity_id)
    
    # READ (by name)
    entity = conn.module.get_entity_by_name(name='my-entity')
    
    # UPDATE
    conn.module.modify_entity(entity_id=entity_id, name='new-name')
    
    # DELETE
    conn.module.delete_entity(entity_id=entity_id)

Filtering Results
^^^^^^^^^^^^^^^^^

Most ``get_*`` methods support filtering using the ``filter_dict`` parameter:

.. code-block:: python

    # Filter by exact match
    volumes = conn.provisioning.get_volumes(
        filter_dict={'name': 'eq.my-volume'}
    )
    
    # Filter by pattern
    volumes = conn.provisioning.get_volumes(
        filter_dict={'name': 'like.*test*'}
    )
    
    # Multiple filters
    volumes = conn.provisioning.get_volumes(
        filter_dict={
            'name': 'like.*prod*',
            'size': 'gt.1073741824'  # Greater than 1GB
        }
    )

Filter operators include:

- ``eq.`` - Equals
- ``like.`` - Pattern match (supports wildcards)
- ``gt.`` - Greater than
- ``lt.`` - Less than
- ``gte.`` - Greater than or equal
- ``lte.`` - Less than or equal

Pagination
^^^^^^^^^^

For large result sets, use the ``all_pages`` parameter:

.. code-block:: python

    # Get only first page (default, up to 100 items)
    volumes = conn.provisioning.get_volumes()
    
    # Get all pages automatically
    all_volumes = conn.provisioning.get_volumes(all_pages=True)

When ``all_pages=True``, PyPowerStore automatically:

1. Detects ``206 Partial Content`` responses
2. Extracts total size from ``Content-Range`` header
3. Makes additional requests with ``Range`` headers
4. Concatenates all results into a single list

Error Handling
^^^^^^^^^^^^^^

PyPowerStore raises ``PowerStoreException`` for API errors:

.. code-block:: python

    from PyPowerStore.utils.exception import PowerStoreException

    try:
        volume = conn.provisioning.create_volume(
            name='test-volume',
            size=1073741824
        )
    except PowerStoreException as e:
        print(f"Error type: {e.err_code}")
        print(f"Message: {e.msg}")
        print(f"HTTP status: {e.status_code}")

Exception types include:

- ``HTTP_ERR`` - HTTP protocol errors
- ``CONNECTION_ERROR`` - Network connection issues
- ``TIMEOUT_ERROR`` - Request timeout
- ``SSL_ERROR`` - SSL certificate validation errors
- ``VALUE_ERROR`` - Invalid parameter values

Version Compatibility
---------------------

PyPowerStore supports multiple PowerStore firmware versions with conditional feature availability.

Supported Versions
^^^^^^^^^^^^^^^^^^

- **Foot Hill (2.0.0.0)** - Base version with core features
- **Foot Hill Prime (3.0.0.0)** - Added metro volume support, file events
- **Victory (4.0.0.0)** - Latest features

Version Detection
^^^^^^^^^^^^^^^^^

PyPowerStore automatically detects the array version and adjusts behavior:

.. code-block:: python

    # Internal version checks (handled automatically)
    if helpers.is_foot_hill_or_higher():
        # Use enhanced features available in 2.0.0.0+
        pass
    
    if helpers.is_foot_hill_prime_or_higher():
        # Use metro volume features available in 3.0.0.0+
        pass

Version-Specific Features
^^^^^^^^^^^^^^^^^^^^^^^^^^

**Foot Hill (2.0.0.0+)**

- Enhanced network queries
- Remote support configuration
- Protocol mode in security configs

**Foot Hill Prime (3.0.0.0+)**

- Metro volume configuration
- File system events
- Extended replication session details

You don't need to manually check versions - PyPowerStore handles this automatically.

Data Types and Payloads
-----------------------

Request Payloads
^^^^^^^^^^^^^^^^

Create and modify operations typically accept keyword arguments:

.. code-block:: python

    # Simple parameters
    volume = conn.provisioning.create_volume(
        name='my-volume',
        size=1073741824,
        description='Test volume'
    )
    
    # Complex parameters (lists, dicts)
    host = conn.provisioning.create_host(
        name='my-host',
        os_type='Linux',
        initiators=[
            {
                'port_name': 'iqn.1998-01.com.vmware:host-123',
                'port_type': 'iSCSI',
                'chap_single_username': 'user',
                'chap_single_password': 'pass123'
            }
        ]
    )

Response Format
^^^^^^^^^^^^^^^

API responses are Python dictionaries or lists:

.. code-block:: python

    # Single entity (dict)
    volume = conn.provisioning.create_volume(name='vol', size=1073741824)
    # Returns: {'id': 'abc-123', 'name': 'vol', 'size': 1073741824, ...}
    
    # Multiple entities (list of dicts)
    volumes = conn.provisioning.get_volumes()
    # Returns: [{'id': '1', 'name': 'vol1'}, {'id': '2', 'name': 'vol2'}, ...]
    
    # Details with nested objects
    details = conn.provisioning.get_volume_details(volume_id='abc-123')
    # Returns: {
    #     'id': 'abc-123',
    #     'name': 'vol',
    #     'appliance_id': 'def-456',
    #     'volume_groups': [{'id': 'vg-1', 'name': 'my-vg'}],
    #     ...
    # }

Best Practices
--------------

Connection Management
^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create connection once, reuse throughout your application
    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Don't create new connections for each operation
    # Bad: conn = PowerStoreConn(...) for every API call
    # Good: Create once, reuse multiple times

Resource Cleanup
^^^^^^^^^^^^^^^^

.. code-block:: python

    # Always clean up resources in reverse order of creation
    try:
        volume = conn.provisioning.create_volume(name='vol', size=1073741824)
        host = conn.provisioning.create_host(name='host', os_type='Linux', ...)
        conn.provisioning.map_volume_to_host(volume['id'], host['id'])
        
        # ... use the mapping ...
        
    finally:
        # Cleanup in reverse order
        conn.provisioning.unmap_volume_from_host(volume['id'], host['id'])
        conn.provisioning.delete_host(host_id=host['id'])
        conn.provisioning.delete_volume(volume_id=volume['id'])

Entity Relationships
^^^^^^^^^^^^^^^^^^^^

Understand relationships between entities:

.. code-block:: python

    # Volume → Host (via mapping)
    # Volume → VolumeGroup (via membership)
    # Volume → ProtectionPolicy (via association)
    # Filesystem → NASServer (parent relationship)
    # NFSExport → Filesystem (parent relationship)

Always ensure parent entities exist before creating child entities.

Performance Optimization
^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Use filtering to reduce data transfer
    specific_volumes = conn.provisioning.get_volumes(
        filter_dict={'name': 'like.*prod*'}
    )
    
    # Use all_pages judiciously (only when you need all data)
    if need_all_data:
        all_volumes = conn.provisioning.get_volumes(all_pages=True)
    else:
        first_page = conn.provisioning.get_volumes()  # Faster

Next Steps
----------

- Review the :doc:`modules/index` for detailed module documentation
- Explore :doc:`use_cases` for common workflow patterns
- Browse the ``ProgrammersGuideExamples/`` directory for more examples
