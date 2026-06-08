import sqlite3
from typing import Any

from flask import current_app, g


def _dict_factory(cursor: sqlite3.Cursor, row: Any):
    fields = [column[0] for column in cursor.description]
    return {key: value for key, value in zip(fields, row)}


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"],
            # Used to auto convert returned values
            # detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = _dict_factory

    return g.db


def close_db(e: BaseException | None = None):
    db: sqlite3.Connection | None = g.pop("db", None)

    if db is not None:
        db.close()
