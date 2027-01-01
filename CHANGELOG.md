The changelog format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

This project uses [Semantic Versioning](https://semver.org/) - MAJOR.MINOR.PATCH

# Changelog

## 0.1.1 (2027-01-01)


### Changed

- Salt is no longer a hard dependency. It is expected to come from the target environment (the NG onedir or an OS package), so installing the extension no longer tries to pull Salt and its dependencies from PyPI. Install `saltext.rabbitmq[salt]` to opt in.

## 0.1.0 (2027-01-01)


### Added

- Migrated the rabbitmq execution module and the rabbitmq_cluster, rabbitmq_plugin, rabbitmq_policy, rabbitmq_upstream, rabbitmq_user and rabbitmq_vhost state modules from the SaltStack NG core into this standalone extension, without behavioural changes.
