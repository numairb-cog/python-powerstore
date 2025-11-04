Metrics
=======

The ``MetricsFunctions`` module provides performance metrics collection from PowerStore arrays, enabling monitoring and analysis of system performance.

Overview
--------

The Metrics module handles:

- **Performance Data Collection**: Retrieve performance metrics for various entity types
- **Multiple Time Intervals**: Support for different granularities from 5 seconds to 1 day
- **Entity Types**: Collect metrics from volumes, appliances, nodes, clusters, and more
- **Historical Data**: Access performance data over time for trend analysis

Accessing the Module
--------------------

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(username, password, server_ip)
    
    # Access metrics operations
    metrics = conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id='vol-123',
        interval='Five_Mins'
    )

Performance Metrics Collection
------------------------------

Getting Performance Metrics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Get volume performance metrics
    volume_metrics = conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id='vol-123',
        interval='Five_Mins'
    )
    
    print(f"Timestamp: {volume_metrics['timestamp']}")
    print(f"Read IOPS: {volume_metrics['read_iops']}")
    print(f"Write IOPS: {volume_metrics['write_iops']}")
    print(f"Read Bandwidth: {volume_metrics['read_bandwidth']} MB/s")
    print(f"Write Bandwidth: {volume_metrics['write_bandwidth']} MB/s")

**Parameters:**

- **entity** (str, required): The entity type to get metrics for
- **entity_id** (str, required): The ID of the specific entity
- **interval** (str, required): The time interval for metric collection

Supported Entities
^^^^^^^^^^^^^^^^^^

The following entity types are supported:

**Storage Entities**
- ``volume``: Individual volume performance
- ``volume_group``: Aggregate performance of volume groups
- ``appliance``: Appliance-level performance
- ``node``: Individual node performance
- ``cluster``: Cluster-wide performance

**File Entities**
- ``file_system``: Filesystem performance
- ``nas_server``: NAS server performance

**Network Entities**
- ``fe_port``: Front-end port performance (host-facing)
- ``be_port``: Back-end port performance (drive-facing)

**Other Entities**
- ``smb_share``: SMB share-specific metrics
- ``nfs_export``: NFS export-specific metrics

Metric Intervals
^^^^^^^^^^^^^^^^

Available intervals from most granular to least granular:

- ``Five_Sec``: 5-second intervals (very high frequency)
- ``Twenty_Sec``: 20-second intervals (high frequency)
- ``Five_Mins``: 5-minute intervals (standard monitoring)
- ``One_Hour``: 1-hour intervals (hourly aggregation)
- ``One_Day``: 1-day intervals (daily aggregation)
- ``Best_Available``: Automatically select best available interval

**Note:** Shorter intervals provide more detail but retain data for less time. Longer intervals are kept for extended historical analysis.

Metric Types
^^^^^^^^^^^^

Common metrics returned vary by entity type but typically include:

**I/O Metrics**
- ``read_iops``: Read operations per second
- ``write_iops``: Write operations per second
- ``total_iops``: Total operations per second

**Bandwidth Metrics**
- ``read_bandwidth``: Read throughput (MB/s)
- ``write_bandwidth``: Write throughput (MB/s)
- ``total_bandwidth``: Total throughput (MB/s)

**Latency Metrics**
- ``read_latency``: Average read latency (microseconds)
- ``write_latency``: Average write latency (microseconds)
- ``avg_latency``: Average overall latency (microseconds)

**Utilization Metrics**
- ``cpu_utilization``: CPU usage percentage (appliance/node)
- ``cache_hit_ratio``: Cache hit percentage
- ``queue_depth``: Average I/O queue depth

Complete Examples
-----------------

Monitor Volume Performance
^^^^^^^^^^^^^^^^^^^^^^^^^^

Monitor a volume's performance over time:

.. code-block:: python

    from PyPowerStore import powerstore_conn
    import time

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get volume to monitor
    volumes = conn.provisioning.get_volume_by_name(
        volume_name='production-db'
    )
    volume_id = volumes[0]['id']
    
    # Collect metrics every 5 minutes
    for i in range(12):  # Monitor for 1 hour
        try:
            metrics = conn.metrics.get_performance_metrics(
                entity='volume',
                entity_id=volume_id,
                interval='Five_Mins'
            )
            
            print(f"\n--- Metrics at {metrics.get('timestamp', 'N/A')} ---")
            print(f"Read IOPS: {metrics.get('read_iops', 0):,.0f}")
            print(f"Write IOPS: {metrics.get('write_iops', 0):,.0f}")
            print(f"Total IOPS: {metrics.get('total_iops', 0):,.0f}")
            print(f"Read BW: {metrics.get('read_bandwidth', 0):,.2f} MB/s")
            print(f"Write BW: {metrics.get('write_bandwidth', 0):,.2f} MB/s")
            print(f"Read Latency: {metrics.get('read_latency', 0):,.0f} μs")
            print(f"Write Latency: {metrics.get('write_latency', 0):,.0f} μs")
            
        except Exception as e:
            print(f"Error collecting metrics: {e}")
        
        # Wait 5 minutes before next collection
        if i < 11:  # Don't wait after last iteration
            time.sleep(300)

