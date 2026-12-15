"""Names an earlier release exported, kept as deprecated aliases of what replaced them."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import httpx
import pytest

import clockster.models as models
from clockster import Clockster
from clockster.models import TimesheetDay

GENERATOR = Path(__file__).resolve().parent.parent / "scripts" / "generate.py"


def renamed() -> dict[str, str]:
    spec = importlib.util.spec_from_file_location("generate", GENERATOR)
    assert spec is not None and spec.loader is not None
    generate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generate)
    table: dict[str, str] = generate.RENAMED

    return table


@pytest.mark.parametrize(("old", "new"), sorted(renamed().items()))
def test_an_old_name_resolves_to_what_replaced_it(old: str, new: str) -> None:
    alias = getattr(models, old)

    assert old in models.__all__

    if not new.isidentifier():
        assert (new, alias) == ("dict[str, Any]", dict[str, Any])

        return

    current = getattr(models, new)

    assert alias.__annotations__ == current.__annotations__
    assert alias.__deprecated__ == f"Use {new}."


def test_an_old_name_type_checks_against_the_new_one_both_ways() -> None:
    day: TimesheetDay = {
        "date": "2026-08-03",
        "user": {"id": 11, "external_id": None},
        "planned": None,
    }
    sent = {"data": [day], "meta": {"users_per_page": 20, "next_cursor": None, "prev_cursor": None}}
    stub = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200, json=sent)))
    answer = Clockster("token", client=stub).timesheets.list(date_from="2026-08-01")

    # The ignore is the check: mypy reports the deprecation, and an unused ignore fails the run.
    rows: list[models.TimesheetsListRow] = answer["data"]  # type: ignore[deprecated]
    back: list[TimesheetDay] = rows
    content: models.UserRequestContent = {"type": "vacation"}

    assert back == [day]
    assert content["type"] == "vacation"
