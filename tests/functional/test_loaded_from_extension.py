"""
Check that the Salt loader serves the RabbitMQ modules from this extension.

Salt still ships modules with the same names. The extension keeps the file
names of the core modules so that the loader, which searches extension
directories first, picks the extension copies. These tests fail if any
function comes from ``site-packages/salt/`` instead.
"""

import ast
import inspect
import os
import pathlib
import stat

import pytest
import salt.loader

from saltext.rabbitmq import PACKAGE_ROOT

STATE_MODULES = (
    "rabbitmq_cluster",
    "rabbitmq_plugin",
    "rabbitmq_policy",
    "rabbitmq_upstream",
    "rabbitmq_user",
    "rabbitmq_vhost",
)


@pytest.fixture(scope="module", autouse=True)
def fake_rabbitmq_binaries(tmp_path_factory):
    """
    Every module here loads only if ``rabbitmqctl`` is on ``PATH``.
    The tests never run the commands; ``__virtual__`` only looks them up.
    """
    bindir = tmp_path_factory.mktemp("fake-rabbitmq-bin")
    for name in ("rabbitmqctl", "rabbitmq-plugins"):
        path = bindir / name
        path.write_text("#!/bin/sh\nexit 0\n")
        path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("PATH", f"{bindir}{os.pathsep}{os.environ.get('PATH', '')}")
        yield bindir


def _public_functions(path):
    """
    Public functions of a module file, including aliases made with
    ``salt.utils.functools.alias_function``.
    """
    names = set()
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.FunctionDef):
            names.add(node.name)
        elif (
            isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Call)
            and getattr(node.value.func, "attr", None) == "alias_function"
        ):
            names.update(target.id for target in node.targets)
    return {name for name in names if not name.startswith("_")}


def _source(loaded):
    return pathlib.Path(inspect.getfile(loaded.func)).resolve()


def _loaded(loader, virtualname):
    # Iterating the loader loads every module file, so this lists all the
    # functions served under the virtual name, whichever file they come from.
    return sorted(key for key in loader if key.startswith(f"{virtualname}."))


pytestmark = [
    pytest.mark.skip_on_windows(reason="The fake rabbitmqctl is a POSIX shell script"),
]


def test_module_loaded_from_extension(modules):
    expected = PACKAGE_ROOT / "modules" / "rabbitmq.py"
    names = _loaded(modules, "rabbitmq")
    assert names, "the rabbitmq execution module did not load"
    for name in names:
        assert _source(modules[name]) == expected, name
    assert {name.split(".", 1)[1] for name in names} == _public_functions(expected)


@pytest.fixture(scope="module")
def raw_states(loaders):
    """
    The ``states`` fixture wraps every state function in a proxy that calls
    ``state.single``, which hides the source file. Load the state modules
    again without the wrapper.
    """
    return salt.loader.states(
        loaders.opts,
        functions=loaders.modules,
        utils=loaders.utils,
        serializers=loaders.serializers,
        context=loaders.context,
        loaded_base_name=f"{__name__}.raw_states",
    )


@pytest.mark.parametrize("state_module", STATE_MODULES)
def test_state_module_loaded_from_extension(raw_states, state_module):
    expected = PACKAGE_ROOT / "states" / f"{state_module}.py"
    names = _loaded(raw_states, state_module)
    assert names, f"the {state_module} state module did not load"
    for name in names:
        assert _source(raw_states[name]) == expected, name
    assert {name.split(".", 1)[1] for name in names} == _public_functions(expected)
