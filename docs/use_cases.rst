Common Use Cases
================

This document provides complete examples for common workflows and use cases with PyPowerStore.

Volume Provisioning Workflow
-----------------------------

Complete workflow: Create volume → Create host → Map volume → Use → Cleanup.

.. code-block:: python

    from PyPowerStore import powerstore_conn
    from PyPowerStore.utils.exception import PowerStoreException

    # Establish connection
    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False,
        application_type='provisioning-app'
    )

    try:
        # Step 1: Create volume
        print("Creating volume...")
        volume = conn.provisioning.create_volume(
            name='app-data-vol-01',
            size=107374182400,  # 100 GB
            description='Application data volume'
        )
        volume_id = volume['id']
        print(f"✓ Created volume: {volume_id}")
        
        # Step 2: Create host with initiators
        print("\nCreating host...")
        initiators = [
            {
                'port_name': 'iqn.1998-01.com.vmware:app-server-01',
                'port_type': 'iSCSI',
                'chap_single_username': 'chapuser',
                'chap_single_password': 'ChapPassword123!'
            }
        ]
        
        host = conn.provisioning.create_host(
            name='app-server-01',
            os_type='Linux',
            initiators=initiators,
            description='Application server'
        )
        host_id = host['id']
        print(f"✓ Created host: {host_id}")
        
        # Step 3: Map volume to host
        print("\nMapping volume to host...")
        conn.provisioning.map_volume_to_host(
            volume_id=volume_id,
            host_id=host_id
        )
        print("✓ Volume mapped to host")
        
        # Step 4: Verify mapping
        print("\nVerifying mapping...")
        mappings = conn.provisioning.get_host_volume_mapping(
            volume_id=volume_id
        )
        for mapping in mappings:
            print(f"  LUN: {mapping.get('logical_unit_number')}")
            print(f"  Host: {mapping.get('host_id')}")
        
        print("\n✓ Volume provisioning complete!")
        print(f"Volume {volume_id} is ready for use on host {host_id}")
        
    except PowerStoreException as e:
        print(f"✗ Error: {e.msg}")
        raise
    
    finally:
        # Cleanup (uncomment when done)
        # print("\nCleaning up...")
        # conn.provisioning.unmap_volume_from_host(volume_id, host_id)
        # conn.provisioning.delete_host(host_id=host_id)
        # conn.provisioning.delete_volume(volume_id=volume_id)
        # print("✓ Cleanup complete")
        pass

Protection Policy Setup
-----------------------

Create a comprehensive protection policy with snapshots and replication.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Step 1: Create hourly snapshot rule
        print("Creating hourly snapshot rule...")
        hourly_rule = conn.protection.create_snapshot_rule_by_interval(
            name='prod-hourly-snapshots',
            interval='One_Hour',
            desired_retention=24,
            days_of_week=['Monday', 'Tuesday', 'Wednesday', 
                          'Thursday', 'Friday']
        )
        print(f"✓ Created hourly rule: {hourly_rule['id']}")
        
        # Step 2: Create daily snapshot rule
        print("\nCreating daily snapshot rule...")
        daily_rule = conn.protection.create_snapshot_rule_by_time_of_day(
            name='prod-daily-snapshots',
            time_of_day='00:00',
            desired_retention=7,
            days_of_week=['Monday', 'Tuesday', 'Wednesday', 
                          'Thursday', 'Friday', 'Saturday', 'Sunday']
        )
        print(f"✓ Created daily rule: {daily_rule['id']}")
        
        # Step 3: Create weekly snapshot rule
        print("\nCreating weekly snapshot rule...")
        weekly_rule = conn.protection.create_snapshot_rule_by_time_of_day(
            name='prod-weekly-snapshots',
            time_of_day='01:00',
            desired_retention=4,
            days_of_week=['Sunday']
        )
        print(f"✓ Created weekly rule: {weekly_rule['id']}")
        
        # Step 4: Get remote system (optional: for replication)
        print("\nChecking for remote systems...")
        remote_systems = conn.protection.get_remote_system_list()
        replication_rule_id = None
        
        if remote_systems:
            print(f"Found {len(remote_systems)} remote system(s)")
            
            # Create replication rule
            print("\nCreating replication rule...")
            replication_rule = conn.protection.create_replication_rule(
                name='prod-replication',
                rpo='One_Hour',
                remote_system_id=remote_systems[0]['id'],
                alert_threshold=15
            )
            replication_rule_id = replication_rule['id']
            print(f"✓ Created replication rule: {replication_rule_id}")
        else:
            print("No remote systems configured - skipping replication")
        
        # Step 5: Create protection policy
        print("\nCreating protection policy...")
        snapshot_rule_ids = [
            hourly_rule['id'],
            daily_rule['id'],
            weekly_rule['id']
        ]
        
        replication_rule_ids = [replication_rule_id] if replication_rule_id else []
        
        policy = conn.protection.create_protection_policy(
            name='prod-gold-protection',
            description='Gold tier: Hourly (24h) + Daily (7d) + Weekly (4w) + Replication',
            snapshot_rule_ids=snapshot_rule_ids,
            replication_rule_ids=replication_rule_ids
        )
        policy_id = policy['id']
        print(f"✓ Created protection policy: {policy_id}")
        
        # Step 6: Apply to volume
        print("\nApplying policy to volume...")
        volume = conn.provisioning.create_volume(
            name='protected-app-data',
            size=214748364800,  # 200 GB
            protection_policy_id=policy_id,
            description='Protected application data'
        )
        print(f"✓ Volume {volume['id']} is now protected")
        
        print("\n✓ Protection setup complete!")
        print(f"Protection policy '{policy['name']}' is active")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

