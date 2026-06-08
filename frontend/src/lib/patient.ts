import { isArrayOf, isString, isValid, Schema, ValidationError } from "./validate";

export interface Patient {
    patient_id: string
    first_name: string
    last_name: string
    gender: string
    phone: string
    street_address: string
    city: string
    state: string
    zip_code: string
    genes: string[]
    diagnoses: string[]
};

const PatientSchema: Schema<Patient> = {
    patient_id: isString,
    first_name: isString,
    last_name: isString,
    gender: isString,
    phone: isString,
    street_address: isString,
    city: isString,
    state: isString,
    zip_code: isString,
    genes: isArrayOf(isString),
    diagnoses: isArrayOf(isString),
}

export const isPatient = isValid(PatientSchema)
export const readPatient = (o: unknown) => {
    if (!isPatient(o))
        throw new ValidationError("Invalid Patient");
    return o;
}
