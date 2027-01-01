"""
Integration tests for the rabbitmq_user states
"""

# These tests were moved from Salt without logic changes. Keep them close to
# upstream until behavioural parity is confirmed; clean up after 1.0.0.
# pylint: disable=unused-argument

import logging
from unittest.mock import patch

import pytest
from salt.utils.versions import Version

from saltext.rabbitmq.modules import rabbitmq
from saltext.rabbitmq.states import rabbitmq_vhost

log = logging.getLogger(__name__)

docker = pytest.importorskip("docker")

pytestmark = [
    pytest.mark.slow_test,
    pytest.mark.skip_if_binaries_missing("docker", "dockerd", reason="Docker not installed"),
    pytest.mark.skipif(
        Version(docker.__version__) < Version("4.0.0"),
        reason="Test does not work in this version of docker-py",
    ),
]


@pytest.fixture
def configure_loader_modules(docker_cmd_run_all_wrapper):
    return {
        rabbitmq_vhost: {
            "__salt__": {
                "rabbitmq.vhost_exists": rabbitmq.vhost_exists,
                "rabbitmq.add_vhost": rabbitmq.add_vhost,
                "rabbitmq.delete_vhost": rabbitmq.delete_vhost,
            },
            "__opts__": {"test": False},
            "_utils__": {},
        },
        rabbitmq: {
            "__salt__": {"cmd.run_all": docker_cmd_run_all_wrapper},
            "__opts__": {},
            "_utils__": {},
        },
    }


def test_present_absent(docker_cmd_run_all_wrapper):
    """
    Test rabbitmq_vhost.present
    """

    # Clear the user
    ret = rabbitmq_vhost.present("vhost")
    expected = {
        "name": "vhost",
        "result": True,
        "comment": 'Adding vhost "vhost" ...\n',
        "changes": {"old": "", "new": "vhost"},
    }
    assert ret == expected

    # Delete the user
    ret = rabbitmq_vhost.absent("vhost")
    expected = {
        "name": "vhost",
        "result": True,
        "comment": 'Deleting vhost "vhost" ...\n',
        "changes": {"old": "vhost", "new": ""},
    }

    assert ret == expected


def test_absent(docker_cmd_run_all_wrapper):
    """
    Test rabbitmq_vhost.present
    """

    # Delete the user
    ret = rabbitmq_vhost.absent("vhost")
    expected = {
        "name": "vhost",
        "result": True,
        "comment": "Virtual Host 'vhost' is not present.",
        "changes": {},
    }
    assert ret == expected


def test_present(rabbitmq_container):
    """
    Ported from Salt's ``tests/integration/states/test_rabbitmq_vhost.py``
    (``RabbitVHostTestCase.test_present``): test mode does not report
    success for a virtual host that does not exist yet.
    """
    with patch.dict(rabbitmq_vhost.__opts__, {"test": True}):
        ret = rabbitmq_vhost.present("null_host")
    assert not ret["result"]
