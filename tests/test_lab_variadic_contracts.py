from typing import Any

import pytest

from typesafex.contracts.type_checker import TypeChecker


def positional(*values: int):
    pass


def keyword(**values: int):
    pass


def mixed(x: str, /, *values: int, flag: bool = False, **extras: str):
    pass


def nested(*values: list[int], **extras: list[int]):
    pass


def untyped(*values, **extras):
    pass


def arbitrary(*values: Any, **extras: Any):
    pass


@pytest.mark.parametrize(
    ("func", "args", "kwargs", "key", "location"),
    [
        (positional, (1, 2), {}, None, None),
        (positional, (1, "bad"), {}, "values", "values[1]"),
        (positional, (), {}, None, None),
        (keyword, (), {"a": 1, "b": 2}, None, None),
        (keyword, (), {"a": 1, "b": "bad"}, "values", "values['b']"),
        (keyword, (), {}, None, None),
        (mixed, ("x", 1), {"flag": True, "a": "ok"}, None, None),
        (mixed, ("x", 1), {"flag": True, "a": 2}, "extras", "extras['a']"),
        (mixed, ("x", 1), {"flag": "bad"}, "flag", "flag"),
        (mixed, (1,), {}, "x", "x"),
        (nested, ([1], [2]), {"a": [3]}, None, None),
        (nested, ([1, "bad"],), {}, "values", "values[0][1]"),
        (nested, (), {"a": [1, "bad"]}, "extras", "extras['a'][1]"),
        (untyped, (1, "x"), {"a": object()}, None, None),
        (arbitrary, (1, "x"), {"a": object()}, None, None),
    ],
)
def test_variadic_contracts(func, args, kwargs, key, location):
    violations = TypeChecker.validate_args(func, *args, **kwargs)
    assert set(violations) == ({key} if key else set())
    if key:
        assert location in violations[key][1]
