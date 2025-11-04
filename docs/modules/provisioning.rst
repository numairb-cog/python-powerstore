Provisioning
============

The ``Provisioning`` module is the most comprehensive module in PyPowerStore, providing functionality for managing block storage and file storage resources on PowerStore arrays.

Overview
--------

The Provisioning module handles:

- **Block Storage**: Volumes, Volume Groups, Hosts, Host Groups
- **File Storage**: NAS Servers, Filesystems, NFS Exports, SMB Shares
- **Data Management**: Cloning, Refresh, Restore operations
- **Quotas**: Tree Quotas and User Quotas
- **Metro Volumes**: Metro volume configuration for high availability

Accessing the Module
--------------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Access provisioning operations
    volumes = conn.provisioning.get_volumes()

Volume Operations
-----------------

Volumes are the primary block storage objects in PowerStore.

Creating Volumes
^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create a simple volume
    volume = conn.provisioning.create_volume(
        name='my-volume',
        size=1073741824  # Size in bytes (1 GB)
    )
    
    # Create volume with all options
    volume = conn.provisioning.create_volume(
        name='my-volume',
        size=10737418240,  # 10 GB
        description='Production database volume',
        volume_group_id='vg-123',
        protection_policy_id='pp-456',
        performance_policy_id='perf-789',
        app_type='Oracle',
        appliance_id='appliance-abc'
    )

**Parameters:**

- **name** (str, required): Volume name
- **size** (int, required): Size in bytes
- **description** (str, optional): Volume description
- **volume_group_id** (str, optional): ID of volume group to add volume to
- **protection_policy_id** (str, optional): ID of protection policy to apply
- **performance_policy_id** (str, optional): ID of performance policy
- **app_type** (str, optional): Application type (Oracle, SQL_Server, etc.) - requires PowerStore 2.1.0.0+
- **app_type_other** (str, optional): Custom application type when app_type='Other'
- **appliance_id** (str, optional): ID of appliance to create volume on

Listing and Getting Volumes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all volumes
    volumes = conn.provisioning.get_volumes()
    
    # Get volumes with filtering
    prod_volumes = conn.provisioning.get_volumes(
        filter_dict={'name': 'like.*prod*'}
    )
    
    # Get all volumes across all pages
    all_volumes = conn.provisioning.get_volumes(all_pages=True)
    
    # Get specific volume by ID
    volume = conn.provisioning.get_volume_details(volume_id='vol-123')
    
    # Get volume by name (returns list)
    volumes = conn.provisioning.get_volume_by_name(volume_name='my-volume')

Modifying Volumes
^^^^^^^^^^^^^^^^^

.. code-block:: python

    conn.provisioning.modify_volume(
        volume_id='vol-123',
        name='renamed-volume',
        description='Updated description',
        size=21474836480,  # Expand to 20 GB
        protection_policy_id='new-policy-id'
    )

**Note:** Volume size can only be expanded, not reduced.

Deleting Volumes
^^^^^^^^^^^^^^^^

.. code-block:: python

    conn.provisioning.delete_volume(volume_id='vol-123')

Cloning Volumes
^^^^^^^^^^^^^^^

.. code-block:: python

    # Clone a volume
    clone = conn.provisioning.clone_volume(
        volume_id='vol-123',
        name='cloned-volume',
        description='Clone for testing',
        host_id='host-456',  # Optional: map to host
        host_group_id='hg-789'  # Optional: map to host group
    )

Refresh and Restore Operations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Refresh volume from another volume
    snapshot = conn.provisioning.refresh_volume(
        volume_id='vol-123',
        volume_id_to_refresh_from='vol-456',
        create_backup_snap=True  # Create backup before refresh
    )
    
    # Restore volume from snapshot
    conn.provisioning.restore_volume(
        volume_id='vol-123',
        snap_id_to_restore_from='snap-789',
        create_backup_snap=True
    )

Metro Volume Configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Metro volumes provide high availability across two PowerStore arrays:

.. code-block:: python

    # Configure metro volume
    conn.provisioning.configure_metro_volume(
        volume_id='vol-123',
        remote_system_id='remote-system-456'
    )
    
    # End metro configuration
    conn.provisioning.end_volume_metro_config(
        volume_id='vol-123',
        delete_remote_volume=True
    )

**Note:** Metro volume features require PowerStore 3.0.0.0 (Foot Hill Prime) or higher.

Host Operations
---------------

Hosts represent servers or compute nodes that will access volumes.

Creating Hosts
^^^^^^^^^^^^^^

