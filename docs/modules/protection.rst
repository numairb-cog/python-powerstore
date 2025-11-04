Protection
==========

The ``ProtectionFunctions`` module provides comprehensive data protection capabilities through snapshots, snapshot rules, protection policies, and replication.

Overview
--------

The Protection module handles:

- **Snapshots**: Point-in-time copies of volumes, volume groups, and filesystems
- **Snapshot Rules**: Automated snapshot scheduling policies
- **Protection Policies**: Combine multiple snapshot and replication rules
- **Replication**: Data replication to remote PowerStore arrays
- **Remote Systems**: Manage connections to remote PowerStore arrays for replication

Accessing the Module
--------------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Access protection operations
    snapshots = conn.protection.get_volume_snapshots()

Snapshot Operations
-------------------

Snapshots provide point-in-time copies of volumes, volume groups, and filesystems.

Volume Snapshots
^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all volume snapshots
    snapshots = conn.protection.get_volume_snapshots()
    
    # Get snapshots for a specific volume
    vol_snapshots = conn.protection.get_volume_snapshots(
        filter_dict={'protection_data.source_id': 'eq.vol-123'}
    )
    
    # Get snapshot details
    snapshot = conn.protection.get_volume_snapshot_details(
        snapshot_id='snap-123'
    )
    
    # Get snapshot by name
    snapshots = conn.protection.get_volume_snapshot_by_name(
        snapshot_name='my-snapshot'
    )
    
    # Create manual snapshot
    snapshot = conn.protection.create_volume_snapshot(
        name='manual-snapshot',
        description='Before maintenance',
        volume_id='vol-123',
        expiration_timestamp='2024-12-31T23:59:59Z'  # Optional
    )
    
    # Delete snapshot
    conn.protection.delete_volume_snapshot(snapshot_id='snap-123')

Volume Group Snapshots
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get volume group snapshots
    vg_snapshots = conn.protection.get_volume_group_snapshots()
    
    # Get snapshots for specific volume group
    snapshots = conn.protection.get_volume_group_snapshots(
        filter_dict={'protection_data.source_id': 'eq.vg-123'}
    )
    
    # Get snapshot details
    snapshot = conn.protection.get_volume_group_snapshot_details(
        snapshot_id='vgsnap-123'
    )
    
    # Create manual volume group snapshot
    snapshot = conn.protection.create_volume_group_snapshot(
        name='vg-snapshot',
        description='Consistent snapshot of all volumes',
        volume_group_id='vg-123'
    )
    
    # Delete volume group snapshot
    conn.protection.delete_volume_group_snapshot(snapshot_id='vgsnap-123')

Filesystem Snapshots
^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get filesystem snapshots
    fs_snapshots = conn.protection.get_file_system_snapshots()
    
    # Get snapshots for specific filesystem
    snapshots = conn.protection.get_file_system_snapshots(
        filter_dict={'parent_id': 'eq.fs-123'}
    )
    
    # Get snapshot details
    snapshot = conn.protection.get_file_system_snapshot_details(
        snapshot_id='fssnap-123'
    )
    
    # Create manual filesystem snapshot
    snapshot = conn.protection.create_file_system_snapshot(
        name='fs-snapshot',
        description='Before upgrade',
        filesystem_id='fs-123'
    )
    
    # Delete filesystem snapshot
    conn.protection.delete_file_system_snapshot(snapshot_id='fssnap-123')

Snapshot Rules
--------------

Snapshot rules define automated snapshot schedules. There are two types: interval-based and time-of-day.

Interval-Based Snapshot Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Create snapshots at regular intervals:

.. code-block:: python

    # Create interval-based snapshot rule
    rule = conn.protection.create_snapshot_rule_by_interval(
        name='hourly-snapshots',
        interval='One_Hour',  # Intervals: Five_Minutes, Fifteen_Minutes, 
                              # Thirty_Minutes, One_Hour, Two_Hours, Three_Hours,
                              # Four_Hours, Six_Hours, Eight_Hours, Twelve_Hours,
                              # One_Day, One_Week
        desired_retention=24,  # Keep 24 snapshots
        days_of_week=['Monday', 'Tuesday', 'Wednesday', 
                      'Thursday', 'Friday']  # Optional: specific days
    )

**Parameters:**

- **name** (str, required): Rule name
- **interval** (str, required): Snapshot interval
- **desired_retention** (int, required): Number of snapshots to retain
- **days_of_week** (list, optional): Days to take snapshots (Monday-Sunday)

Time-of-Day Snapshot Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Create snapshots at specific times:

