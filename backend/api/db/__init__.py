import sqlite3
from typing import Any

from flask import current_app, g, Flask
import click

from .globals import *
from .data import seed_db


def init_db():
    db = get_db()

    with current_app.open_resource("schema.sql") as f:
        _ = db.executescript(f.read().decode("utf8"))


@click.command("init-db")
def init_db_command():
    """Create database if it doesn't exist."""
    init_db()
    click.echo("Initialized the database.")


@click.command("seed-db")
def seed_db_command():
    """Seed the database with the given data"""
    seed_db()
    click.echo("Seeded the database.")


def add_commands(app: Flask):
    app.cli.add_command(init_db_command)
    app.cli.add_command(seed_db_command)


def init_app(app: Flask):
    _ = app.teardown_appcontext(close_db)
    add_commands(app)
