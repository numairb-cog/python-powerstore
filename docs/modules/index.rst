Modules Reference
=================

This section provides detailed documentation for all PyPowerStore modules.

Core Modules
------------

.. toctree::
   :maxdepth: 2

   powerstore_conn
   provisioning
   protection
   configuration
   metrics

File Service Modules
--------------------

.. toctree::
   :maxdepth: 2

   file_services

Module Overview
---------------

PowerStoreConn
^^^^^^^^^^^^^^

The main entry point and facade for the entire library. All other modules are accessed through this connection object.

See: :doc:`powerstore_conn`

Provisioning
^^^^^^^^^^^^

The most comprehensive module, handling all block storage and file storage provisioning operations including:

- Volumes and Volume Groups
- Hosts and Host Groups
- NAS Servers and Filesystems
- NFS Exports and SMB Shares
- Tree and User Quotas

See: :doc:`provisioning`

Protection
^^^^^^^^^^

Manages data protection through snapshots, policies, and replication:

- Volume, Volume Group, and Filesystem snapshots
- Snapshot rules (interval-based and time-of-day)
- Protection policies
- Replication rules and sessions
- Remote systems

See: :doc:`protection`

Configuration
^^^^^^^^^^^^^

Handles all system-level configuration:

- Network configuration
- Cluster and appliance management
- User and role management (local and LDAP)
- Security configuration and certificates
- DNS, NTP, SMTP configuration
- vCenter integration
- Remote support

See: :doc:`configuration`

Metrics
^^^^^^^

Collects performance metrics from various PowerStore entities:

- Performance data collection
- Multiple time intervals
- Support for various entity types (volumes, appliances, nodes, etc.)

See: :doc:`metrics`

File Services
^^^^^^^^^^^^^

Specialized modules for file service configuration:

- File network interfaces
- SMB server management
- NFS server management
- File DNS configuration
- File NIS configuration
- SNMP monitoring

See: :doc:`file_services`
