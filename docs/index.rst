.. PyPowerStore documentation master file, created by
   sphinx-quickstart on Thu May 29 14:21:10 2024.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to PyPowerStore's documentation!
========================================

PyPowerStore is a Python library for managing Dell PowerStore storage arrays. This documentation provides comprehensive guidance for using the SDK to automate storage operations, configure data protection, and monitor performance.

.. toctree::
   :maxdepth: 2
   :caption: Getting Started:

   getting_started
   api_overview

.. toctree::
   :maxdepth: 2
   :caption: API Reference:

   modules/index

.. toctree::
   :maxdepth: 2
   :caption: Examples:

   use_cases

About PyPowerStore
==================

PyPowerStore is a Python SDK for Dell PowerStore arrays that provides:

- **Comprehensive API Coverage**: Access to all major PowerStore operations
- **Easy to Use**: Pythonic interface with clear, consistent patterns
- **Well Documented**: Extensive documentation with real-world examples
- **Production Ready**: Used in production environments worldwide
- **Active Development**: Regular updates and new features

Key Features
------------

- Block storage provisioning (volumes, hosts, mappings)
- File storage services (NAS, NFS, SMB)
- Data protection (snapshots, replication, policies)
- System configuration (networks, users, security)
- Performance monitoring (metrics collection)
- Metro volumes for high availability

Quick Start
-----------

Install PyPowerStore from PyPI:

.. code-block:: bash

    pip install PyPowerStore

Create your first connection:

.. code-block:: python

    from PyPowerStore import powerstore_conn

    conn = powerstore_conn.PowerStoreConn(
        username='admin',
        password='password',
        server_ip='10.0.0.1',
        verify=False
    )

    # List volumes
    volumes = conn.provisioning.get_volumes()
    print(f"Found {len(volumes)} volumes")

Support and Resources
---------------------

- **GitHub Repository**: https://github.com/dell/python-powerstore
- **Issues**: Report bugs and request features on GitHub
- **Examples**: See the ``ProgrammersGuideExamples/`` directory in the repository
- **Dell Support**: For PowerStore array support, contact Dell Support

Version Information
-------------------

- **Current Version**: 3.4.1.0
- **Python Support**: 3.10, 3.11, 3.12
- **PowerStore Support**: All PowerStore models and firmware versions

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