.. code-block:: python

    initiators = [
        {
            'port_name': 'iqn.1998-01.com.vmware:host-12345',
            'port_type': 'iSCSI'
        },
        {
            'port_name': '21:00:00:24:ff:12:34:56',
            'port_type': 'FC'
        }
    ]
    
    host = conn.provisioning.create_host(
        name='my-host',
        os_type='Linux',  # Linux, Windows, ESXi, etc.
        initiators=initiators,
        description='Database server'
    )

**Initiator Parameters:**

- **port_name** (str, required): WWN for FC or IQN for iSCSI
- **port_type** (str, required): 'FC' or 'iSCSI'
- **chap_single_username** (str, optional): CHAP username for iSCSI
- **chap_single_password** (str, optional): CHAP password for iSCSI
- **chap_mutual_username** (str, optional): Mutual CHAP username
- **chap_mutual_password** (str, optional): Mutual CHAP password

Listing and Getting Hosts
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all hosts
    hosts = conn.provisioning.get_hosts()
    
    # Get host by ID
    host = conn.provisioning.get_host_details(host_id='host-123')
    
    # Get host by name
    hosts = conn.provisioning.get_host_by_name(host_name='my-host')

Managing Host Initiators
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Add initiators to existing host
    conn.provisioning.add_initiators_to_host(
        host_id='host-123',
        initiators=[
            {
                'port_name': 'iqn.1998-01.com.vmware:new-initiator',
                'port_type': 'iSCSI'
            }
        ]
    )
    
    # Remove initiators from host
    conn.provisioning.remove_initiators_from_host(
        host_id='host-123',
        initiators=[
            {
                'port_name': 'iqn.1998-01.com.vmware:old-initiator',
                'port_type': 'iSCSI'
            }
        ]
    )

Modifying and Deleting Hosts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Modify host
    conn.provisioning.modify_host(
        host_id='host-123',
        name='renamed-host',
        description='Updated description'
    )
    
    # Delete host
    conn.provisioning.delete_host(host_id='host-123')

Volume-to-Host Mapping
-----------------------

Map volumes to hosts to make them accessible to the host.

Mapping Operations
^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Map volume to host
    conn.provisioning.map_volume_to_host(
        volume_id='vol-123',
        host_id='host-456',
        logical_unit_number=10  # Optional: specific LUN number
    )
    
    # Unmap volume from host
    conn.provisioning.unmap_volume_from_host(
        volume_id='vol-123',
        host_id='host-456'
    )
    
    # Get host-volume mappings
    mappings = conn.provisioning.get_host_volume_mapping(
        volume_id='vol-123'
    )

Host Group Operations
---------------------

Host groups allow you to manage multiple hosts as a single entity.

Creating Host Groups
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create host group
    host_group = conn.provisioning.create_host_group(
        name='my-host-group',
        host_ids=['host-123', 'host-456'],
        description='Production database cluster'
    )

Managing Host Groups
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all host groups
    host_groups = conn.provisioning.get_host_group_list()
    
    # Get host group by ID
    hg = conn.provisioning.get_host_group_details(host_group_id='hg-123')
    
    # Get host group by name
    hgs = conn.provisioning.get_host_group_by_name(name='my-host-group')
    
    # Get hosts in a host group
    hosts = conn.provisioning.get_hosts_from_host_group(host_group_id='hg-123')
    
    # Add hosts to host group
    conn.provisioning.add_hosts_to_host_group(
        host_group_id='hg-123',
        host_ids=['host-789']
    )
    
    # Remove hosts from host group
    conn.provisioning.remove_hosts_from_host_group(
        host_group_id='hg-123',
        host_ids=['host-456']
    )
    
    # Modify host group
    conn.provisioning.modify_host_group(
        host_group_id='hg-123',
        name='renamed-host-group',
        description='Updated description'
    )
    
    # Delete host group
    conn.provisioning.delete_host_group(host_group_id='hg-123')

Mapping to Host Groups
^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Map volume to host group
    conn.provisioning.map_volume_to_host_group(
        volume_id='vol-123',
        host_group_id='hg-456'
    )
    
    # Unmap volume from host group
    conn.provisioning.unmap_volume_from_host_group(
        volume_id='vol-123',
        host_group_id='hg-456'
    )

Volume Group Operations
-----------------------

Volume groups allow you to manage multiple volumes as a single entity, useful for consistent snapshots across volumes.

Creating Volume Groups
^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create volume group
    volume_group = conn.provisioning.create_volume_group(
        name='my-volume-group',
        description='Database volume group',
        volume_ids=['vol-123', 'vol-456'],
        protection_policy_id='pp-789'
    )

