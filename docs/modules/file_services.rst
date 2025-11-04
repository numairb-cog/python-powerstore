File Services
=============

The file services modules provide specialized functionality for managing file-level services on PowerStore arrays, including network interfaces, SMB/NFS servers, DNS, NIS, and SNMP.

Overview
--------

File services modules handle:

- **File Network Interfaces**: IP configuration for NAS connectivity
- **SMB Server**: Windows/CIFS file sharing configuration
- **NFS Server**: Unix/Linux NFS server management
- **File DNS**: DNS configuration for file services
- **File NIS**: NIS/NIS+ configuration for Unix authentication
- **SNMP Server**: SNMP monitoring and management

Accessing File Services
-----------------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Access file services modules
    file_interfaces = conn.file_interface.get_file_interface_list()
    smb_servers = conn.smb_server.get_smb_server_list()
    nfs_servers = conn.nfs_server.get_nfs_server_list()

File Interface Module
---------------------

File interfaces provide IP connectivity for NAS servers.

Managing File Interfaces
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all file interfaces
    interfaces = conn.file_interface.get_file_interface_list()
    
    # Get file interface by ID
    interface = conn.file_interface.get_file_interface_details(
        file_interface_id='fi-123'
    )
    
    # Get file interfaces for a NAS server
    nas_interfaces = conn.file_interface.get_file_interface_by_nas_server_id(
        nas_server_id='nas-123',
        ip_address='192.168.1.100'
    )
    
    # Create file interface
    interface = conn.file_interface.create_file_interface(
        payload={
            'nas_server_id': 'nas-123',
            'ip_address': '192.168.1.100',
            'prefix_length': 24,
            'gateway': '192.168.1.1',
            'vlan_id': 100,
            'name': 'file-interface-01',
            'role': 'Production',
            'is_disabled': False
        }
    )
    
    # Modify file interface
    conn.file_interface.modify_file_interface(
        file_interface_id='fi-123',
        modify_parameters={
            'ip_address': '192.168.1.101',
            'is_disabled': False
        }
    )
    
    # Delete file interface
    conn.file_interface.delete_file_interface(
        file_interface_id='fi-123'
    )

SMB Server Module
-----------------

SMB servers enable Windows file sharing (CIFS/SMB protocol).

Managing SMB Servers
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all SMB servers
    smb_servers = conn.smb_server.get_smb_server_list()
    
    # Get SMB server by ID
    smb = conn.smb_server.get_smb_server_details(
        smb_server_id='smb-123'
    )
    
    # Get SMB server by NAS server
    smb = conn.smb_server.get_smb_server_by_nas_server_id(
        nas_server_id='nas-123'
    )
    
    # Create SMB server (join Active Directory)
    smb_server = conn.smb_server.create_smb_server(
        payload={
            'nas_server_id': 'nas-123',
            'computer_name': 'POWERSTORE01',
            'domain': 'example.com',
            'domain_username': 'admin@example.com',
            'domain_password': 'DomainPassword123!',
            'netbios_name': 'PSTORE01',
            'description': 'SMB server for department'
        }
    )
    
    # Create standalone SMB server (workgroup)
    smb_standalone = conn.smb_server.create_smb_server(
        payload={
            'nas_server_id': 'nas-456',
            'computer_name': 'POWERSTORE02',
            'workgroup': 'WORKGROUP',
            'is_standalone': True,
            'description': 'Standalone SMB server'
        }
    )
    
    # Modify SMB server
    conn.smb_server.modify_smb_server(
        smb_server_id='smb-123',
        modify_parameters={
            'description': 'Updated SMB server description'
        }
    )
    
    # Delete SMB server (unjoin domain)
    conn.smb_server.delete_smb_server(
        smb_server_id='smb-123'
    )

NFS Server Module
-----------------

NFS servers enable Unix/Linux file sharing.

