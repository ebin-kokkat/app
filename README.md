# Time by time zone

A small Flask web app that shows the current time in a time zone.

| Address | What it returns |
| --- | --- |
| `/?tz=Europe/London` | A page with the time and a box to enter another zone |
| `/api/time?tz=Europe/London` | The same data as JSON |
| `/health` | Health check |

`tz` takes `IST` (read as India) or an [IANA name](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)
such as `Asia/Tokyo`, in any letter case. An unknown zone returns an error with status 400.

## Known defect

With no `tz`, the app should use IST but returns UTC. The defect is deliberate, so
the test suite has something real to catch. `test_missing_timezone_defaults_to_ist`
fails in both the unit and the functional tests until it is fixed. To fix it, return
`DEFAULT_TIMEZONE` instead of `"UTC"` in `resolve_timezone` in `app/clock.py`.

## Run it

Windows (PowerShell), served by waitress:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m app.serve
```

Linux and macOS, served by gunicorn:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m app.serve
```

Then open http://localhost:8000. Set `HOST` or `PORT` to use another address.

## Test it

Use the same virtual environment's Python:

```
python -m pytest tests/unit
python -m pytest tests/functional
```

The functional tests start the app themselves on a free port.
