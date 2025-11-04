Configuration
=============

The ``Configuration`` module provides system-level configuration management for PowerStore arrays, including network settings, user management, security, and infrastructure services.

Overview
--------

The Configuration module handles:

- **Network Configuration**: Networks, IP pools, ports
- **User Management**: Local users, LDAP configuration, roles
- **System Management**: Clusters, appliances, nodes
- **Security**: Certificates, security configuration
- **Infrastructure Services**: DNS, NTP, SMTP, remote support
- **Integration**: vCenter configuration
- **Storage**: Storage containers

Accessing the Module
--------------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Access configuration operations
    networks = conn.config_mgmt.get_networks()

Network Configuration
---------------------

Managing Networks
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all networks
    networks = conn.config_mgmt.get_networks()
    
    # Get network by ID
    network = conn.config_mgmt.get_network_details(network_id='net-123')
    
    # Get network by name
    networks = conn.config_mgmt.get_network_by_name(name='Production-Network')
    
    # Create network
    network = conn.config_mgmt.create_network(
        name='Storage-Network',
        type='Storage',  # Storage, Management, vMotion, etc.
        vlan_id=100,
        prefix_length=24,
        gateway='192.168.100.1',
        mtu=9000,  # Jumbo frames
        cluster_id='cluster-123'
    )
    
    # Modify network
    conn.config_mgmt.modify_network(
        network_id='net-123',
        name='Updated-Storage-Network',
        mtu=1500
    )
    
    # Delete network
    conn.config_mgmt.delete_network(network_id='net-123')

IP Pool Management
^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get IP pools
    ip_pools = conn.config_mgmt.get_ip_pool_address()
    
    # Get IP pool by ID
    ip_pool = conn.config_mgmt.get_ip_pool_address_details(
        ip_pool_address_id='pool-123'
    )

Cluster and Appliance Management
---------------------------------

Cluster Information
^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get cluster list
    clusters = conn.config_mgmt.get_cluster_list()
    
    # Get cluster details
    cluster = conn.config_mgmt.get_cluster_details(cluster_id='cluster-123')
    
    # Get cluster by name
    clusters = conn.config_mgmt.get_cluster_by_name(name='PowerStore-Cluster')

Appliance Management
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all appliances
    appliances = conn.config_mgmt.get_appliance_list()
    
    # Get appliance by ID
    appliance = conn.config_mgmt.get_appliance_details(
        appliance_id='appliance-123'
    )
    
    # Get appliance by name
    appliances = conn.config_mgmt.get_appliance_by_name(name='Appliance-01')

Node Information
^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all nodes
    nodes = conn.config_mgmt.get_nodes()
    
    # Get node details
    node = conn.config_mgmt.get_node_details(node_id='node-123')

User Management
---------------

Local Users
^^^^^^^^^^^

.. code-block:: python

    # Get all local users
    users = conn.config_mgmt.get_local_users()
    
    # Get user by ID
    user = conn.config_mgmt.get_local_user_details(user_id='user-123')
    
    # Get user by name
    users = conn.config_mgmt.get_local_user_by_name(name='operator1')
    
    # Create local user
    user = conn.config_mgmt.create_local_user(
        name='operator2',
        password='SecurePassword123!',
        role_id='role-operator',
        is_locked=False
    )
    
    # Modify local user
    conn.config_mgmt.modify_local_user(
        user_id='user-123',
        password='NewSecurePassword123!',
        is_locked=False
    )
    
    # Delete local user
    conn.config_mgmt.delete_local_user(user_id='user-123')

Roles
^^^^^

.. code-block:: python

    # Get all roles
    roles = conn.config_mgmt.get_roles()
    
    # Get role by ID
    role = conn.config_mgmt.get_role_details(role_id='role-123')
    
    # Get role by name
    roles = conn.config_mgmt.get_role_by_name(name='Administrator')