Managing Volume Groups
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all volume groups
    vgs = conn.provisioning.get_volume_group_list()
    
    # Get volume group by ID
    vg = conn.provisioning.get_volume_group_details(volume_group_id='vg-123')
    
    # Get volume group by name
    vgs = conn.provisioning.get_volume_group_by_name(name='my-volume-group')
    
    # Get volumes in a volume group
    volumes = conn.provisioning.get_volumes_from_volume_group(
        volume_group_id='vg-123'
    )
    
    # Add volumes to volume group
    conn.provisioning.add_members_to_volume_group(
        volume_group_id='vg-123',
        volume_ids=['vol-789', 'vol-012']
    )
    
    # Remove volumes from volume group
    conn.provisioning.remove_members_from_volume_group(
        volume_group_id='vg-123',
        volume_ids=['vol-456']
    )
    
    # Modify volume group
    conn.provisioning.modify_volume_group(
        volume_group_id='vg-123',
        name='renamed-volume-group',
        description='Updated description'
    )
    
    # Delete volume group
    conn.provisioning.delete_volume_group(volume_group_id='vg-123')

Volume Group Cloning and Refresh
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Clone volume group
    clone = conn.provisioning.clone_volume_group(
        volume_group_id='vg-123',
        name='cloned-vg',
        description='Test clone'
    )
    
    # Refresh volume group from another volume group
    conn.provisioning.refresh_volume_group(
        volume_group_id='vg-123',
        volume_group_id_to_refresh_from='vg-456',
        create_backup_snap=True
    )
    
    # Restore volume group from snapshot
    conn.provisioning.restore_volume_group(
        volume_group_id='vg-123',
        snap_id_to_restore_from='snap-789',
        create_backup_snap=True
    )

NAS Server Operations
---------------------

NAS servers provide the foundation for file storage, hosting filesystems and file shares.

Creating NAS Servers
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    nas_server = conn.provisioning.create_nasserver(
        name='my-nas-server',
        description='File server for department',
        current_node_id='node-123',  # Optional: preferred node
        default_unix_user='nobody',
        default_windows_user='Guest'
    )

Managing NAS Servers
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all NAS servers
    nas_servers = conn.provisioning.get_nas_servers()
    
    # Get NAS server by ID
    nas = conn.provisioning.get_nas_server_details(nas_server_id='nas-123')
    
    # Get NAS server by name
    nas_list = conn.provisioning.get_nas_server_by_name(name='my-nas-server')
    
    # Modify NAS server
    conn.provisioning.modify_nasserver(
        nasserver_id='nas-123',
        name='renamed-nas-server',
        description='Updated description'
    )
    
    # Delete NAS server
    conn.provisioning.delete_nasserver(nasserver_id='nas-123')

Filesystem Operations
---------------------

Filesystems are created on NAS servers and provide storage for file shares.

Creating Filesystems
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    filesystem = conn.provisioning.create_filesystem(
        name='my-filesystem',
        nas_server_id='nas-123',
        size=10737418240,  # 10 GB
        description='Department shared storage',
        access_policy='UNIX',  # UNIX, Windows, or Native
        locking_policy='Advisory',  # Advisory or Mandatory
        folder_rename_policy='All_Allowed',
        is_smb_sync_writes_enabled=False,
        is_smb_no_notify_enabled=False,
        is_smb_op_locks_enabled=True,
        is_smb_notify_on_access_enabled=False,
        is_smb_notify_on_write_enabled=False,
        smb_notify_on_change_dir_depth=512,
        protection_policy_id='pp-456'
    )

Managing Filesystems
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all filesystems
    filesystems = conn.provisioning.get_file_systems()
    
    # Get filesystem by ID
    fs = conn.provisioning.get_filesystem_details(filesystem_id='fs-123')
    
    # Get filesystem by name
    fs_list = conn.provisioning.get_filesystem_by_name(name='my-filesystem')
    
    # Modify filesystem
    conn.provisioning.modify_filesystem(
        filesystem_id='fs-123',
        description='Updated filesystem',
        size=21474836480  # Expand to 20 GB
    )
    
    # Delete filesystem
    conn.provisioning.delete_filesystem(filesystem_id='fs-123')

