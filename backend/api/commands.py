
import click
from flask import Flask, current_app

from .database import db, seed_db


@click.command("init-db")
def init_db_command():
    """Clear the existing data and create new tables."""
    db.drop_all()
    db.create_all()
    click.echo("Initialized the database.")


@click.command("seed-db")
def seed_db_command():
    """Clear the existing data and create new tables."""
    seed_db(current_app)
    click.echo("Seeded the database.")


def register_commands(app: Flask):
    app.cli.add_command(init_db_command)
    app.cli.add_command(seed_db_command)
