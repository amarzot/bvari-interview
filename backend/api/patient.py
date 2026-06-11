from typing import override
from dataclasses import dataclass, field

from flask import Blueprint, request
from marshmallow import Schema, ValidationError, post_load
from sqlalchemy import and_, or_, select, true, false
from marshmallow.fields import Field, List
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow_sqlalchemy.fields import Nested
from sqlalchemy.orm import selectinload

from api.database import db
from api.models import Diagnosis, Gene, Patient

bp = Blueprint("patient", __name__, url_prefix="/patient")


class DiagnosisSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Diagnosis


class PatientGeneField(Field):
    @override
    def _serialize(self, value, attr, obj, **k):
        if value is None:
            return ""
        return value.gene


class PatientSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Patient

    genes = List(PatientGeneField())
    diagnoses = Nested(DiagnosisSchema, many=True, exclude=("id",))


patient_schema = PatientSchema()
patients_schema = PatientSchema(many=True)


class SpaceDelimitedString(Field[list[str]]):
    @override
    def _deserialize(self, value, attr, data, **kwargs):
        try:
            return value.split(" ") if value else []
        except Exception as error:
            raise ValidationError("Value must be a string") from error


@dataclass
class PatientIndexParams:
    first_name: list[str] = field(default_factory=list)
    last_name: list[str] = field(default_factory=list)
    state: list[str] = field(default_factory=list)
    diagnosis: list[str] = field(default_factory=list)
    stage: list[str] = field(default_factory=list)
    gene: list[str] = field(default_factory=list)


class PatientIndexParamsSchema(Schema):
    first_name = SpaceDelimitedString()
    last_name = SpaceDelimitedString()
    state = SpaceDelimitedString()
    diagnosis = SpaceDelimitedString()
    stage = SpaceDelimitedString()
    gene = SpaceDelimitedString()

    @post_load
    def make_params(self, data, **_):
        return PatientIndexParams(**data)


patient_index_params_schema = PatientIndexParamsSchema()


@bp.get("/")
def index():
    params: PatientIndexParams = patient_index_params_schema.load(request.args)

    gene_condition = (
        Patient.genes.any(or_(false(), *(Gene.gene.contains(x) for x in params.gene)))
        if params.gene
        else true()
    )

    diagnosis_condition = (
        or_(*(f(x) for x in xs))
        for f, xs in (
            (Diagnosis.diagnosis.contains, params.diagnosis),
            (Diagnosis.stage.contains, params.stage),
        )
        if xs
    )

    patient_condition = (
        or_(*(f(x) for x in xs))
        for f, xs in (
            (Patient.first_name.contains, params.first_name),
            (Patient.last_name.contains, params.last_name),
            (Patient.state.contains, params.state),
        )
        if xs
    )

    filter = and_(
        *patient_condition,
        gene_condition,
        Patient.diagnoses.any(and_(true(), *diagnosis_condition))
    )

    query = (
        select(Patient)
        .options(selectinload(Patient.diagnoses), selectinload(Patient.genes))
        .filter(filter)
        .order_by(Patient.id)
    )
    patients = db.session.scalars(query).unique().all()
    return patients_schema.dump(patients)


@bp.get("/<id>/")
def get(id: str):
    patient = db.session.scalar(
        select(Patient)
        .options(selectinload(Patient.diagnoses), selectinload(Patient.genes))
        .filter_by(id=id)
    )
    if patient is None:
        return dict(error="no patient found"), 404
    return patient_schema.dump(patient)