File Sharing Setup (NFS)
-------------------------

Setup NFS file sharing for Linux/Unix clients.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Step 1: Create NAS server
        print("Creating NAS server...")
        nas_server = conn.provisioning.create_nasserver(
            name='nfs-server-01',
            description='NFS server for engineering',
            default_unix_user='nobody',
            default_windows_user='Guest'
        )
        nas_id = nas_server['id']
        print(f"✓ Created NAS server: {nas_id}")
        
        # Step 2: Create file interface
        print("\nCreating file interface...")
        interface = conn.file_interface.create_file_interface(
            payload={
                'nas_server_id': nas_id,
                'ip_address': '192.168.100.50',
                'prefix_length': 24,
                'gateway': '192.168.100.1',
                'vlan_id': 100,
                'name': 'nfs-interface',
                'role': 'Production',
                'is_disabled': False
            }
        )
        print(f"✓ Created file interface: {interface['id']}")
        
        # Step 3: Configure DNS
        print("\nConfiguring DNS...")
        dns = conn.file_dns.create_file_dns(
            payload={
                'nas_server_id': nas_id,
                'domain': 'engineering.example.com',
                'addresses': ['192.168.100.10', '192.168.100.11']
            }
        )
        print(f"✓ Configured DNS: {dns['id']}")
        
        # Step 4: Create NFS server
        print("\nCreating NFS server...")
        nfs_server = conn.nfs_server.create_nfs_server(
            payload={
                'nas_server_id': nas_id,
                'host_name': 'nfs-server-01.engineering.example.com',
                'is_nfsv3_enabled': True,
                'is_nfsv4_enabled': True,
                'is_extended_credentials_enabled': True
            }
        )
        print(f"✓ Created NFS server: {nfs_server['id']}")
        
        # Step 5: Create filesystem
        print("\nCreating filesystem...")
        filesystem = conn.provisioning.create_filesystem(
            name='engineering-data',
            nas_server_id=nas_id,
            size=1099511627776,  # 1 TB
            description='Engineering shared data',
            access_policy='UNIX',
            protection_policy_id=None  # Add if needed
        )
        fs_id = filesystem['id']
        print(f"✓ Created filesystem: {fs_id}")
        
        # Step 6: Create NFS export
        print("\nCreating NFS export...")
        nfs_export = conn.provisioning.create_nfs_export(
            name='engineering-export',
            filesystem_id=fs_id,
            path='/',
            description='Engineering data export',
            default_access='Read_Write',
            min_security='SYS',
            read_write_hosts=['192.168.100.0/24']  # Engineering subnet
        )
        print(f"✓ Created NFS export: {nfs_export['id']}")
        
        print("\n✓ NFS file sharing setup complete!")
        print(f"\nMount command:")
        print(f"  mount -t nfs 192.168.100.50:/engineering-export /mnt/engineering")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

File Sharing Setup (SMB)
-------------------------

