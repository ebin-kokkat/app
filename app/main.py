"""Web app that shows the current time in a time zone."""

from flask import Flask, jsonify, render_template, request

from app.clock import UnknownTimezone, current_time


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def page():
        name = request.args.get("tz", "")
        try:
            return render_template("index.html", name=name, result=current_time(name))
        except UnknownTimezone as exc:
            return render_template("index.html", name=name, error=str(exc)), 400

    @app.get("/api/time")
    def api_time():
        try:
            return jsonify(current_time(request.args.get("tz")))
        except UnknownTimezone as exc:
            return jsonify(error=str(exc)), 400

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app
