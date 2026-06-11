import os
import tempfile

from flask import Flask
from flask_migrate import upgrade
import pytest
from api import create_app
import api
from api.database import seed_db


@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()

    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///" + db_path,
        }
    )

    with app.app_context():
        upgrade()
        seed_db(app)

    yield app

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def db(app: Flask):
    _ = app
    with app.app_context():
        yield api.db


@pytest.fixture
def client(app: Flask):
    return app.test_client()


@pytest.fixture
def runner(app: Flask):
    return app.test_cli_runner()