LDAP Configuration
^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get LDAP accounts
    ldap_accounts = conn.config_mgmt.get_ldap_accounts()
    
    # Get LDAP account by ID
    ldap = conn.config_mgmt.get_ldap_account_details(
        ldap_account_id='ldap-123'
    )
    
    # Create LDAP account
    ldap = conn.config_mgmt.create_ldap_account(
        name='AD-Integration',
        ldap_servers=['ldap.example.com'],
        ldap_domain_name='example.com',
        ldap_server_type='AD',  # AD or OpenLDAP
        bind_user='CN=PowerStore,OU=Service,DC=example,DC=com',
        bind_password='BindPassword123!',
        ldap_server_port=389
    )
    
    # Modify LDAP account
    conn.config_mgmt.modify_ldap_account(
        ldap_account_id='ldap-123',
        ldap_servers=['ldap1.example.com', 'ldap2.example.com']
    )
    
    # Delete LDAP account
    conn.config_mgmt.delete_ldap_account(ldap_account_id='ldap-123')
    
    # Verify LDAP configuration
    result = conn.config_mgmt.verify_ldap_account(
        ldap_account_id='ldap-123'
    )

LDAP Domain Management
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get LDAP domains
    domains = conn.config_mgmt.get_ldap_domains()
    
    # Get LDAP domain by ID
    domain = conn.config_mgmt.get_ldap_domain_details(
        ldap_domain_id='domain-123'
    )
    
    # Create LDAP domain
    domain = conn.config_mgmt.create_ldap_domain(
        ldap_domain_name='example.com',
        ldap_servers=['ldap.example.com'],
        ldap_server_type='AD',
        bind_user='CN=PowerStore,OU=Service,DC=example,DC=com',
        bind_password='BindPassword123!'
    )

Security Configuration
----------------------

Security Settings
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get security configuration
    security_config = conn.config_mgmt.get_security_config()
    
    # Modify security configuration
    conn.config_mgmt.modify_security_config(
        idle_timeout=3600,  # Session timeout in seconds
        protocol_mode='TLSv1_2'  # Minimum TLS version
    )

Certificate Management
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get certificates
    certificates = conn.config_mgmt.get_certificates()
    
    # Get certificate by ID
    cert = conn.config_mgmt.get_certificate_details(
        certificate_id='cert-123'
    )
    
    # Get certificate by service
    certs = conn.config_mgmt.get_certificate_by_service(
        service='VASA_HTTP'
    )
    
    # Create certificate
    cert = conn.config_mgmt.create_certificate(
        certificate_type='Server',
        service='VASA_HTTP',
        scope='Global',
        certificate='-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----',
        private_key='-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----'
    )
    
    # Reset certificate to default
    conn.config_mgmt.reset_certificate(certificate_id='cert-123')

Infrastructure Services
-----------------------

DNS Configuration
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get DNS configuration
    dns = conn.config_mgmt.get_dns_list()
    
    # Get DNS details
    dns_config = conn.config_mgmt.get_dns_details(dns_id='dns-123')
    
    # Modify DNS configuration
    conn.config_mgmt.modify_dns(
        dns_id='dns-123',
        addresses=['8.8.8.8', '8.8.4.4']
    )

NTP Configuration
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get NTP configuration
    ntp = conn.config_mgmt.get_ntp_list()
    
    # Get NTP details
    ntp_config = conn.config_mgmt.get_ntp_details(ntp_id='ntp-123')
    
    # Modify NTP configuration
    conn.config_mgmt.modify_ntp(
        ntp_id='ntp-123',
        addresses=['time1.google.com', 'time2.google.com']
    )

SMTP Configuration
^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get SMTP configuration
    smtp = conn.config_mgmt.get_smtp_config_list()
    
    # Get SMTP details
    smtp_config = conn.config_mgmt.get_smtp_config_details(
        smtp_id='smtp-123'
    )
    
    # Modify SMTP configuration
    conn.config_mgmt.modify_smtp_config(
        smtp_id='smtp-123',
        address='smtp.example.com',
        port=25,
        source_email='powerstore@example.com'
    )
    
    # Test SMTP configuration
    result = conn.config_mgmt.test_smtp_config(
        smtp_id='smtp-123',
        email_address='admin@example.com'
    )

