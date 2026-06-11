import os

from flask import Flask

from typing import Any
from collections.abc import Mapping


def create_app(test_config: Mapping[str, Any] | None = None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    _ = app.config.from_mapping(
        SECRET_KEY="dev",
        SQLALCHEMY_DATABASE_URI="sqlite:///"
        + os.path.join(app.instance_path, "db.sqlite"),
        # SQLALCHEMY_ECHO=True,
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        _ = app.config.from_pyfile("config.py", silent=True)
    else:
        # load the test config if passed in
        _ = app.config.from_mapping(test_config)

    # ensure the instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    from .commands import register_commands

    register_commands(app)

    from .database import init_db

    init_db(app)

    from . import patient

    app.register_blueprint(patient.bp)

    return app