.. code-block:: python

    # Create time-of-day snapshot rule
    rule = conn.protection.create_snapshot_rule_by_time_of_day(
        name='daily-midnight-snapshot',
        time_of_day='23:00',  # Format: HH:MM (24-hour)
        desired_retention=7,   # Keep 7 daily snapshots
        days_of_week=['Monday', 'Tuesday', 'Wednesday',
                      'Thursday', 'Friday', 'Saturday', 'Sunday'],
        timezone='America/New_York'  # Optional: timezone
    )

Managing Snapshot Rules
^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all snapshot rules
    rules = conn.protection.get_snapshot_rules()
    
    # Get snapshot rule by ID
    rule = conn.protection.get_snapshot_rule_details(
        snapshot_rule_id='srule-123'
    )
    
    # Get snapshot rule by name
    rules = conn.protection.get_snapshot_rule_by_name(
        name='hourly-snapshots'
    )
    
    # Modify snapshot rule
    conn.protection.modify_snapshot_rule(
        snapshot_rule_id='srule-123',
        name='renamed-rule',
        desired_retention=48,  # Increase retention
        interval='Two_Hours'   # Change interval
    )
    
    # Delete snapshot rule
    conn.protection.delete_snapshot_rule(snapshot_rule_id='srule-123')

Protection Policies
-------------------

Protection policies combine multiple snapshot rules and replication rules to provide comprehensive data protection.

Creating Protection Policies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # First, create snapshot rules
    hourly_rule = conn.protection.create_snapshot_rule_by_interval(
        name='hourly',
        interval='One_Hour',
        desired_retention=24
    )
    
    daily_rule = conn.protection.create_snapshot_rule_by_time_of_day(
        name='daily',
        time_of_day='00:00',
        desired_retention=7
    )
    
    # Create protection policy with snapshot rules
    policy = conn.protection.create_protection_policy(
        name='standard-protection',
        description='Standard protection: hourly + daily snapshots',
        snapshot_rule_ids=[hourly_rule['id'], daily_rule['id']]
    )

Managing Protection Policies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all protection policies
    policies = conn.protection.get_protection_policies()
    
    # Get protection policy by ID
    policy = conn.protection.get_protection_policy_details(
        policy_id='pp-123'
    )
    
    # Get protection policy by name
    policies = conn.protection.get_protection_policy_by_name(
        name='standard-protection'
    )
    
    # Modify protection policy
    conn.protection.modify_protection_policy(
        policy_id='pp-123',
        name='updated-protection',
        description='Updated protection policy'
    )
    
    # Delete protection policy
    conn.protection.delete_protection_policy(policy_id='pp-123')

Adding and Removing Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Add snapshot rules to policy
    conn.protection.add_snapshot_rules_to_protection_policy(
        policy_id='pp-123',
        add_snapshot_rule_ids=['srule-456', 'srule-789']
    )
    
    # Remove snapshot rules from policy
    conn.protection.remove_snapshot_rules_from_protection_policy(
        policy_id='pp-123',
        remove_snapshot_rule_ids=['srule-456']
    )
    
    # Add replication rules to policy
    conn.protection.add_replication_rules_to_protection_policy(
        policy_id='pp-123',
        add_replication_rule_ids=['rrule-101']
    )
    
    # Remove replication rules from policy
    conn.protection.remove_replication_rules_from_protection_policy(
        policy_id='pp-123',
        remove_replication_rule_ids=['rrule-101']
    )

Applying Protection Policies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Protection policies are applied when creating volumes or volume groups:

.. code-block:: python

    # Apply during volume creation
    volume = conn.provisioning.create_volume(
        name='protected-volume',
        size=107374182400,
        protection_policy_id='pp-123'
    )
    
    # Apply to existing volume
    conn.provisioning.add_protection_policy_for_volume(
        volume_id='vol-123',
        protection_policy_id='pp-123'
    )
    
    # Remove protection policy from volume
    conn.provisioning.remove_protection_policy_for_volume(
        volume_id='vol-123'
    )

Replication
-----------

Replication provides data protection by copying data to remote PowerStore arrays.

Remote Systems
^^^^^^^^^^^^^^

First, establish connections to remote PowerStore arrays:

.. code-block:: python

    # Get remote systems
    remote_systems = conn.protection.get_remote_system_list()
    
    # Get remote system details
    remote = conn.protection.get_remote_system_details(
        remote_system_id='remote-123'
    )
    
    # Get remote system by name
    remotes = conn.protection.get_remote_system_by_name(
        name='dr-site-powerstore'
    )

