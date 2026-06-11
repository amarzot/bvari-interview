from flask.testing import FlaskClient
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import update

from api.models import Diagnosis, Patient


def test_patient_index(client: FlaskClient):
    response = client.get("/patient/")
    assert response.status_code == 200
    assert response.is_json == True
    patients = response.json
    assert type(patients) == list
    assert patients
    for patient in patients:
        assert type(patient) == dict
        assert patient.keys() == set(
            (
                "id",
                "first_name",
                "last_name",
                "gender",
                "street_address",
                "city",
                "state",
                "zip_code",
                "phone",
                "genes",
                "diagnoses",
            )
        )


def test_patient_index_search(db: SQLAlchemy, client: FlaskClient):
    db.session.execute(
        update(Diagnosis)
        .where(Diagnosis.patient_id == "74-145-1348")
        .values(stage="one")
    )
    response = client.get(
        "/patient/?first_name=e&last_name=e&state=c&diagnosis=l&gene=e&stage=one"
    )
    assert response.status_code == 200
    assert response.is_json == True
    patients = response.json
    assert type(patients) == list
    assert patients
    assert patients == [
        {
            "id": "74-145-1348",
            "first_name": "Kyle",
            "last_name": "Benbow",
            "state": "CA",
            "diagnoses": [
                {
                    "diagnosis": "colon",
                    "stage": "one",
                },
            ],
            "genes": [
                "DEF",
            ],
            "city": "Alhambra",
            "gender": "Male",
            "phone": "626-781-0366",
            "street_address": "0 Spenser Pass",
            "zip_code": "91841",
        },
    ]


def test_patient(client: FlaskClient):
    res = client.get("/patient/31-163-7942/")
    assert res.is_json
    patient = res.get_json()
    assert type(patient) == dict
    assert patient == {
        "id": "31-163-7942",
        "first_name": "Godwin",
        "last_name": "Beall",
        "gender": "Male",
        "street_address": "5127 Toban Crossing",
        "city": "Columbus",
        "state": "OH",
        "zip_code": "43268",
        "phone": "614-144-4650",
        "diagnoses": [{"diagnosis": "pancreas", "stage": None}],
        "genes": [],
    }