Remote Support Configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get remote support configuration
    remote_support = conn.config_mgmt.get_remote_support_list()
    
    # Get remote support details
    config = conn.config_mgmt.get_remote_support_details(
        remote_support_id='rs-123'
    )
    
    # Modify remote support configuration
    conn.config_mgmt.modify_remote_support(
        remote_support_id='rs-123',
        is_remote_support_enabled=True,
        remote_support_servers=['remote.dell.com']
    )
    
    # Verify remote support
    result = conn.config_mgmt.verify_remote_support(
        remote_support_id='rs-123'
    )

vCenter Integration
-------------------

.. code-block:: python

    # Get vCenter configuration
    vcenters = conn.config_mgmt.get_vcenter_list()
    
    # Get vCenter details
    vcenter = conn.config_mgmt.get_vcenter_details(vcenter_id='vc-123')
    
    # Create vCenter configuration
    vcenter = conn.config_mgmt.create_vcenter(
        instance_uuid='vcenter-uuid-123',
        address='vcenter.example.com',
        username='powerstore@vsphere.local',
        password='VcenterPassword123!',
        vasa_provider_credentials={
            'username': 'vasa_user',
            'password': 'VasaPassword123!'
        }
    )
    
    # Modify vCenter configuration
    conn.config_mgmt.modify_vcenter(
        vcenter_id='vc-123',
        address='new-vcenter.example.com',
        username='powerstore@vsphere.local',
        password='NewPassword123!'
    )
    
    # Delete vCenter configuration
    conn.config_mgmt.delete_vcenter(vcenter_id='vc-123')

Storage Containers
------------------

.. code-block:: python

    # Get storage containers
    containers = conn.config_mgmt.get_storage_containers()
    
    # Get storage container by ID
    container = conn.config_mgmt.get_storage_container_details(
        storage_container_id='sc-123'
    )
    
    # Get storage container by name
    containers = conn.config_mgmt.get_storage_container_by_name(
        name='Container-01'
    )

Complete Examples
-----------------

Initial Network Setup
^^^^^^^^^^^^^^^^^^^^^

Configure networks for a new PowerStore deployment:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get cluster ID
    clusters = conn.config_mgmt.get_cluster_list()
    cluster_id = clusters[0]['id']
    
    # Create management network
    mgmt_network = conn.config_mgmt.create_network(
        name='Management-Network',
        type='Management',
        vlan_id=10,
        prefix_length=24,
        gateway='10.0.10.1',
        mtu=1500,
        cluster_id=cluster_id
    )
    print(f"Created management network: {mgmt_network['id']}")
    
    # Create storage network with jumbo frames
    storage_network = conn.config_mgmt.create_network(
        name='Storage-Network',
        type='Storage',
        vlan_id=20,
        prefix_length=24,
        gateway='10.0.20.1',
        mtu=9000,
        cluster_id=cluster_id
    )
    print(f"Created storage network: {storage_network['id']}")
    
    # Create vMotion network
    vmotion_network = conn.config_mgmt.create_network(
        name='vMotion-Network',
        type='vMotion',
        vlan_id=30,
        prefix_length=24,
        gateway='10.0.30.1',
        mtu=9000,
        cluster_id=cluster_id
    )
    print(f"Created vMotion network: {vmotion_network['id']}")

User and LDAP Setup
^^^^^^^^^^^^^^^^^^^

Configure user management with LDAP integration:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Create local operators
    operator_role = conn.config_mgmt.get_role_by_name(name='Operator')
    operator_role_id = operator_role[0]['id']
    
    operator1 = conn.config_mgmt.create_local_user(
        name='operator1',
        password='SecurePassword123!',
        role_id=operator_role_id,
        is_locked=False
    )
    print(f"Created local user: {operator1['id']}")
    
    # Configure LDAP integration
    ldap = conn.config_mgmt.create_ldap_account(
        name='ActiveDirectory',
        ldap_servers=['ldap1.example.com', 'ldap2.example.com'],
        ldap_domain_name='example.com',
        ldap_server_type='AD',
        bind_user='CN=PowerStore,OU=Service,DC=example,DC=com',
        bind_password='BindPassword123!',
        ldap_server_port=636,  # LDAPS
        is_global_catalog=False
    )
    print(f"Created LDAP configuration: {ldap['id']}")
    
    # Verify LDAP configuration
    result = conn.config_mgmt.verify_ldap_account(
        ldap_account_id=ldap['id']
    )
    if result['status'] == 'OK':
        print("LDAP configuration verified successfully")
    else:
        print(f"LDAP verification failed: {result.get('message')}")