Replication Rules
^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Create replication rule
    rep_rule = conn.protection.create_replication_rule(
        name='dr-replication',
        rpo='One_Hour',  # RPO: Five_Minutes, Fifteen_Minutes, Thirty_Minutes,
                         # One_Hour, Six_Hours, Twelve_Hours, One_Day
        remote_system_id='remote-123',
        alert_threshold=15  # Optional: alert if replication delayed (minutes)
    )

**Parameters:**

- **name** (str, required): Replication rule name
- **rpo** (str, required): Recovery Point Objective (target replication frequency)
- **remote_system_id** (str, required): ID of remote PowerStore system
- **alert_threshold** (int, optional): Minutes before alerting on replication delay

Managing Replication Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get all replication rules
    rep_rules = conn.protection.get_replication_rules()
    
    # Get replication rule by ID
    rule = conn.protection.get_replication_rule_details(
        replication_rule_id='rrule-123'
    )
    
    # Get replication rule by name
    rules = conn.protection.get_replication_rule_by_name(
        name='dr-replication'
    )
    
    # Modify replication rule
    conn.protection.modify_replication_rule(
        replication_rule_id='rrule-123',
        name='updated-dr-replication',
        rpo='Thirty_Minutes',  # Change RPO
        alert_threshold=10
    )
    
    # Delete replication rule
    conn.protection.delete_replication_rule(
        replication_rule_id='rrule-123'
    )

Replication Sessions
^^^^^^^^^^^^^^^^^^^^

Monitor active replication sessions:

.. code-block:: python

    # Get all replication sessions
    sessions = conn.protection.get_replication_sessions()
    
    # Get replication session details
    session = conn.protection.get_replication_session_details(
        session_id='session-123'
    )
    
    # Get replication sessions for a specific volume
    vol_sessions = conn.protection.get_replication_sessions(
        filter_dict={'local_resource_id': 'eq.vol-123'}
    )
    
    # Get replication session by name
    sessions = conn.protection.get_replication_session_by_name(
        name='vol-123-replication'
    )

Complete Examples
-----------------

Basic Protection Setup
^^^^^^^^^^^^^^^^^^^^^^

Create a complete protection policy with snapshots:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Create hourly snapshot rule
    hourly_rule = conn.protection.create_snapshot_rule_by_interval(
        name='hourly-snapshots',
        interval='One_Hour',
        desired_retention=24
    )
    
    # Create daily snapshot rule
    daily_rule = conn.protection.create_snapshot_rule_by_time_of_day(
        name='daily-snapshots',
        time_of_day='00:00',
        desired_retention=7,
        days_of_week=['Monday', 'Tuesday', 'Wednesday', 
                      'Thursday', 'Friday', 'Saturday', 'Sunday']
    )
    
    # Create weekly snapshot rule
    weekly_rule = conn.protection.create_snapshot_rule_by_time_of_day(
        name='weekly-snapshots',
        time_of_day='00:00',
        desired_retention=4,
        days_of_week=['Sunday']
    )
    
    # Create protection policy
    policy = conn.protection.create_protection_policy(
        name='3-tier-protection',
        description='Hourly (24h) + Daily (7d) + Weekly (4w)',
        snapshot_rule_ids=[
            hourly_rule['id'],
            daily_rule['id'],
            weekly_rule['id']
        ]
    )
    
    print(f"Created protection policy: {policy['id']}")
    
    # Apply to volume
    volume = conn.provisioning.create_volume(
        name='protected-volume',
        size=107374182400,
        protection_policy_id=policy['id']
    )
    
    print(f"Volume {volume['id']} is now protected")

Replication Setup
^^^^^^^^^^^^^^^^^

Set up replication to a remote site:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get remote system (must be pre-configured)
    remote_systems = conn.protection.get_remote_system_list()
    dr_site = [r for r in remote_systems if 'dr-site' in r['name'].lower()][0]
    
    # Create hourly snapshot rule
    snapshot_rule = conn.protection.create_snapshot_rule_by_interval(
        name='repl-hourly-snaps',
        interval='One_Hour',
        desired_retention=24
    )
    
    # Create replication rule
    replication_rule = conn.protection.create_replication_rule(
        name='dr-replication-hourly',
        rpo='One_Hour',
        remote_system_id=dr_site['id'],
        alert_threshold=15
    )
    
    # Create protection policy with both snapshot and replication
    policy = conn.protection.create_protection_policy(
        name='local-and-remote-protection',
        description='Hourly snapshots + replication to DR site',
        snapshot_rule_ids=[snapshot_rule['id']],
        replication_rule_ids=[replication_rule['id']]
    )
    
    # Apply to volume
    volume = conn.provisioning.create_volume(
        name='replicated-volume',
        size=107374182400,
        protection_policy_id=policy['id']
    )
    
    print(f"Volume {volume['id']} is now replicated to DR site")
    
    # Monitor replication
    import time
    time.sleep(5)
    sessions = conn.protection.get_replication_sessions(
        filter_dict={'local_resource_id': f'eq.{volume["id"]}'}
    )
    for session in sessions:
        print(f"Replication state: {session['state']}")
        print(f"Last sync timestamp: {session.get('last_sync_timestamp')}")

