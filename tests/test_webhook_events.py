"""Webhook event names: the known ones as a set, and any other carried as the string it is."""

from __future__ import annotations

import json
from typing import Any

import httpx

from clockster import Clockster
from clockster.models import WebhooksEvent

UNKNOWN = "invoice.paid"


def recording(answer: dict[str, Any], seen: list[httpx.Request]) -> Clockster:
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)

        return httpx.Response(200, json=answer)

    return Clockster("token", client=httpx.Client(transport=httpx.MockTransport(handler)))


def test_an_event_this_release_does_not_know_is_read_and_sent_back_as_it_arrived() -> None:
    seen: list[httpx.Request] = []
    endpoint = {"id": 4, "url": "https://example.com", "events": [UNKNOWN], "active": True}
    clockster = recording({"data": endpoint}, seen)

    read = clockster.webhooks.get(4)["data"]
    clockster.webhooks.update(4, {"url": read["url"], "events": read["events"], "active": True})

    assert read["events"] == [UNKNOWN]
    assert json.loads(seen[1].content)["events"] == [UNKNOWN]


def test_a_filter_takes_a_known_event_and_an_unknown_one_alike() -> None:
    seen: list[httpx.Request] = []
    known: WebhooksEvent = "task.completed"

    recording({"data": []}, seen).webhooks.deliveries.list(events=[known, UNKNOWN])

    assert seen[0].url.params["events"] == f"task.completed,{UNKNOWN}"