Filesystem Cloning and Operations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Clone filesystem
    clone = conn.provisioning.clone_filesystem(
        filesystem_id='fs-123',
        name='cloned-filesystem',
        description='Test clone'
    )
    
    # Refresh filesystem from another filesystem
    conn.provisioning.refresh_filesystem(
        filesystem_id='fs-123',
        filesystem_id_to_refresh_from='fs-456'
    )
    
    # Restore filesystem from snapshot
    conn.provisioning.restore_filesystem(
        filesystem_id='fs-123',
        snap_id_to_restore_from='snap-789'
    )
    
    # Get filesystem snapshots
    snapshots = conn.provisioning.get_snapshots_filesystem(
        filesystem_id='fs-123'
    )

NFS Export Operations
---------------------

NFS exports make filesystems accessible via NFS protocol.

Creating NFS Exports
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    nfs_export = conn.provisioning.create_nfs_export(
        name='my-nfs-export',
        filesystem_id='fs-123',
        path='/export-path',  # Optional: defaults to /
        description='NFS export for Linux clients',
        default_access='Read_Write',  # No_Access, Read_Only, Read_Write, Root
        min_security='SYS',  # SYS, Kerberos, Kerberos_With_Integrity, Kerberos_With_Encryption
        no_access_hosts=['192.168.1.100'],  # Optional: hosts to deny
        read_only_hosts=['192.168.1.101'],  # Optional: read-only access
        read_write_hosts=['192.168.1.102'],  # Optional: read-write access
        read_write_root_hosts=['192.168.1.103']  # Optional: root access
    )

Managing NFS Exports
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all NFS exports
    exports = conn.provisioning.get_nfs_exports()
    
    # Get NFS export by ID
    export = conn.provisioning.get_nfs_export_details(nfs_export_id='nfs-123')
    
    # Get NFS export by name
    exports = conn.provisioning.get_nfs_export_details_by_name(
        name='my-nfs-export'
    )
    
    # Modify NFS export
    conn.provisioning.modify_nfs_export(
        nfs_export_id='nfs-123',
        description='Updated NFS export',
        default_access='Read_Only'
    )
    
    # Delete NFS export
    conn.provisioning.delete_nfs_export(nfs_export_id='nfs-123')

SMB Share Operations
--------------------

SMB shares make filesystems accessible via SMB/CIFS protocol for Windows clients.

Creating SMB Shares
^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    smb_share = conn.provisioning.create_smb_share(
        name='my-smb-share',
        filesystem_id='fs-123',
        path='/share-path',  # Optional: defaults to /
        description='SMB share for Windows clients',
        is_continuous_availability_enabled=False,
        is_encryption_enabled=False,
        is_abe_enabled=False,  # Access-based enumeration
        is_branch_cache_enabled=False,
        offline_availability='Documents'  # Manual, Documents, Programs, None
    )

Managing SMB Shares
^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all SMB shares
    shares = conn.provisioning.get_smb_shares()
    
    # Get SMB share by ID
    share = conn.provisioning.get_smb_share(smb_share_id='smb-123')
    
    # Get SMB share by name
    shares = conn.provisioning.get_smb_share_by_name(name='my-smb-share')
    
    # Modify SMB share
    conn.provisioning.update_smb_share(
        smb_share_id='smb-123',
        description='Updated SMB share',
        is_encryption_enabled=True
    )
    
    # Delete SMB share
    conn.provisioning.delete_smb_share(smb_share_id='smb-123')

Tree Quota Operations
---------------------

Tree quotas limit the storage capacity for directories on filesystems.

Managing Tree Quotas
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create tree quota
    tree_quota = conn.provisioning.create_tree_quota(
        filesystem_id='fs-123',
        path='/department/engineering',
        description='Engineering department quota',
        hard_limit=107374182400,  # 100 GB hard limit
        soft_limit=96636764160,   # 90 GB soft limit
        is_user_quotas_enforced=True
    )
    
    # Get tree quotas for filesystem
    quotas = conn.provisioning.get_tree_quotas(
        filesystem_id='fs-123'
    )
    
    # Get tree quota by ID
    quota = conn.provisioning.get_tree_quota_details(tree_quota_id='tq-123')
    
    # Get tree quota by path
    quota = conn.provisioning.get_tree_quota_by_path(
        filesystem_id='fs-123',
        path='/department/engineering'
    )
    
    # Modify tree quota
    conn.provisioning.modify_tree_quota(
        tree_quota_id='tq-123',
        hard_limit=214748364800,  # Increase to 200 GB
        description='Updated quota limits'
    )
    
    # Delete tree quota
    conn.provisioning.delete_tree_quota(tree_quota_id='tq-123')

User Quota Operations
---------------------

User quotas limit the storage capacity for individual users on filesystems.

