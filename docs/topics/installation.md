# Installation

Install the extension into the Python environment Salt uses on every minion that manages
RabbitMQ. It has no Python dependencies; the modules load where `rabbitmqctl` is on `PATH`.

:::{tab} State
```yaml
Install Salt RabbitMQ extension:
  pip.installed:
    - name: saltext-rabbitmq
```
:::

:::{tab} Onedir installation
```bash
salt-pip install saltext-rabbitmq
```
:::

:::{tab} Regular installation
```bash
pip install saltext-rabbitmq
```
:::

:::{hint}
Saltexts are not distributed automatically via the fileserver like custom modules, they need to be installed
on each node you want them to be available on.
:::
