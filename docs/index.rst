``saltext-rabbitmq``: Manage RabbitMQ with Salt
===============================================

Salt Extension for managing RabbitMQ users, virtual hosts, permissions, policies, plugins,
federation upstreams and clusters through ``rabbitmqctl`` and ``rabbitmq-plugins``.

It provides the ``rabbitmq`` execution module and the ``rabbitmq_cluster``,
``rabbitmq_plugin``, ``rabbitmq_policy``, ``rabbitmq_upstream``, ``rabbitmq_user`` and
``rabbitmq_vhost`` state modules. They were part of the SaltStack NG core until they moved to
this extension; existing states and ``rabbitmq.*`` calls work as before. On Salt releases that
still bundle these modules, the Salt loader uses the ones from the extension.

.. toctree::
  :maxdepth: 2
  :caption: Guides
  :hidden:

  topics/installation

.. toctree::
  :maxdepth: 2
  :caption: Provided Modules
  :hidden:

  ref/modules/index
  ref/states/index

.. toctree::
  :maxdepth: 2
  :caption: Reference
  :hidden:

  changelog


Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