Managing NFS Servers
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all NFS servers
    nfs_servers = conn.nfs_server.get_nfs_server_list()
    
    # Get NFS server by ID
    nfs = conn.nfs_server.get_nfs_server_details(
        nfs_server_id='nfs-123'
    )
    
    # Get NFS server by NAS server
    nfs = conn.nfs_server.get_nfs_server_by_nas_server_id(
        nas_server_id='nas-123'
    )
    
    # Create NFS server
    nfs_server = conn.nfs_server.create_nfs_server(
        payload={
            'nas_server_id': 'nas-123',
            'host_name': 'nfs-server-01.example.com',
            'is_nfsv3_enabled': True,
            'is_nfsv4_enabled': True,
            'is_secure_enabled': False,
            'is_extended_credentials_enabled': True
        }
    )
    
    # Modify NFS server
    conn.nfs_server.modify_nfs_server(
        nfs_server_id='nfs-123',
        modify_parameters={
            'is_nfsv3_enabled': True,
            'is_nfsv4_enabled': True,
            'is_secure_enabled': True
        }
    )
    
    # Delete NFS server
    conn.nfs_server.delete_nfs_server(
        nfs_server_id='nfs-123'
    )

File DNS Module
---------------

File DNS provides name resolution for file services.

Managing File DNS
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all file DNS configurations
    dns_configs = conn.file_dns.get_file_dns_list()
    
    # Get file DNS by ID
    dns = conn.file_dns.get_file_dns_details(
        file_dns_id='fdns-123'
    )
    
    # Get file DNS by NAS server
    dns = conn.file_dns.get_file_dns_by_nas_server_id(
        nas_server_id='nas-123'
    )
    
    # Create file DNS configuration
    dns_config = conn.file_dns.create_file_dns(
        payload={
            'nas_server_id': 'nas-123',
            'domain': 'example.com',
            'addresses': ['192.168.1.10', '192.168.1.11'],
            'transport': 'UDP'
        }
    )
    
    # Modify file DNS
    conn.file_dns.modify_file_dns(
        file_dns_id='fdns-123',
        modify_parameters={
            'addresses': ['192.168.1.10', '192.168.1.11', '192.168.1.12']
        }
    )
    
    # Delete file DNS configuration
    conn.file_dns.delete_file_dns(
        file_dns_id='fdns-123'
    )

File NIS Module
---------------

File NIS provides Unix authentication services.

Managing File NIS
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all file NIS configurations
    nis_configs = conn.file_nis.get_file_nis_list()
    
    # Get file NIS by ID
    nis = conn.file_nis.get_file_nis_details(
        file_nis_id='fnis-123'
    )
    
    # Get file NIS by NAS server
    nis = conn.file_nis.get_file_nis_by_nas_server_id(
        nas_server_id='nas-123'
    )
    
    # Create file NIS configuration
    nis_config = conn.file_nis.create_file_nis(
        payload={
            'nas_server_id': 'nas-123',
            'domain': 'nis.example.com',
            'addresses': ['192.168.1.20', '192.168.1.21'],
            'is_destination_override_enabled': False
        }
    )
    
    # Modify file NIS
    conn.file_nis.modify_file_nis(
        file_nis_id='fnis-123',
        modify_parameters={
            'addresses': ['192.168.1.20', '192.168.1.21', '192.168.1.22']
        }
    )
    
    # Delete file NIS configuration
    conn.file_nis.delete_file_nis(
        file_nis_id='fnis-123'
    )

SNMP Server Module
------------------

SNMP enables monitoring and management via SNMP protocol.

Managing SNMP
^^^^^^^^^^^^^

.. code-block:: python

    # Get SNMP managers
    snmp_managers = conn.snmp_server.get_snmp_managers()
    
    # Get SNMP manager by ID
    manager = conn.snmp_server.get_snmp_manager_details(
        snmp_manager_id='snmp-123'
    )
    
    # Create SNMP manager
    snmp_manager = conn.snmp_server.create_snmp_manager(
        payload={
            'address': '192.168.1.50',
            'port': 162,
            'version': 'V2c',
            'community': 'public',
            'alert_severity': 'Info'
        }
    )
    
    # Modify SNMP manager
    conn.snmp_server.modify_snmp_manager(
        snmp_manager_id='snmp-123',
        modify_parameters={
            'alert_severity': 'Warning'
        }
    )
    
    # Delete SNMP manager
    conn.snmp_server.delete_snmp_manager(
        snmp_manager_id='snmp-123'
    )

Complete Examples
-----------------

