import pytest
import salt.modules.test as testmod

import saltext.rabbitmq.modules.rabbitmq_mod as rabbitmq_module
import saltext.rabbitmq.states.rabbitmq_mod as rabbitmq_state


@pytest.fixture
def configure_loader_modules():
    return {
        rabbitmq_module: {
            "__salt__": {
                "test.echo": testmod.echo,
            },
        },
        rabbitmq_state: {
            "__salt__": {
                "rabbitmq.example_function": rabbitmq_module.example_function,
            },
        },
    }


def test_replace_this_this_with_something_meaningful():
    echo_str = "Echoed!"
    expected = {
        "name": echo_str,
        "changes": {},
        "result": True,
        "comment": f"The 'rabbitmq.example_function' returned: '{echo_str}'",
    }
    assert rabbitmq_state.exampled(echo_str) == expected