Setup SMB/CIFS file sharing for Windows clients.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Step 1: Create NAS server
        print("Creating NAS server...")
        nas_server = conn.provisioning.create_nasserver(
            name='smb-server-01',
            description='SMB server for sales department'
        )
        nas_id = nas_server['id']
        print(f"✓ Created NAS server: {nas_id}")
        
        # Step 2: Create file interface
        print("\nCreating file interface...")
        interface = conn.file_interface.create_file_interface(
            payload={
                'nas_server_id': nas_id,
                'ip_address': '192.168.200.50',
                'prefix_length': 24,
                'gateway': '192.168.200.1',
                'vlan_id': 200,
                'name': 'smb-interface',
                'role': 'Production'
            }
        )
        print(f"✓ Created file interface: {interface['id']}")
        
        # Step 3: Configure DNS
        print("\nConfiguring DNS...")
        dns = conn.file_dns.create_file_dns(
            payload={
                'nas_server_id': nas_id,
                'domain': 'sales.example.com',
                'addresses': ['192.168.200.10', '192.168.200.11']
            }
        )
        print(f"✓ Configured DNS: {dns['id']}")
        
        # Step 4: Create SMB server (join domain)
        print("\nCreating SMB server and joining domain...")
        smb_server = conn.smb_server.create_smb_server(
            payload={
                'nas_server_id': nas_id,
                'computer_name': 'PSTORE-SMB-01',
                'domain': 'sales.example.com',
                'domain_username': 'administrator@sales.example.com',
                'domain_password': 'DomainPassword123!',
                'netbios_name': 'PSTORESMB01',
                'description': 'Sales file server'
            }
        )
        print(f"✓ Created SMB server: {smb_server['id']}")
        
        # Step 5: Create filesystem
        print("\nCreating filesystem...")
        filesystem = conn.provisioning.create_filesystem(
            name='sales-data',
            nas_server_id=nas_id,
            size=2199023255552,  # 2 TB
            description='Sales department data',
            access_policy='Windows',
            is_smb_sync_writes_enabled=False,
            is_smb_op_locks_enabled=True
        )
        fs_id = filesystem['id']
        print(f"✓ Created filesystem: {fs_id}")
        
        # Step 6: Create SMB shares
        print("\nCreating SMB shares...")
        
        # Public share
        public_share = conn.provisioning.create_smb_share(
            name='SalesPublic',
            filesystem_id=fs_id,
            path='/',
            description='Sales public shared folder',
            is_continuous_availability_enabled=False,
            is_encryption_enabled=True,
            is_abe_enabled=True  # Access-based enumeration
        )
        print(f"✓ Created share: {public_share['id']}")
        
        print("\n✓ SMB file sharing setup complete!")
        print(f"\nShare path:")
        print(f"  \\\\192.168.200.50\\SalesPublic")
        print(f"  or")
        print(f"  \\\\PSTORE-SMB-01\\SalesPublic")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

Volume Group with Consistent Snapshots
---------------------------------------

Create volume group for consistent snapshots across multiple volumes.

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Step 1: Create protection policy
        print("Creating protection policy...")
        snapshot_rule = conn.protection.create_snapshot_rule_by_interval(
            name='db-hourly-snapshots',
            interval='One_Hour',
            desired_retention=24
        )
        
        policy = conn.protection.create_protection_policy(
            name='db-protection',
            description='Database protection with hourly snapshots',
            snapshot_rule_ids=[snapshot_rule['id']]
        )
        policy_id = policy['id']
        print(f"✓ Created protection policy: {policy_id}")
        
        # Step 2: Create multiple volumes for database
        print("\nCreating database volumes...")
        volumes = []
        volume_names = ['db-data-vol', 'db-log-vol', 'db-temp-vol']
        volume_sizes = [
            214748364800,  # 200 GB for data
            107374182400,  # 100 GB for logs
            53687091200    # 50 GB for temp
        ]
        
        for name, size in zip(volume_names, volume_sizes):
            volume = conn.provisioning.create_volume(
                name=name,
                size=size,
                description=f'Database {name.split("-")[1]} volume'
            )
            volumes.append(volume)
            print(f"  ✓ Created {name}: {volume['id']}")
        
        # Step 3: Create volume group
        print("\nCreating volume group...")
        volume_ids = [v['id'] for v in volumes]
        
        volume_group = conn.provisioning.create_volume_group(
            name='database-vg',
            description='Database volume group for consistent snapshots',
            volume_ids=volume_ids,
            protection_policy_id=policy_id
        )
        vg_id = volume_group['id']
        print(f"✓ Created volume group: {vg_id}")
        
        # Step 4: Verify volumes in group
        print("\nVerifying volume group...")
        vg_volumes = conn.provisioning.get_volumes_from_volume_group(
            volume_group_id=vg_id
        )
        print(f"Volume group contains {len(vg_volumes)} volumes")
        
        # Step 5: Take manual snapshot
        print("\nTaking manual volume group snapshot...")
        snapshot = conn.protection.create_volume_group_snapshot(
            name='db-pre-upgrade',
            description='Snapshot before database upgrade',
            volume_group_id=vg_id
        )
        print(f"✓ Created snapshot: {snapshot['id']}")
        
        print("\n✓ Volume group setup complete!")
        print(f"Volume group {vg_id} has {len(volumes)} volumes")
        print(f"Protected by policy '{policy['name']}'")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

