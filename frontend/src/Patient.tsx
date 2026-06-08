import { Suspense, use } from 'react';
import { data, LoaderFunctionArgs, useLoaderData } from "react-router";
import { API } from "./api";
import { Patient } from './lib/patient';
import { NotFound } from './NotFound';

export const patientLoader = ({ params, request }: LoaderFunctionArgs) => {
    const patientId = params.patientId
    if (!patientId)
        throw new Error("Patient page requires patientId in path");

    const patientP = API.getPatient(patientId, { fetchOptions: { signal: request.signal } })
    return { patientP };
}


type GenesListProps = { genes: string[] };
const GenesList = ({ genes }: GenesListProps) => {
    if (genes.length === 0)
        return "No genes"

    return (
        <ul>
            {genes.map((diagnosis, i) =>
                <li key={i}>{diagnosis}</li>
            )}
        </ul>
    );
}

type DiagnosesListProps = { diagnoses: string[] };
const DiagnosesList = ({ diagnoses }: DiagnosesListProps) => {
    if (diagnoses.length === 0)
        return "No Diagnoses"

    return (
        <ul>
            {diagnoses.map((diagnosis, i) =>
                <li key={i}>{diagnosis}</li>
            )}
        </ul>
    );
}

type PatientDetailsProps = { patientP: Promise<Patient | null> };
const PatientDetails = ({ patientP }: PatientDetailsProps) => {
    const patient = use(patientP);
    if (!patient)
        return <NotFound />;

    const {
        first_name,
        last_name,
        gender,
        patient_id,

        street_address,
        city,
        state,
        zip_code,
        phone,

        diagnoses,
        genes,
    } = patient;

    return (
        <div className="m-auto max-w-xl flex flex-col gap-1.5">
            <div className="flex items-center gap-1.5">
                <div className="avatar avatar-placeholder">
                    <div className="bg-neutral text-neutral-content w-24 rounded-full">
                        <span className="text-3xl">{first_name[0]}{last_name[0]}</span>
                    </div>
                </div>
                <div>
                    <div className="text-xl font-bold">{first_name} {last_name}</div>
                    <div>Gender: {gender}</div>
                    <div className="flex gap-1">ID:<div>{patient_id}</div></div>
                </div>
            </div>
            <article className="prose">
                <div className="divider"></div>
                <div className="flex justify-around">
                    <div>
                        <h4>Address:</h4>
                        <div>{street_address}</div>
                        <div>{city}, {state} {zip_code}</div>
                    </div>
                    <div>
                        <h4>Phone:</h4>
                        <a className="link" href={`tel:+${phone.replaceAll('-', '')}`}>{phone}</a>
                    </div>
                </div>
                <div className="divider"></div>

                <h3>Diagnoses</h3>
                <DiagnosesList diagnoses={diagnoses} />

                <h3>Genes</h3>
                <GenesList genes={genes} />
            </article>

        </div>
    )
}

export const PatientPageSkeleton = () => {
    return <div className="m-auto flex w-xl flex-col gap-4">
        <div className="flex items-center gap-4">
            <div className="skeleton h-24 w-24 shrink-0 rounded-full"></div>
            <div className="flex flex-col gap-4">
                <div className="skeleton h-4 w-28"></div>
                <div className="skeleton h-4 w-12"></div>
                <div className="skeleton h-4 w-20"></div>
            </div>
        </div>
        <div className="skeleton h-32 w-full"></div>
    </div>
}

export const PatientPage = () => {
    const { patientP } = useLoaderData<typeof patientLoader>();

    return (
        <Suspense fallback={<PatientPageSkeleton />}>
            <PatientDetails patientP={patientP} />
        </Suspense>
    )
}

