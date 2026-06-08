from sqlite3 import Connection

from flask import current_app

from api.db.globals import get_db


def insert_csv(db: Connection, filepath: str, expected_header: str, sql: str):
    with current_app.open_resource(filepath, "rb") as f:
        lines = (line.decode("utf8").rstrip() for line in f)
        header = next(lines)
        if header != expected_header:
            raise Exception(f'Unexpected CSV Header: \n"{header}"')
        _ = db.executemany(sql, (line.split(",") for line in lines))


def seed_db():
    db = get_db()

    DETAILS_EXPECTED_HEADER = "patient_id,first_name,last_name,gender,street_address,city,state,zip_code,phone"
    insert_csv(
        db,
        "data/fake_patient_details.csv",
        DETAILS_EXPECTED_HEADER,
        "INSERT INTO details (patient_id, first_name, last_name, gender, street_address, city, state, zip_code, phone) VALUES (?,?,?,?,?,?,?,?,?)",
    )

    DIAGNOSIS_EXPECTED_HEADER = "patient_id,diagnosis"
    insert_csv(
        db,
        "data/fake_patient_diagnosis.csv",
        DIAGNOSIS_EXPECTED_HEADER,
        "INSERT INTO diagnosis (patient_id, diagnosis) VALUES (?,?)",
    )

    GENES_EXPECTED_HEADER = "patient_id,gene"
    insert_csv(
        db,
        "data/fake_patient_genes.csv",
        GENES_EXPECTED_HEADER,
        "INSERT INTO gene (patient_id, gene) VALUES (?,?)",
    )
    db.commit()
