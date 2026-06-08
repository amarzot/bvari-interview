import sqlite3

from flask import Flask
from flask.testing import FlaskCliRunner
import pytest
from api.db import get_db


def test_get_close_db(app: Flask):
    with app.app_context():
        db = get_db()
        assert db is get_db()

    with pytest.raises(sqlite3.ProgrammingError) as e:
        _ = db.execute("SELECT 1")

    assert "closed" in str(e.value)


def test_init_db_command(runner: FlaskCliRunner, monkeypatch: pytest.MonkeyPatch):
    class Recorder(object):
        called: bool = False

    def fake_init_db():
        Recorder.called = True

    monkeypatch.setattr("api.db.init_db", fake_init_db)
    result = runner.invoke(args=["init-db"])
    assert "Initialized" in result.output
    assert Recorder.called


def test_seed_db_command(runner: FlaskCliRunner, monkeypatch: pytest.MonkeyPatch):
    class Recorder(object):
        called: bool = False

    def fake_seed_db():
        Recorder.called = True

    monkeypatch.setattr("api.db.seed_db", fake_seed_db)
    result = runner.invoke(args=["seed-db"])
    assert "Seeded" in result.output
    assert Recorder.called
