from flask.testing import FlaskClient


def test_patient_list(client: FlaskClient):
    response = client.get("/patient/")
    assert response.status_code == 200
    assert response.is_json == True
    res = response.json
    assert type(res) == list
    for item in res:
        assert type(item) == dict
        assert item.keys() == set(
            (
                "patient_id",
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
