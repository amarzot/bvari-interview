import { isArray, isString, isObj, ValidationError, Validates } from "./validate";


export const isNullableString = (o: unknown) => o === null || isString(o);

export const isPatient = isObj({
    id: isString,
    first_name: isString,
    last_name: isString,
    gender: isString,
    phone: isString,
    street_address: isString,
    city: isString,
    state: isString,
    zip_code: isString,
    genes: isArray(isString),
    diagnoses: isArray(
        isObj({
            diagnosis: isString,
            stage: isNullableString,
        })
    ),
});

export type Patient = Validates<typeof isPatient>;

export const readPatient = (o: unknown) => {
    if (!isPatient(o))
        throw ValidationError.from_object("Patient", o);
    return o;
}
