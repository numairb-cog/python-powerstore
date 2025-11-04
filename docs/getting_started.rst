Getting Started
===============

This guide will help you get started with PyPowerStore, a Python library for managing Dell PowerStore storage arrays.

Installation
------------

From PyPI
^^^^^^^^^

You can install PyPowerStore from PyPI using pip:

.. code-block:: bash

    pip install PyPowerStore==3.4.1.0

Replace ``3.4.1.0`` with the desired version number.

From Source
^^^^^^^^^^^

To install from source, navigate to the root of the project where ``setup.py`` is located:

.. code-block:: bash

    git clone https://github.com/dell/python-powerstore.git
    cd python-powerstore
    pip install .

Requirements
------------

PyPowerStore requires Python 3.10, 3.11, or 3.12. The library uses Python's ``requests`` library for HTTP communication.

Basic Connection Setup
----------------------

The main entry point for PyPowerStore is the ``PowerStoreConn`` class. Here's how to establish a connection to your PowerStore array:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False,  # Set to True to verify SSL certificates
        application_type='MyApp',  # Optional: identify your application
        timeout=120.0  # Optional: request timeout in seconds
    )

Connection Parameters
^^^^^^^^^^^^^^^^^^^^^

- **username** (str, required): Array username
- **password** (str, required): Array password
- **server_ip** (str, required): The PowerStore array IP address
- **verify** (bool, optional): Whether to verify SSL certificates. Default: False
- **application_type** (str, optional): Application identifier for tracking
- **timeout** (float, optional): Request timeout in seconds
- **enable_log** (bool, optional): Enable logging. Default: False
- **port_no** (int, optional): Port number. Default: 443

Your First Operations
---------------------

Once connected, you can access various modules through the connection object:

Creating a Volume
^^^^^^^^^^^^^^^^^

.. code-block:: python

    volume = conn.provisioning.create_volume(
        name='my-test-volume',
        size=1073741824  # Size in bytes (1 GB)
    )
    print(f"Created volume: {volume['id']}")

Listing Volumes
^^^^^^^^^^^^^^^

.. code-block:: python

    volumes = conn.provisioning.get_volumes()
    for vol in volumes:
        print(f"Volume: {vol['name']} (ID: {vol['id']})")

Getting Volume Details
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    volume_details = conn.provisioning.get_volume_details(
        volume_id='<volume-id>'
    )
    print(volume_details)

Creating a Host
^^^^^^^^^^^^^^^

.. code-block:: python

    initiators = [
        {
            'port_name': 'iqn.1998-01.com.vmware:host-12345',
            'port_type': 'iSCSI'
        }
    ]
    
    host = conn.provisioning.create_host(
        name='my-host',
        os_type='Linux',
        initiators=initiators
    )
    print(f"Created host: {host['id']}")

Mapping a Volume to a Host
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    conn.provisioning.map_volume_to_host(
        volume_id=volume['id'],
        host_id=host['id']
    )
    print("Volume mapped successfully")

Complete Example
----------------

Here's a complete example that creates a volume, creates a host, maps the volume, and then cleans up:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    # Establish connection
    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # Create a volume
    volume = conn.provisioning.create_volume(
        name='demo-volume',
        size=1073741824
    )
    print(f"Created volume: {volume['id']}")

    # Create a host
    initiators = [
        {
            'port_name': 'iqn.1998-01.com.vmware:demo-host',
            'port_type': 'iSCSI'
        }
    ]
    host = conn.provisioning.create_host(
        name='demo-host',
        os_type='Linux',
        initiators=initiators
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

    # Cleanup: Unmap, delete host, delete volume
    conn.provisioning.unmap_volume_from_host(
        volume_id=volume['id'],
        host_id=host['id']
    )
    conn.provisioning.delete_host(host_id=host['id'])
    conn.provisioning.delete_volume(volume_id=volume['id'])
    print("Cleanup completed")

Next Steps
----------

- Explore the :doc:`api_overview` to understand PyPowerStore's architecture and common patterns
- Review the :doc:`modules/index` for detailed documentation on all available modules
- Check out :doc:`use_cases` for common workflow examples
- Browse the ``ProgrammersGuideExamples/`` directory in the repository for more examples

Error Handling
--------------

PyPowerStore raises ``PowerStoreException`` for errors:

.. code-block:: python

    from PyPowerStore.utils.exception import PowerStoreException

    try:
        volume = conn.provisioning.create_volume(
            name='test-volume',
            size=1073741824
        )
    except PowerStoreException as e:
        print(f"Error: {e.msg}")
        print(f"Status code: {e.status_code}")