Disaster Recovery Setup
------------------------

Setup replication for disaster recovery.

.. code-block:: python

    from PyPowerStore import powerstore_conn
    import time

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    try:
        # Step 1: Verify remote system exists
        print("Checking remote systems...")
        remote_systems = conn.protection.get_remote_system_list()
        
        if not remote_systems:
            print("✗ No remote systems configured")
            print("Please configure remote system before setting up DR")
            raise ValueError("No remote systems available")
        
        dr_site = remote_systems[0]
        print(f"✓ Found remote system: {dr_site['name']} ({dr_site['id']})")
        
        # Step 2: Create snapshot rule for local snapshots
        print("\nCreating snapshot rule...")
        snapshot_rule = conn.protection.create_snapshot_rule_by_interval(
            name='dr-local-hourly',
            interval='One_Hour',
            desired_retention=24
        )
        print(f"✓ Created snapshot rule: {snapshot_rule['id']}")
        
        # Step 3: Create replication rule
        print("\nCreating replication rule...")
        replication_rule = conn.protection.create_replication_rule(
            name='dr-replication-1hr',
            rpo='One_Hour',
            remote_system_id=dr_site['id'],
            alert_threshold=15
        )
        rep_rule_id = replication_rule['id']
        print(f"✓ Created replication rule: {rep_rule_id}")
        
        # Step 4: Create protection policy
        print("\nCreating DR protection policy...")
        policy = conn.protection.create_protection_policy(
            name='dr-gold-protection',
            description='Local snapshots + DR replication',
            snapshot_rule_ids=[snapshot_rule['id']],
            replication_rule_ids=[rep_rule_id]
        )
        policy_id = policy['id']
        print(f"✓ Created protection policy: {policy_id}")
        
        # Step 5: Create volume with DR protection
        print("\nCreating protected volume...")
        volume = conn.provisioning.create_volume(
            name='critical-app-data',
            size=214748364800,  # 200 GB
            description='Critical application data with DR',
            protection_policy_id=policy_id
        )
        volume_id = volume['id']
        print(f"✓ Created volume: {volume_id}")
        
        # Step 6: Wait for initial replication
        print("\nWaiting for initial replication...")
        time.sleep(10)
        
        # Step 7: Check replication status
        print("\nChecking replication status...")
        sessions = conn.protection.get_replication_sessions(
            filter_dict={'local_resource_id': f'eq.{volume_id}'}
        )
        
        if sessions:
            session = sessions[0]
            print(f"✓ Replication session found")
            print(f"  State: {session.get('state')}")
            print(f"  Role: {session.get('role')}")
            print(f"  Remote system: {session.get('remote_system_id')}")
            print(f"  Last sync: {session.get('last_sync_timestamp', 'In progress')}")
        else:
            print("  Replication session not yet active (may still be initializing)")
        
        print("\n✓ DR setup complete!")
        print(f"Volume {volume_id} is replicated to {dr_site['name']}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

Performance Monitoring Dashboard
---------------------------------

Create a simple performance monitoring dashboard.

.. code-block:: python

    from PyPowerStore import powerstore_conn
    import time
    from datetime import datetime

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    def display_metrics(title, metrics_data):
        """Display metrics in a formatted way."""
        print(f"\n{'=' * 60}")
        print(f"{title:^60}")
        print(f"{'=' * 60}")
        print(f"{'Metric':<25} {'Value':>15}")
        print(f"{'-' * 60}")
        for key, value in metrics_data.items():
            if isinstance(value, float):
                print(f"{key:<25} {value:>15,.2f}")
            else:
                print(f"{key:<25} {value:>15,}")
        print(f"{'=' * 60}")

    try:
        # Get list of volumes to monitor
        print("Getting volumes to monitor...")
        volumes = conn.provisioning.get_volumes(
            filter_dict={'name': 'like.*prod*'}
        )
        
        if not volumes:
            print("No production volumes found")
            return
        
        print(f"Found {len(volumes)} production volumes")
        
        # Monitor for 5 iterations (5 minutes with 1-minute intervals)
        for iteration in range(5):
            print(f"\n\n{'#' * 60}")
            print(f"Monitoring Cycle {iteration + 1}/5")
            print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'#' * 60}")
            
            # Collect metrics for each volume
            for volume in volumes[:3]:  # Monitor first 3 volumes
                volume_id = volume['id']
                volume_name = volume['name']
                
                try:
                    metrics = conn.metrics.get_performance_metrics(
                        entity='volume',
                        entity_id=volume_id,
                        interval='Five_Mins'
                    )
                    
                    metrics_data = {
                        'Read IOPS': metrics.get('read_iops', 0),
                        'Write IOPS': metrics.get('write_iops', 0),
                        'Total IOPS': metrics.get('total_iops', 0),
                        'Read BW (MB/s)': metrics.get('read_bandwidth', 0),
                        'Write BW (MB/s)': metrics.get('write_bandwidth', 0),
                        'Avg Latency (μs)': metrics.get('avg_latency', 0)
                    }
                    
                    display_metrics(f"Volume: {volume_name}", metrics_data)
                    
                except Exception as e:
                    print(f"\n✗ Error getting metrics for {volume_name}: {e}")
            
            # Get appliance metrics
            appliances = conn.config_mgmt.get_appliance_list()
            if appliances:
                appliance = appliances[0]
                try:
                    app_metrics = conn.metrics.get_performance_metrics(
                        entity='appliance',
                        entity_id=appliance['id'],
                        interval='Five_Mins'
                    )
                    
                    app_data = {
                        'Total IOPS': app_metrics.get('total_iops', 0),
                        'Total BW (MB/s)': app_metrics.get('total_bandwidth', 0),
                        'Avg Latency (μs)': app_metrics.get('avg_latency', 0),
                        'CPU Usage (%)': app_metrics.get('cpu_utilization', 0),
                        'Cache Hit Ratio (%)': app_metrics.get('cache_hit_ratio', 0)
                    }
                    
                    display_metrics(f"Appliance: {appliance['name']}", app_data)
                    
                except Exception as e:
                    print(f"\n✗ Error getting appliance metrics: {e}")
            
            # Wait before next iteration (except on last one)
            if iteration < 4:
                print("\nWaiting 60 seconds before next update...")
                time.sleep(60)
        
        print("\n\n✓ Monitoring complete!")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

