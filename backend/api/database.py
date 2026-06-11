import subprocess

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from flask_migrate import Migrate, check


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
migrate = Migrate()


def init_db(app: Flask):
    db.init_app(app)
    migrate.init_app(app, db)

    from . import models  # pyright: ignore[reportUnusedImport]


def seed_db(app: Flask):
    check()
    with app.open_resource("seed.sql", "rb") as f:
        subprocess.check_call(["sqlite3", db.engine.url.database], stdin=f)
