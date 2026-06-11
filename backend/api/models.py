from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from api.database import db


class Patient(db.Model):
    id: Mapped[str] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column()
    last_name: Mapped[str] = mapped_column()
    gender: Mapped[str] = mapped_column()
    street_address: Mapped[str] = mapped_column()
    city: Mapped[str] = mapped_column()
    state: Mapped[str] = mapped_column()
    zip_code: Mapped[str] = mapped_column()
    phone: Mapped[str] = mapped_column()

    genes: Mapped[list["Gene"]] = relationship(back_populates="patient")
    diagnoses: Mapped[list["Diagnosis"]] = relationship(back_populates="patient")


class Gene(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    patient_id: Mapped[str] = mapped_column(ForeignKey(Patient.id), unique=False)
    gene: Mapped[str] = mapped_column()

    patient: Mapped[Patient] = relationship(back_populates="genes")


class Diagnosis(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    patient_id: Mapped[str] = mapped_column(ForeignKey(Patient.id), unique=False)
    diagnosis: Mapped[str] = mapped_column()
    stage: Mapped[str|None] = mapped_column(nullable=True)

    patient: Mapped[Patient] = relationship(back_populates="diagnoses")
