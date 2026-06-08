import { readArray } from "./lib/validate";
import { Patient, readPatient } from "./lib/patient";

type EndpointOptions = {
    fetchOptions: RequestInit;
};

type GetPatientArgs = {
    first_name?: string | null,
    last_name?: string | null,
    state?: string | null,
    diagnosis?: string | null,
    gene?: string | null,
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

    return params
}

export const API = {
    async getPatients(args: GetPatientArgs, opts?: EndpointOptions) {
        const params = toPatientParamsArray(args);
        const qs = new URLSearchParams(params).toString()
        const res = await fetch("/api/patient/?" + qs, opts?.fetchOptions)
        const json = await res.json()
        return readArray(json).map(readPatient)
    },

    async getPatient(patientId: Patient["patient_id"], opts?: EndpointOptions) {
        const res = await fetch(`/api/patient/${patientId}/`, opts?.fetchOptions)
        if (res.status === 404)
            return null;
        const json = await res.json()
        return readPatient(json)
    }
}
