import asyncio

import pytest

from typesafex import ContractViolationError, ensure_types, get_session_violations
from typesafex.core import engine


@pytest.mark.parametrize("async_mode", [False, True])
@pytest.mark.parametrize("mode", ["strict", "warn", "off"])
def test_public_variadic_decorator(monkeypatch, async_mode, mode):
    monkeypatch.setitem(engine.CONFIG, "raise_on_violation", True)
    token = engine.mode_context.set(mode)
    calls = []

    @ensure_types
    def sync(*values: int, **extras: str) -> int:
        calls.append((values, extras))
        return len(values)

    @ensure_types
    async def asynchronous(*values: int, **extras: str) -> int:
        calls.append((values, extras))
        return len(values)

    def invoke(*args, **kwargs):
        if async_mode:
            return asyncio.run(asynchronous(*args, **kwargs))
        return sync(*args, **kwargs)

    try:
        assert invoke(1, 2, label="ok") == 2
        assert get_session_violations() == []
        if mode == "strict":
            with pytest.raises(ContractViolationError):
                invoke("bad")
            assert len(calls) == 1
        else:
            assert invoke("bad") == 1
            assert len(calls) == 2
        records = get_session_violations()
        assert len(records) == (0 if mode == "off" else 1)
        if records:
            assert records[0]["contract_type"] == "type_checker"
    finally:
        engine.mode_context.reset(token)