Compare Multiple Volumes
^^^^^^^^^^^^^^^^^^^^^^^^^

Compare performance across multiple volumes:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get volumes to compare
    volume_names = ['prod-db-vol1', 'prod-db-vol2', 'prod-db-vol3']
    volume_metrics = {}
    
    for vol_name in volume_names:
        volumes = conn.provisioning.get_volume_by_name(volume_name=vol_name)
        if volumes:
            vol_id = volumes[0]['id']
            
            try:
                metrics = conn.metrics.get_performance_metrics(
                    entity='volume',
                    entity_id=vol_id,
                    interval='Five_Mins'
                )
                volume_metrics[vol_name] = metrics
            except Exception as e:
                print(f"Error getting metrics for {vol_name}: {e}")
    
    # Display comparison
    print("\n=== Volume Performance Comparison ===")
    print(f"{'Volume':<20} {'IOPS':<12} {'Bandwidth':<15} {'Latency':<15}")
    print("-" * 62)
    
    for vol_name, metrics in volume_metrics.items():
        total_iops = metrics.get('total_iops', 0)
        total_bw = metrics.get('total_bandwidth', 0)
        avg_latency = metrics.get('avg_latency', 0)
        
        print(f"{vol_name:<20} {total_iops:>10,.0f}  "
              f"{total_bw:>12,.2f} MB/s  {avg_latency:>12,.0f} μs")

Monitor Appliance Health
^^^^^^^^^^^^^^^^^^^^^^^^^

Monitor overall appliance performance:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get all appliances
    appliances = conn.config_mgmt.get_appliance_list()
    
    print("=== Appliance Performance Summary ===\n")
    
    for appliance in appliances:
        appliance_id = appliance['id']
        appliance_name = appliance['name']
        
        try:
            metrics = conn.metrics.get_performance_metrics(
                entity='appliance',
                entity_id=appliance_id,
                interval='Five_Mins'
            )
            
            print(f"Appliance: {appliance_name}")
            print(f"  Total IOPS: {metrics.get('total_iops', 0):,.0f}")
            print(f"  Total Bandwidth: {metrics.get('total_bandwidth', 0):,.2f} MB/s")
            print(f"  Average Latency: {metrics.get('avg_latency', 0):,.0f} μs")
            print(f"  CPU Utilization: {metrics.get('cpu_utilization', 0):.1f}%")
            print(f"  Cache Hit Ratio: {metrics.get('cache_hit_ratio', 0):.1f}%")
            print()
            
        except Exception as e:
            print(f"  Error: {e}\n")

Track Performance Trends
^^^^^^^^^^^^^^^^^^^^^^^^

Collect and analyze performance trends over different intervals:

.. code-block:: python

    from PyPowerStore import powerstore_conn
    from datetime import datetime

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get volume
    volumes = conn.provisioning.get_volume_by_name(volume_name='my-volume')
    volume_id = volumes[0]['id']
    
    # Collect metrics at different intervals
    intervals = ['Five_Mins', 'One_Hour', 'One_Day']
    
    print("=== Performance Trends ===\n")
    print(f"Volume: {volumes[0]['name']} (ID: {volume_id})")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    for interval in intervals:
        try:
            metrics = conn.metrics.get_performance_metrics(
                entity='volume',
                entity_id=volume_id,
                interval=interval
            )
            
            print(f"{interval} Metrics:")
            print(f"  IOPS: {metrics.get('total_iops', 0):,.0f}")
            print(f"  Bandwidth: {metrics.get('total_bandwidth', 0):,.2f} MB/s")
            print(f"  Latency: {metrics.get('avg_latency', 0):,.0f} μs")
            print()
            
        except Exception as e:
            print(f"{interval}: Error - {e}\n")

Monitor NAS Performance
^^^^^^^^^^^^^^^^^^^^^^^

Monitor file storage performance:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Get NAS server
    nas_servers = conn.provisioning.get_nas_server_by_name(
        name='file-server-01'
    )
    nas_id = nas_servers[0]['id']
    
    # Get NAS server metrics
    nas_metrics = conn.metrics.get_performance_metrics(
        entity='nas_server',
        entity_id=nas_id,
        interval='Five_Mins'
    )
    
    print("=== NAS Server Performance ===")
    print(f"NAS Server: {nas_servers[0]['name']}")
    print(f"Read IOPS: {nas_metrics.get('read_iops', 0):,.0f}")
    print(f"Write IOPS: {nas_metrics.get('write_iops', 0):,.0f}")
    print(f"Read Bandwidth: {nas_metrics.get('read_bandwidth', 0):,.2f} MB/s")
    print(f"Write Bandwidth: {nas_metrics.get('write_bandwidth', 0):,.2f} MB/s")
    print(f"Average Latency: {nas_metrics.get('avg_latency', 0):,.0f} μs")