Setup Windows File Sharing
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Complete setup for Windows (SMB) file sharing:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Step 1: Create NAS server (if not exists)
    nas_server = conn.provisioning.create_nasserver(
        name='windows-file-server',
        description='Windows file sharing'
    )
    nas_id = nas_server['id']
    print(f"Created NAS server: {nas_id}")
    
    # Step 2: Create file interface
    interface = conn.file_interface.create_file_interface(
        payload={
            'nas_server_id': nas_id,
            'ip_address': '192.168.10.100',
            'prefix_length': 24,
            'gateway': '192.168.10.1',
            'vlan_id': 10,
            'name': 'smb-interface',
            'role': 'Production'
        }
    )
    print(f"Created file interface: {interface['id']}")
    
    # Step 3: Configure File DNS
    dns = conn.file_dns.create_file_dns(
        payload={
            'nas_server_id': nas_id,
            'domain': 'example.com',
            'addresses': ['192.168.10.10', '192.168.10.11']
        }
    )
    print(f"Configured DNS: {dns['id']}")
    
    # Step 4: Create SMB server (join domain)
    smb_server = conn.smb_server.create_smb_server(
        payload={
            'nas_server_id': nas_id,
            'computer_name': 'POWERSTORE-FS',
            'domain': 'example.com',
            'domain_username': 'admin@example.com',
            'domain_password': 'DomainPassword123!',
            'netbios_name': 'PSTOREFS',
            'description': 'Production file server'
        }
    )
    print(f"Created SMB server: {smb_server['id']}")
    
    # Step 5: Create filesystem
    filesystem = conn.provisioning.create_filesystem(
        name='shared-data',
        nas_server_id=nas_id,
        size=107374182400,  # 100 GB
        access_policy='Windows'
    )
    print(f"Created filesystem: {filesystem['id']}")
    
    # Step 6: Create SMB share
    smb_share = conn.provisioning.create_smb_share(
        name='SharedData',
        filesystem_id=filesystem['id'],
        path='/',
        description='Shared data for all users'
    )
    print(f"Created SMB share: {smb_share['id']}")
    
    print("\nWindows file sharing setup complete!")
    print(f"Share path: \\\\192.168.10.100\\SharedData")

Setup Unix File Sharing
^^^^^^^^^^^^^^^^^^^^^^^^

Complete setup for Unix/Linux (NFS) file sharing:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Step 1: Create NAS server
    nas_server = conn.provisioning.create_nasserver(
        name='unix-file-server',
        description='Unix file sharing',
        default_unix_user='nobody',
        default_windows_user='Guest'
    )
    nas_id = nas_server['id']
    print(f"Created NAS server: {nas_id}")
    
    # Step 2: Create file interface
    interface = conn.file_interface.create_file_interface(
        payload={
            'nas_server_id': nas_id,
            'ip_address': '192.168.20.100',
            'prefix_length': 24,
            'gateway': '192.168.20.1',
            'vlan_id': 20,
            'name': 'nfs-interface',
            'role': 'Production'
        }
    )
    print(f"Created file interface: {interface['id']}")
    
    # Step 3: Configure File DNS
    dns = conn.file_dns.create_file_dns(
        payload={
            'nas_server_id': nas_id,
            'domain': 'example.com',
            'addresses': ['192.168.20.10', '192.168.20.11']
        }
    )
    print(f"Configured DNS: {dns['id']}")
    
    # Step 4: Create NFS server
    nfs_server = conn.nfs_server.create_nfs_server(
        payload={
            'nas_server_id': nas_id,
            'host_name': 'nfs-server.example.com',
            'is_nfsv3_enabled': True,
            'is_nfsv4_enabled': True,
            'is_extended_credentials_enabled': True
        }
    )
    print(f"Created NFS server: {nfs_server['id']}")
    
    # Step 5: Create filesystem
    filesystem = conn.provisioning.create_filesystem(
        name='unix-data',
        nas_server_id=nas_id,
        size=107374182400,  # 100 GB
        access_policy='UNIX'
    )
    print(f"Created filesystem: {filesystem['id']}")
    
    # Step 6: Create NFS export
    nfs_export = conn.provisioning.create_nfs_export(
        name='unix-export',
        filesystem_id=filesystem['id'],
        path='/',
        default_access='Read_Write',
        min_security='SYS',
        read_write_hosts=['192.168.20.0/24']
    )
    print(f"Created NFS export: {nfs_export['id']}")
    
    print("\nUnix file sharing setup complete!")
    print(f"Mount command: mount -t nfs 192.168.20.100:/unix-export /mnt/data")