Infrastructure Services Setup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Configure DNS, NTP, and SMTP:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Configure DNS
    dns_list = conn.config_mgmt.get_dns_list()
    if dns_list:
        dns_id = dns_list[0]['id']
        conn.config_mgmt.modify_dns(
            dns_id=dns_id,
            addresses=['8.8.8.8', '8.8.4.4', '1.1.1.1']
        )
        print("DNS configuration updated")
    
    # Configure NTP
    ntp_list = conn.config_mgmt.get_ntp_list()
    if ntp_list:
        ntp_id = ntp_list[0]['id']
        conn.config_mgmt.modify_ntp(
            ntp_id=ntp_id,
            addresses=[
                'time1.google.com',
                'time2.google.com',
                'time3.google.com'
            ]
        )
        print("NTP configuration updated")
    
    # Configure SMTP
    smtp_list = conn.config_mgmt.get_smtp_config_list()
    if smtp_list:
        smtp_id = smtp_list[0]['id']
        conn.config_mgmt.modify_smtp_config(
            smtp_id=smtp_id,
            address='smtp.example.com',
            port=25,
            source_email='powerstore-alerts@example.com'
        )
        print("SMTP configuration updated")
        
        # Test SMTP
        test_result = conn.config_mgmt.test_smtp_config(
            smtp_id=smtp_id,
            email_address='admin@example.com'
        )
        if test_result.get('success'):
            print("SMTP test successful - check your email")
        else:
            print(f"SMTP test failed: {test_result.get('message')}")

Security Hardening
^^^^^^^^^^^^^^^^^^

Apply security best practices:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Configure security settings
    conn.config_mgmt.modify_security_config(
        idle_timeout=1800,  # 30 minutes
        protocol_mode='TLSv1_2'  # Require TLS 1.2 or higher
    )
    print("Security configuration updated")
    
    # Upload custom certificates
    with open('powerstore.crt', 'r') as cert_file:
        certificate = cert_file.read()
    
    with open('powerstore.key', 'r') as key_file:
        private_key = key_file.read()
    
    cert = conn.config_mgmt.create_certificate(
        certificate_type='Server',
        service='Management_HTTP',
        scope='Global',
        certificate=certificate,
        private_key=private_key
    )
    print(f"Certificate installed: {cert['id']}")

Best Practices
--------------

Network Design
^^^^^^^^^^^^^^

- Use separate VLANs for management, storage, and vMotion traffic
- Enable jumbo frames (MTU 9000) on storage and vMotion networks
- Configure redundant network paths for high availability

User Management
^^^^^^^^^^^^^^^

- Use LDAP/Active Directory for centralized user management
- Create local users only for emergency access
- Regularly audit user accounts and remove unused accounts
- Follow least privilege principle for role assignment

Security
^^^^^^^^

- Set appropriate session timeout (idle_timeout)
- Use TLS 1.2 or higher (protocol_mode='TLSv1_2')
- Install valid SSL certificates in production
- Regularly update certificates before expiration
- Enable remote support only when needed

Infrastructure Services
^^^^^^^^^^^^^^^^^^^^^^^

- Configure multiple DNS servers for redundancy
- Use reliable NTP sources (prefer local NTP servers)
- Test SMTP configuration after setup
- Configure remote support for proactive monitoring

See Also
--------

- :doc:`provisioning` - Storage provisioning operations
- :doc:`protection` - Data protection
- :doc:`../use_cases` - Common workflow examples
- :doc:`../getting_started` - Basic usage and setup