Manual Snapshot and Restore
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Take manual snapshots and restore from them:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get volume
    volumes = conn.provisioning.get_volume_by_name(
        volume_name='production-db'
    )
    volume_id = volumes[0]['id']
    
    # Take manual snapshot before maintenance
    snapshot = conn.protection.create_volume_snapshot(
        name='before-maintenance',
        description='Snapshot before database upgrade',
        volume_id=volume_id
    )
    
    print(f"Created snapshot: {snapshot['id']}")
    
    # ... perform maintenance ...
    
    # If something goes wrong, restore from snapshot
    print("Restoring from snapshot...")
    conn.provisioning.restore_volume(
        volume_id=volume_id,
        snap_id_to_restore_from=snapshot['id'],
        create_backup_snap=True  # Create backup of current state
    )
    
    print("Volume restored successfully")
    
    # Cleanup: delete snapshot after successful maintenance
    # conn.protection.delete_volume_snapshot(snapshot_id=snapshot['id'])

Best Practices
--------------

Snapshot Retention
^^^^^^^^^^^^^^^^^^

Choose appropriate retention based on your needs:

.. code-block:: python

    # Frequent, short retention
    hourly = conn.protection.create_snapshot_rule_by_interval(
        name='hourly',
        interval='One_Hour',
        desired_retention=24  # 1 day
    )
    
    # Medium frequency, medium retention
    daily = conn.protection.create_snapshot_rule_by_time_of_day(
        name='daily',
        time_of_day='00:00',
        desired_retention=30  # 1 month
    )
    
    # Infrequent, long retention
    monthly = conn.protection.create_snapshot_rule_by_time_of_day(
        name='monthly',
        time_of_day='00:00',
        desired_retention=12,  # 1 year
        days_of_week=['Sunday']  # First Sunday of month (approximately)
    )

RPO Selection
^^^^^^^^^^^^^

Select RPO based on acceptable data loss:

.. code-block:: python

    # Mission-critical: minimal data loss
    critical_rule = conn.protection.create_replication_rule(
        name='critical-replication',
        rpo='Five_Minutes',  # Max 5 minutes data loss
        remote_system_id=remote_id,
        alert_threshold=3
    )
    
    # Standard: balanced
    standard_rule = conn.protection.create_replication_rule(
        name='standard-replication',
        rpo='One_Hour',  # Max 1 hour data loss
        remote_system_id=remote_id,
        alert_threshold=15
    )
    
    # Non-critical: cost-effective
    archive_rule = conn.protection.create_replication_rule(
        name='archive-replication',
        rpo='One_Day',  # Max 1 day data loss
        remote_system_id=remote_id,
        alert_threshold=120
    )

Policy Organization
^^^^^^^^^^^^^^^^^^^

Organize policies by service level:

.. code-block:: python

    # Platinum: Maximum protection
    platinum = conn.protection.create_protection_policy(
        name='platinum-protection',
        description='5min replication + hourly snaps (24h) + daily (30d)',
        snapshot_rule_ids=[hourly_id, daily_id],
        replication_rule_ids=[critical_repl_id]
    )
    
    # Gold: High protection
    gold = conn.protection.create_protection_policy(
        name='gold-protection',
        description='1hr replication + hourly snaps (24h) + daily (7d)',
        snapshot_rule_ids=[hourly_id, daily_id],
        replication_rule_ids=[standard_repl_id]
    )
    
    # Silver: Standard protection
    silver = conn.protection.create_protection_policy(
        name='silver-protection',
        description='Daily snaps (7d) + weekly (4w)',
        snapshot_rule_ids=[daily_id, weekly_id]
    )
    
    # Bronze: Basic protection
    bronze = conn.protection.create_protection_policy(
        name='bronze-protection',
        description='Daily snaps (7d)',
        snapshot_rule_ids=[daily_id]
    )

See Also
--------

- :doc:`provisioning` - Volume and storage operations
- :doc:`configuration` - System configuration
- :doc:`../use_cases` - Common workflow examples
- :doc:`../getting_started` - Basic usage and setup
