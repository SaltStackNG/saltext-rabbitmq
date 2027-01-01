import pytest
import salt.modules.test as testmod

import saltext.rabbitmq.modules.rabbitmq_mod as rabbitmq_module


@pytest.fixture
def configure_loader_modules():
    module_globals = {
        "__salt__": {"test.echo": testmod.echo},
    }
    return {
        rabbitmq_module: module_globals,
    }


def test_replace_this_this_with_something_meaningful():
    echo_str = "Echoed!"
    assert rabbitmq_module.example_function(echo_str) == echo_str
