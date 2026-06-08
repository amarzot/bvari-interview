from dataclasses import dataclass
import json
from flask import (
    Blueprint,
    request,
    abort,
)
from werkzeug.datastructures import MultiDict

from api.db import get_db

bp = Blueprint("patient", __name__, url_prefix="/patient")

PATIENT_INDEX_SQL = """
SELECT 
    details.patient_id, first_name, last_name, gender, street_address, city, state,
    zip_code, phone, json_group_array(gene) genes, json_group_array(diagnosis) diagnoses
FROM details
JOIN gene ON gene.patient_id = details.patient_id
JOIN diagnosis ON diagnosis.patient_id = details.patient_id
GROUP BY details.id
"""


def bindings(num: int):
    return ",".join("?" * num)


def parse_db_patient(db_patient: dict[str, str]):
    db_patient["genes"] = json.loads(db_patient["genes"])
    db_patient["diagnoses"] = json.loads(db_patient["diagnoses"])
    return db_patient


@dataclass
class PatientIndexFilter:
    first_name: list[str]
    last_name: list[str]
    state: list[str]
    genes: list[str]
    diagnoses: list[str]

    @classmethod
    def from_args(cls, args: MultiDict[str, str]):
        def from_name(name: str) -> list[str]:
            arg = args.get(name)
            if not arg:
                return []
            return arg.split(" ")

        return cls(
            first_name=from_name("first_name"),
            last_name=from_name("last_name"),
            state=from_name("state"),
            diagnoses=from_name("diagnosis"),
            genes=from_name("gene"),
        )

    def to_sql(self):
        exprs: list[str] = []
        values: list[str] = []

        if self.first_name:
            expr = " OR ".join(
                ("(first_name LIKE ('%' || ? || '%'))",) * len(self.first_name)
            )
            exprs.append(f"({expr})")
            values.extend(self.first_name)

        if self.last_name:
            expr = " OR ".join(
                ("(last_name LIKE ('%' || ? || '%'))",) * len(self.last_name)
            )
            exprs.append(f"({expr})")
            values.extend(self.last_name)

        if self.state:
            exprs.append(f"(state IN ({bindings(len(self.state))}))")
            values.extend(self.state)

        if self.genes:
            expr = " OR ".join(
                (
                    f"(EXISTS (SELECT 1 FROM json_each(genes) WHERE value LIKE ('%' || ? || '%')))",
                )
                * len(self.genes)
            )
            exprs.append(f"({expr})")
            values.extend(self.genes)

        if self.diagnoses:
            expr = " OR ".join(
                (
                    f"(EXISTS (SELECT 1 FROM json_each(diagnoses) WHERE value LIKE ('%' || ? || '%')))",
                )
                * len(self.diagnoses)
            )
            exprs.append(f"({expr})")
            values.extend(self.diagnoses)

        if exprs:
            clause = f"WHERE {" AND ".join(exprs)}"
        else:
            clause = ""

        return clause, values


@bp.get("/")
def index():
    db = get_db()
    filter = PatientIndexFilter.from_args(request.args)
    where_clause, values = filter.to_sql()

    sql = f"""
    WITH patients AS ({PATIENT_INDEX_SQL})
    SELECT * from patients
    {where_clause}
    """

    patients = db.execute(sql, values).fetchall()
    return [parse_db_patient(p) for p in patients]


PATIENT_GET_SQL = f"""
WITH patients AS ({PATIENT_INDEX_SQL})
SELECT * from patients
WHERE patients.patient_id = ?
"""


@bp.get("/<patient_id>/")
def get(patient_id: str):
    db = get_db()
    patient = db.execute(PATIENT_GET_SQL, (patient_id,)).fetchone()
    if patient is None:
        abort(404, f"patient with patient_id {patient_id} does not exist")
    return parse_db_patient(patient)