Best Practices Summary
----------------------

Connection Management
^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Good: Create once, reuse
    class StorageManager:
        def __init__(self):
            self.conn = powerstore_conn.PowerStoreConn(
                username='admin',
                password='password',
                server_ip='10.0.0.1',
                verify=False
            )
        
        def provision_volume(self, name, size):
            return self.conn.provisioning.create_volume(name, size)

Error Handling
^^^^^^^^^^^^^^

.. code-block:: python

    from PyPowerStore.utils.exception import PowerStoreException

    try:
        volume = conn.provisioning.create_volume(name='vol', size=1073741824)
    except PowerStoreException as e:
        if e.status_code == 409:
            print(f"Volume already exists")
        elif e.status_code == 422:
            print(f"Invalid parameters: {e.msg}")
        else:
            print(f"Error: {e.msg}")
            raise

Resource Cleanup
^^^^^^^^^^^^^^^^

.. code-block:: python

    # Always clean up in reverse order of creation
    try:
        volume = conn.provisioning.create_volume(...)
        host = conn.provisioning.create_host(...)
        conn.provisioning.map_volume_to_host(...)
        
        # ... use resources ...
        
    finally:
        # Cleanup in reverse order
        conn.provisioning.unmap_volume_from_host(...)
        conn.provisioning.delete_host(...)
        conn.provisioning.delete_volume(...)

Filtering and Pagination
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Use filtering to reduce data transfer
    prod_volumes = conn.provisioning.get_volumes(
        filter_dict={'name': 'like.*prod*'}
    )
    
    # Use pagination for large result sets
    all_volumes = conn.provisioning.get_volumes(all_pages=True)

See Also
--------

- :doc:`getting_started` - Installation and basic usage
- :doc:`api_overview` - Architecture and patterns
- :doc:`modules/index` - Detailed module documentation
- :doc:`modules/provisioning` - Provisioning operations
- :doc:`modules/protection` - Protection operations