Multi-Protocol Setup
^^^^^^^^^^^^^^^^^^^^^

Setup both SMB and NFS on the same NAS server:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Create NAS server
    nas_server = conn.provisioning.create_nasserver(
        name='multi-protocol-server',
        description='Both SMB and NFS',
        default_unix_user='nobody',
        default_windows_user='Guest'
    )
    nas_id = nas_server['id']
    
    # Create file interface
    interface = conn.file_interface.create_file_interface(
        payload={
            'nas_server_id': nas_id,
            'ip_address': '192.168.30.100',
            'prefix_length': 24,
            'gateway': '192.168.30.1',
            'name': 'multi-protocol-interface'
        }
    )
    
    # Configure DNS
    dns = conn.file_dns.create_file_dns(
        payload={
            'nas_server_id': nas_id,
            'domain': 'example.com',
            'addresses': ['192.168.30.10']
        }
    )
    
    # Create both SMB and NFS servers
    smb_server = conn.smb_server.create_smb_server(
        payload={
            'nas_server_id': nas_id,
            'computer_name': 'MULTI-PROTO',
            'domain': 'example.com',
            'domain_username': 'admin@example.com',
            'domain_password': 'Password123!'
        }
    )
    
    nfs_server = conn.nfs_server.create_nfs_server(
        payload={
            'nas_server_id': nas_id,
            'host_name': 'multi-proto.example.com',
            'is_nfsv3_enabled': True,
            'is_nfsv4_enabled': True
        }
    )
    
    # Create filesystem with Native access policy
    filesystem = conn.provisioning.create_filesystem(
        name='multi-protocol-data',
        nas_server_id=nas_id,
        size=214748364800,  # 200 GB
        access_policy='Native'  # Supports both SMB and NFS
    )
    
    # Create SMB share
    smb_share = conn.provisioning.create_smb_share(
        name='MultiProtoShare',
        filesystem_id=filesystem['id']
    )
    
    # Create NFS export
    nfs_export = conn.provisioning.create_nfs_export(
        name='multi-proto-export',
        filesystem_id=filesystem['id'],
        default_access='Read_Write'
    )
    
    print("Multi-protocol file sharing setup complete!")
    print(f"SMB: \\\\192.168.30.100\\MultiProtoShare")
    print(f"NFS: mount -t nfs 192.168.30.100:/multi-proto-export /mnt/data")

Best Practices
--------------

Network Configuration
^^^^^^^^^^^^^^^^^^^^^

- Use separate VLANs for file services traffic
- Configure redundant interfaces for high availability
- Ensure proper DNS configuration before joining AD domain
- Use jumbo frames (MTU 9000) when possible for performance

SMB Server Configuration
^^^^^^^^^^^^^^^^^^^^^^^^^

- Always join SMB servers to Active Directory in production
- Use descriptive computer names and NetBIOS names
- Configure proper DNS before domain join
- Test domain connectivity before creating SMB server

NFS Server Configuration
^^^^^^^^^^^^^^^^^^^^^^^^^

- Enable both NFSv3 and NFSv4 for maximum compatibility
- Use Kerberos for secure NFS when possible
- Configure proper host access lists on NFS exports
- Enable extended credentials for better Unix integration

DNS Configuration
^^^^^^^^^^^^^^^^^

- Configure multiple DNS servers for redundancy
- Use the same DNS servers as the Active Directory domain
- Verify DNS resolution before creating SMB/NFS servers
- Keep DNS addresses current and reachable

Access Control
^^^^^^^^^^^^^^

- Use appropriate access policies: Windows, UNIX, or Native
- Configure host-based access for NFS exports
- Use Active Directory groups for SMB share permissions
- Implement least privilege access principles

See Also
--------

- :doc:`provisioning` - Filesystem and share operations
- :doc:`configuration` - Network and DNS configuration
- :doc:`../use_cases` - Common workflow examples
- :doc:`../getting_started` - Basic usage and setup
