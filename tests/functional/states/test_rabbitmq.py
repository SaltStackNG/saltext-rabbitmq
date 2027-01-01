import pytest

pytestmark = [
    pytest.mark.requires_salt_states("rabbitmq.exampled"),
]


@pytest.fixture
def rabbitmq(states):
    return states.rabbitmq


def test_replace_this_this_with_something_meaningful(rabbitmq):
    echo_str = "Echoed!"
    ret = rabbitmq.exampled(echo_str)
    assert ret.result
    assert not ret.changes
    assert echo_str in ret.comment
