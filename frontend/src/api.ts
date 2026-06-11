import { isPatient, Patient, readPatient } from "./lib/patient";
import { isArray, ValidationError } from "./lib/validate";

type EndpointOptions = {
    fetchOptions: RequestInit;
};

type GetPatientArgs = {
    first_name?: string | null,
    last_name?: string | null,
    state?: string | null,
    diagnosis?: string | null,
    gene?: string | null,
    stage?: string | null,
}

const toPatientParamsArray = (args: GetPatientArgs) => {
    const params: [string, string][] = []

    if (args.first_name)
        params.push(["first_name", args.first_name])

    if (args.last_name)
        params.push(["last_name", args.last_name])

    if (args.state)
        params.push(["state", args.state])

    if (args.diagnosis)
        params.push(["diagnosis", args.diagnosis])

    if (args.gene)
        params.push(["gene", args.gene])

    if (args.stage)
        params.push(["stage", args.stage])

    return params
}
const isPatientArray = isArray(isPatient);

export const readPatients = (o: unknown) => {
    if (!isPatientArray(o))
        throw ValidationError.from_object("Patient array", o);
    return o;
}

export const API = {
    async getPatients(args: GetPatientArgs, opts?: EndpointOptions) {
        const params = toPatientParamsArray(args);
        const qs = new URLSearchParams(params).toString()
        const res = await fetch("/api/patient/?" + qs, opts?.fetchOptions)
        const json = await res.json()
        return readPatients(json);
    },

    async getPatient(patientId: Patient["id"], opts?: EndpointOptions) {
        const res = await fetch(`/api/patient/${patientId}/`, opts?.fetchOptions)
        if (res.status === 404)
            return null;
        const json = await res.json()
        return readPatient(json)
    }
}
