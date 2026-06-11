import { Suspense, use, useTransition, useCallback, SubmitEvent } from 'react';
import { Form, LoaderFunctionArgs, NavLink, useLoaderData, useSearchParams } from "react-router";

import { API } from "./api";
import { Patient } from "./lib/patient";


const COLUMNS = [
    "Patient ID",
    "First Name",
    "Last Name",
    "Gender",
    "Diagnoses",
    "Genes",
    "City",
    "State",
    "Street Address",
    "ZIP Code",
    "Phone",
] as const;


export const patientsLoader = async ({ request }: LoaderFunctionArgs) => {
    const sp = new URL(request.url).searchParams;
    return {
        patients: API.getPatients({
            first_name: sp.get("first_name"),
            last_name: sp.get("last_name"),
            state: sp.get("state"),
            diagnosis: sp.get("diagnosis"),
            gene: sp.get("gene"),
            stage: sp.get("stage"),
        })
    };
}

const renderPatientCell = (patient: Patient, column: (typeof COLUMNS)[number]) => {
    switch (column) {
        case "City":
            return patient.city
        case "Diagnoses":
            return (
                <div className="flex flex-col">
                    {!patient.diagnoses.length
                        ? "-"
                        : patient.diagnoses.map(
                            (diagnosis) => <div>{diagnosis.diagnosis}{diagnosis.stage && `: ${diagnosis.stage}`}</div>
                        )
                    }
                </div>
            );
        case "First Name":
            return patient.first_name
        case "Gender":
            return patient.gender
        case "Genes":
            return (
                <div className="flex">
                    {patient.genes.length ? patient.genes.join(', ') : "-"}
                </div>
            );
        case "Last Name":
            return patient.last_name
        case "Patient ID":
            return (
                <NavLink to={`/${patient.id}`}
                    className="link link-primary"
                >
                    {patient.id}
                </NavLink>
            );
        case "Phone":
            return patient.phone
        case "State":
            return patient.state
        case "Street Address":
            return patient.street_address
        case "ZIP Code":
            return patient.zip_code
    }
}

const PatientsFilters = () => {
    const [searchParams, setSearchParams] = useSearchParams();
    const [isPending, startTransition] = useTransition();

    const submit = useCallback((e: SubmitEvent<HTMLFormElement>) => {
        startTransition(() =>
            setSearchParams(
                new URLSearchParams(new FormData(e.target))
            ))
    }, [setSearchParams, startTransition]);

    return (
        <Form
            action="/" method="GET"
            onSubmit={submit}
            className="w-full"
        >
            <fieldset className="flex fieldset bg-base-200 border-base-300 rounded-box border p-4">
                <legend className="fieldset-legend">Search</legend>
                <input
                    placeholder="First Name"
                    name="first_name"
                    className="input"
                    defaultValue={searchParams.get("first_name") || undefined}
                />
                <input
                    placeholder="Last Name"
                    name="last_name"
                    className="input"
                    defaultValue={searchParams.get("last_name") || undefined}
                />
                <input
                    placeholder="State"
                    name="state"
                    className="input"
                    defaultValue={searchParams.get("state") || undefined}
                />
                <input
                    placeholder="Diagnosis"
                    name="diagnosis"
                    className="input"
                    defaultValue={searchParams.get("diagnosis") || undefined}
                />
                <input
                    placeholder="Stage"
                    name="stage"
                    className="input"
                    defaultValue={searchParams.get("stage") || undefined}
                />
                <input
                    placeholder="Gene"
                    name="gene"
                    className="input"
                    defaultValue={searchParams.get("gene") || undefined}
                />
                {isPending ?
                    <button type="button" className="btn btn-primary">
                        <span className="loading loading-spinner"></span>
                    </button>
                    : <input type="submit" className="btn btn-primary" value="Search" />
                }
            </fieldset>
        </Form>
    );
}
type PatientsTableBodyProps = { patientsP: Promise<Patient[]> };
const PatientsTableBody = ({ patientsP }: PatientsTableBodyProps) => {
    const patients = use(patientsP)

    return (
        <tbody>
            {patients.length === 0 ?
                <tr>
                    <td colSpan={COLUMNS.length} className="text-center">
                        <div className="m-5 text-lg">No Patients</div>
                    </td>
                </tr>
                :
                patients.map(patient =>
                    <tr key={patient.id}>
                        {COLUMNS.map(column =>
                            <td key={column}>
                                {renderPatientCell(patient, column)}
                            </td>
                        )}
                    </tr>
                )}
        </tbody>
    )
}

const TableLoading = () => {
    return (
        <tbody>
            <tr>
                <td colSpan={COLUMNS.length} className="text-center">
                    <span className="loading loading-ring loading-xl"></span>
                </td>
            </tr>
        </tbody>
    );
}

const PatientsTable = () => {
    const { patients } = useLoaderData<typeof patientsLoader>();
    return (
        <table className="table m-auto table-pin-rows">
            <thead>
                <tr>{COLUMNS.map(key => <th key={key}>{key}</th>)}</tr>
            </thead>
            <Suspense fallback={<TableLoading />}>
                <PatientsTableBody patientsP={patients} />
            </Suspense>
        </table>
    );
}


export const PatientsPage = () => {
    return (
        <div className="h-full flex flex-col">
            <PatientsFilters />
            <div className="overflow-y-auto min-h-52">
                <PatientsTable />
            </div>
        </div>
    )
}