Best Practices
--------------

Interval Selection
^^^^^^^^^^^^^^^^^^

Choose the appropriate interval based on your use case:

.. code-block:: python

    # Real-time monitoring (5-20 seconds)
    real_time_metrics = conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id=vol_id,
        interval='Five_Sec'  # or 'Twenty_Sec'
    )
    
    # Standard monitoring (5 minutes)
    standard_metrics = conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id=vol_id,
        interval='Five_Mins'  # Good balance of detail and retention
    )
    
    # Trending and reporting (1 hour or 1 day)
    trend_metrics = conn.metrics.get_performance_metrics(
        entity='volume',
        entity_id=vol_id,
        interval='One_Day'  # Long-term historical data
    )

Error Handling
^^^^^^^^^^^^^^

Always handle potential errors when collecting metrics:

.. code-block:: python

    from PyPowerStore.utils.exception import PowerStoreException

    try:
        metrics = conn.metrics.get_performance_metrics(
            entity='volume',
            entity_id=volume_id,
            interval='Five_Mins'
        )
    except PowerStoreException as e:
        if e.status_code == 404:
            print(f"Entity not found: {volume_id}")
        else:
            print(f"Error collecting metrics: {e.msg}")
    except Exception as e:
        print(f"Unexpected error: {e}")

Performance Impact
^^^^^^^^^^^^^^^^^^

Be mindful of the performance impact of metric collection:

.. code-block:: python

    import time

    # Avoid excessive polling
    # Good: Poll every 5 minutes
    while True:
        metrics = conn.metrics.get_performance_metrics(
            entity='volume',
            entity_id=vol_id,
            interval='Five_Mins'
        )
        # Process metrics...
        time.sleep(300)  # 5 minutes
    
    # Bad: Polling too frequently
    # while True:
    #     metrics = conn.metrics.get_performance_metrics(...)
    #     time.sleep(5)  # Too frequent, unnecessary load

Data Retention
^^^^^^^^^^^^^^

Understand data retention policies:

- ``Five_Sec`` and ``Twenty_Sec``: Short retention (hours)
- ``Five_Mins``: Medium retention (days)
- ``One_Hour`` and ``One_Day``: Long retention (weeks to months)

Use longer intervals for historical analysis and trend reporting.

Metric Aggregation
^^^^^^^^^^^^^^^^^^

Aggregate metrics when monitoring multiple entities:

.. code-block:: python

    # Collect metrics for all volumes in a volume group
    vg = conn.provisioning.get_volume_group_by_name(name='my-vg')
    volumes = conn.provisioning.get_volumes_from_volume_group(
        volume_group_id=vg[0]['id']
    )
    
    total_iops = 0
    total_bandwidth = 0
    
    for volume in volumes:
        metrics = conn.metrics.get_performance_metrics(
            entity='volume',
            entity_id=volume['id'],
            interval='Five_Mins'
        )
        total_iops += metrics.get('total_iops', 0)
        total_bandwidth += metrics.get('total_bandwidth', 0)
    
    print(f"Volume Group Total IOPS: {total_iops:,.0f}")
    print(f"Volume Group Total Bandwidth: {total_bandwidth:,.2f} MB/s")

Use Cases
---------

Performance Monitoring
^^^^^^^^^^^^^^^^^^^^^^

Use metrics for continuous performance monitoring:

- Monitor volume performance during peak hours
- Track appliance utilization trends
- Identify performance bottlenecks
- Validate SLO compliance

Capacity Planning
^^^^^^^^^^^^^^^^^

Use historical metrics for capacity planning:

- Analyze growth trends over time (One_Day interval)
- Project future capacity needs
- Optimize storage allocation
- Plan for workload expansion

Troubleshooting
^^^^^^^^^^^^^^^

Use metrics to diagnose issues:

- Identify high-latency volumes
- Detect abnormal I/O patterns
- Correlate performance with application issues
- Validate tuning changes

Reporting
^^^^^^^^^

Generate performance reports:

- Daily performance summaries
- Monthly capacity reports
- SLA compliance reports
- Trend analysis for management

See Also
--------

- :doc:`provisioning` - Volume and storage operations
- :doc:`configuration` - Appliance and cluster management
- :doc:`../use_cases` - Common workflow examples
- :doc:`../getting_started` - Basic usage and setup