Managing User Quotas
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create user quota
    user_quota = conn.provisioning.create_user_quota(
        filesystem_id='fs-123',
        tree_quota_id='tq-456',  # Optional: tree quota to associate with
        uid=1001,  # Unix user ID
        unix_name='jdoe',  # Optional: Unix username
        windows_name='DOMAIN\\jdoe',  # Optional: Windows username
        windows_sid='S-1-5-21-...',  # Optional: Windows SID
        hard_limit=10737418240,  # 10 GB hard limit
        soft_limit=9663676416   # 9 GB soft limit
    )
    
    # Get user quotas for filesystem
    quotas = conn.provisioning.get_user_quotas(
        filesystem_id='fs-123'
    )
    
    # Get user quotas for tree quota
    quotas = conn.provisioning.get_user_quotas_by_tree_quota(
        tree_quota_id='tq-456'
    )
    
    # Get user quota by ID
    quota = conn.provisioning.get_user_quota_details(user_quota_id='uq-123')
    
    # Get user quota by UID
    quota = conn.provisioning.get_user_quota_by_uid(
        filesystem_id='fs-123',
        uid=1001
    )
    
    # Modify user quota
    conn.provisioning.modify_user_quota(
        user_quota_id='uq-123',
        hard_limit=21474836480  # Increase to 20 GB
    )
    
    # Delete user quota
    conn.provisioning.delete_user_quota(user_quota_id='uq-123')

System Information
------------------

Getting Array Information
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get array version
    version = conn.provisioning.get_array_version()
    print(f"PowerStore version: {version}")
    
    # Get cluster list
    clusters = conn.provisioning.get_cluster_list()
    
    # Get nodes
    nodes = conn.provisioning.get_nodes()

Complete Examples
-----------------

Block Storage Workflow
^^^^^^^^^^^^^^^^^^^^^^

Complete example: Create volume, create host, map volume, unmount and clean up.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Create volume
        volume = conn.provisioning.create_volume(
            name='database-vol-01',
            size=107374182400,  # 100 GB
            description='Production database volume'
        )
        print(f"Created volume: {volume['id']}")
        
        # Create host
        host = conn.provisioning.create_host(
            name='db-server-01',
            os_type='Linux',
            initiators=[{
                'port_name': 'iqn.1998-01.com.vmware:db-server-01',
                'port_type': 'iSCSI'
            }]
        )
        print(f"Created host: {host['id']}")
        
        # Map volume to host
        conn.provisioning.map_volume_to_host(
            volume_id=volume['id'],
            host_id=host['id']
        )
        print("Volume mapped to host")
        
        # Get mapping information
        mappings = conn.provisioning.get_host_volume_mapping(
            volume_id=volume['id']
        )
        print(f"Mappings: {mappings}")
        
    finally:
        # Cleanup
        conn.provisioning.unmap_volume_from_host(
            volume_id=volume['id'],
            host_id=host['id']
        )
        conn.provisioning.delete_host(host_id=host['id'])
        conn.provisioning.delete_volume(volume_id=volume['id'])
        print("Cleanup completed")

File Storage Workflow
^^^^^^^^^^^^^^^^^^^^^

Complete example: Create NAS server, filesystem, and NFS export.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Create NAS server
        nas_server = conn.provisioning.create_nasserver(
            name='file-server-01',
            description='Department file server'
        )
        print(f"Created NAS server: {nas_server['id']}")
        
        # Create filesystem
        filesystem = conn.provisioning.create_filesystem(
            name='shared-data',
            nas_server_id=nas_server['id'],
            size=107374182400,  # 100 GB
            description='Shared department data',
            access_policy='UNIX'
        )
        print(f"Created filesystem: {filesystem['id']}")
        
        # Create NFS export
        nfs_export = conn.provisioning.create_nfs_export(
            name='shared-data-export',
            filesystem_id=filesystem['id'],
            path='/',
            default_access='Read_Write',
            read_write_hosts=['192.168.1.0/24']
        )
        print(f"Created NFS export: {nfs_export['id']}")
        print("File share is ready for use")
        
    except Exception as e:
        print(f"Error: {e}")
        # Cleanup on error
        if 'nfs_export' in locals():
            conn.provisioning.delete_nfs_export(nfs_export_id=nfs_export['id'])
        if 'filesystem' in locals():
            conn.provisioning.delete_filesystem(filesystem_id=filesystem['id'])
        if 'nas_server' in locals():
            conn.provisioning.delete_nasserver(nasserver_id=nas_server['id'])

See Also
--------

- :doc:`protection` - Snapshot and replication operations
- :doc:`configuration` - System configuration
- :doc:`../use_cases` - Common workflow examples
- :doc:`../getting_started` - Basic usage and setup
