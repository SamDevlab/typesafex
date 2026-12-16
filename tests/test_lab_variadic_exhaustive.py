"""Independent exhaustive checks for ordinary homogeneous variadic annotations."""
import itertools
from typing import Union

import pytest

from typesafex.contracts.type_checker import TypeChecker


def integer_args(*values: int):
    pass


def integer_kwargs(**values: int):
    pass


def nested_args(*values: list[int]):
    pass


def union_args(*values: Union[int, str]):
    pass


@pytest.mark.parametrize("function,keyword", [(integer_args, False), (integer_kwargs, True)])
def test_exhaustive_scalar_contracts(function, keyword):
    domain = (0, -1, 2, "1", None, 1.5, True, [])
    checked = 0
    for size in range(5):
        for values in itertools.product(domain, repeat=size):
            expected = all(isinstance(value, int) for value in values)
            args = () if keyword else values
            kwargs = dict(zip((f"k{i}" for i in range(size)), values, strict=True)) if keyword else {}
            result = TypeChecker.validate_args(function, *args, **kwargs)
            assert (not result) == expected, (values, result)
            if not expected:
                first = next(i for i, value in enumerate(values) if not isinstance(value, int))
                location = f"values['k{first}']" if keyword else f"values[{first}]"
                assert location in result["values"][1]
            checked += 1
    assert checked == 4681


@pytest.mark.parametrize(
    ("function", "domain", "accept"),
    [
        (nested_args, ([], [1], [1, 2], ["x"], [1, None], (1,), "x"),
         lambda value: isinstance(value, list) and all(isinstance(x, int) for x in value)),
        (union_args, (1, "x", True, None, 2.5, [], {}),
         lambda value: isinstance(value, (int, str))),
    ],
)
def test_nested_and_union_contracts(function, domain, accept):
    checked = 0
    for size in range(4):
        for values in itertools.product(domain, repeat=size):
            result = TypeChecker.validate_args(function, *values)
            assert (not result) == all(accept(value) for value in values), (values, result)
            checked += 1
    assert checked == 400
