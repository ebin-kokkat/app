"""Start the app on waitress (Windows) or gunicorn (everywhere else).

Usage: python -m app.serve
HOST and PORT set the address (default 127.0.0.1:8000).
"""

import os
import sys


def main():
    host = os.environ.get("HOST", "127.0.0.1")
    port = os.environ.get("PORT", "8000")
    print(f"Open http://{host}:{port}", flush=True)
    if sys.platform == "win32":
        # gunicorn does not run on Windows.
        from waitress import serve

        from app.main import create_app

        serve(create_app(), host=host, port=int(port))
    else:
        # Replace this process so gunicorn receives stop signals directly.
        os.execv(sys.executable, [
            sys.executable, "-m", "gunicorn",
            "--bind", f"{host}:{port}", "app.main:create_app()",
        ])


if __name__ == "__main__":
    main()
