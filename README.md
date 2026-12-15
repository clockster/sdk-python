# clockster

Official Python SDK for the [Clockster Company API](https://api.clockster.com/openapi/v3.json).

Server-to-server client for a company's employees, structure, schedules, attendance, tasks and
documents. Typed from the API's OpenAPI document. One dependency, `httpx`.

```bash
pip install clockster
```

Requires Python 3.10 or newer.

## Quickstart

One token authenticates one company. Create it under Settings → API in the web application.

```python
import os

from clockster import Clockster

clockster = Clockster(token=os.environ["CLOCKSTER_TOKEN"])

me = clockster.me()

locations = clockster.locations.upsert({"items": [{"external_id": "HQ", "title": "Head office"}]})

clockster.users.upsert(
    {
        "users": [
            {
                "external_id": "HR-1",
                "first_name": "Aisulu",
                "role": "employee",
                "location_id": locations["data"][0]["id"],
            }
        ]
    }
)

timesheets = clockster.timesheets.list(date_from="2026-08-01", date_to="2026-08-31")
```

A method answers the parsed body, so rows are `response["data"]`. Nothing is validated on the way
in: the answer is the JSON as it arrived, and a field we add tomorrow reaches your code today.

## Regions

Clockster runs in two regions, each with its own web application and API host:

| Region | Web application | API host |
|---|---|---|
| Global | `app.clockster.com` | `https://api.clockster.com`, the default |
| UZ | `uz.clockster.com` | `https://api.uz.clockster.com` |

A company lives in one region and works in that region's web application. A token works only in its
company's region; sent to the other one, it answers 401 `unauthenticated` (`AuthenticationError`).
For a company in UZ, set the host:

```python
clockster = Clockster(token=os.environ["CLOCKSTER_TOKEN"], base_url="https://api.uz.clockster.com")
```

## Options

```python
clockster = Clockster(
    token,
    base_url="https://demo.clockster.com",  # a demo stand instead of production
    timeout=60.0,                           # seconds, applied to each request
    user_agent="acme-hr/1.4",               # your integration, ahead of this SDK in our request log
    client=recording,                       # your own httpx client, yours to close
)
```

Nothing is retried unless you turn it on: pass a `client` whose transport retries, such as
`httpx.Client(transport=httpx.HTTPTransport(retries=2))`, which retries a connection that failed.

Requests carry `clockster-python/<version>`, after your `user_agent` where you give one
(`acme-hr/1.4 clockster-python/<version>`), so our request log shows which integration made a call
and through which client. The token is read per request, so rotating it does not require a
new client.

## Refusals

A refusal is raised, never returned.

```python
from clockster import ClocksterError, RateLimitError, ValidationError

try:
    clockster.users.upsert({"users": [{"first_name": "Aisulu"}]})
except ValidationError as error:
    print(error.code, error.errors)  # validation_failed {'users.0.role': [...]}
except RateLimitError as error:
    print(error.retry_after)  # seconds, from Retry-After
except ClocksterError as error:
    print(error.code, error.request_id)
```

`code` is what to branch on; `message` is for a log; quote `request_id` when asking us about a
call. `AuthenticationError`, `ForbiddenError`, `NotFoundError`, `ConflictError`, `ValidationError`,
`RateLimitError` and `ServerError` all descend from `ClocksterError`, so catching that one catches
everything.

## What is available

| Group | Operations |
| --- | --- |
| `me()` | — |
| `users` | `list` `get` `upsert` `dismiss` |
| `locations`, `departments`, `positions`, `user_filters` | `list` `get` `upsert` `delete` |
| `schedules` | `create` `get` `delete` |
| `attendance` | `list` `record` |
| `timesheets` | `list` |
| `tasks` | `list` `get` `upsert` `delete` |
| `documents` | `list` `get` `upsert` `delete` |
| `files` | `upload` |
| `payroll.payslips` | `list` |
| `payroll.single_adjustments` | `list` `create` `delete` |
| `user_requests` | `list` `get` |
| `webhooks` | `list` `get` `create` `update` `delete` `rotate_secret` |
| `webhooks.deliveries` | `list` `get` `redeliver` |
| `webhooks.events` | `list` |

## Paging

Listings are cursor-paged. `paginate` walks the pages and yields the rows:

```python
from clockster import paginate

for user in paginate(clockster.users.list, per_page=100):
    print(user["external_id"] or user["id"])
```

Filters go where you would put them anyway; the cursor is the helper's business:

```python
for mark in paginate(clockster.attendance.list, date_from="2026-08-01", date_to="2026-08-31"):
    print(mark["id"])
```

A refused page raises where it was refused — a half-read listing is not a result. A cursor is bound
to the filters it was issued under; change them and start again.

Listings answer oldest first, so a first call on a long-lived company lands years back. Ask with
`updated_since` when you want recent activity rather than all of it.

## Relations

A related object is absent unless `include` names it, and its type says so: `location` on an
employee, `user` on a mark.

```python
users = clockster.users.list(include=["location", "department"])

print(users["data"][0]["location"]["title"])
```

Every list parameter takes a list and travels comma-separated: `include`, `ids`, `locations` and
the rest.

An absent key is not the same as a null one. `null` means we know the value is empty; absent means
you did not ask.

## Types

The shapes are `TypedDict`s, so a type checker sees the fields of a row while your code keeps
plain dictionaries:

```python
from clockster.models import Employee

user: Employee
for user in paginate(clockster.users.list):
    print(user["first_name"])
```

A name an earlier release used for a type that has been renamed still imports, as a deprecated
alias of the new one. Pylance strikes it through; Pyright reports it with `reportDeprecated`, and
mypy with `--enable-error-code deprecated`.

## Sets of values

Where a field takes one of a fixed set, the set is a named `Literal`:

```python
from clockster.models import UsersRole, UsersStatus

clockster.users.upsert({"users": [{
    "external_id": "HR-1",
    "first_name": "Aisulu",
    "role": "employee",     # a checker reads this against UsersRole
    "location_id": 3,
}]})

clockster.users.list(status="active", include=["location"])
```

A checker completes the value and refuses a typo, and nothing has to be unwrapped to send one — the
values *are* the type. `get_args(UsersRole)` answers them all where a check against a file or a
dropdown wants them.

Every set but one is on something you send, and none of those is in an answer. That is deliberate
on the API's part: a `status` we start answering with next year reaches your code as the string it
is, where a closed type would have refused it. So write against the set and read whatever arrives.

The one is webhook events, which the API adds in minor releases. A field carrying an event name,
sent or answered, is `WebhooksEvent | str`: the known names complete, and one added later reads,
type-checks and goes back unchanged.

```python
clockster.webhooks.create({
    "url": "https://example.com/clockster",
    "events": ["task.completed", "user.created"],  # completed against WebhooksEvent
    "active": True,
})
```

## Async

`AsyncClockster` mirrors the whole surface.

```python
from clockster import AsyncClockster, paginate_async

async with AsyncClockster(token=os.environ["CLOCKSTER_TOKEN"]) as clockster:
    timesheets = await clockster.timesheets.list(date_from="2026-08-01", date_to="2026-08-31")

    async for user in paginate_async(clockster.users.list, per_page=100):
        print(user["id"])
```

## Webhooks

`verify_webhook` takes the body as received and answers the event, so the only path to the event
runs through the check.

```python
from clockster import WebhookVerificationError, verify_webhook


@app.post("/clockster")
async def receive(request: Request) -> Response:
    try:
        event = verify_webhook(
            body=await request.body(),
            signature=request.headers.get("X-Clockster-Signature"),
            timestamp=request.headers.get("X-Clockster-Timestamp"),
            secret=os.environ["CLOCKSTER_WEBHOOK_SECRET"],
        )
    except WebhookVerificationError:
        return Response(status_code=400)

    queue.put(event)

    return Response(status_code=202)
```

- Pass the **raw bytes**. Re-serialising a parsed object does not reproduce what was signed.
- Answer **2xx quickly** and do the work afterwards; a timeout is retried.
- Deduplicate on **`id`**. The same event may arrive twice.

Deliveries older than five minutes are refused as replays; `tolerance_seconds` changes that.

`event["event"]` names the event, one of `WebhooksEvent` or one added since. Keep a default branch
for an event this version does not know yet:

```python
match event["event"]:
    case "task.completed":
        close_ticket(event["data"])
    case _:
        pass
```

## Compatibility

From 1.0.0 this package follows semantic versioning.

- Within 1.x nothing you call or name is removed, and no type narrows. A type renamed in a later 1.x
  keeps its old name as a deprecated alias until 2.0.
- New operations, fields, parameters, enum values and webhook events arrive in minor releases. Code
  that switches on an enum value or an event name keeps a default branch: the API adds values
  without a new major.
- Raising the minimum Python version (now 3.10) ships in a minor release and is announced in the
  changelog.
- Requests are not retried unless you turn retries on.
- A webhook's `data` stays the object the API sends. Typed data, when it comes, arrives beside it
  without a break.
- The API itself changes on the server: those changes reach you whether or not you update, and each
  release's «Changed in the API» lists them.

This package targets Company API v3; a new API version is a major release here, not a second
package.

## Examples

Two integrations of the shape most of them have, in [examples](examples): `roster_sync.py` writes a
roster in from a CSV and dismisses whoever is no longer in it, `timesheet_export.py` reads a month
out as CSV. Both are single files that use the package as published.

## Development

`src/clockster/_generated` is produced from `openapi/company-v3.json` and committed, so an API
change appears in review as the lines of the client it moves.

```bash
make spec        # refresh the specification from the deployed API
make generate    # regenerate the client from it
make check       # ruff, mypy and the tests
```

CI checks that the committed client is what the committed specification produces, and that every
operation is reachable on it. Drift against the deployed API is checked nightly.

A type whose name changes keeps its old one: add the pair to `RENAMED` in `scripts/generate.py`,
which writes the old name as a deprecated alias of the new.

## Licence

MIT. See [LICENSE](LICENSE).
