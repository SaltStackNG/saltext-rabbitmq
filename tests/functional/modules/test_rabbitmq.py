import pytest

pytestmark = [
    pytest.mark.requires_salt_modules("rabbitmq.example_function"),
]


@pytest.fixture
def rabbitmq(modules):
    return modules.rabbitmq


def test_replace_this_this_with_something_meaningful(rabbitmq):
    echo_str = "Echoed!"
    res = rabbitmq.example_function(echo_str)
    assert res == echo_str
