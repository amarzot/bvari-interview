import { createBrowserRouter } from "react-router";
import { Layout } from "./Layout";
import { PatientsPage, patientsLoader } from "./Patients";
import { ErrorBoundary } from "./Error";
import { PatientPage, patientLoader } from "./Patient";

export const router = createBrowserRouter([
    {
        Component: Layout,
        children: [{
            ErrorBoundary: ErrorBoundary,
            children: [
                {
                    index: true,
                    Component: PatientsPage,
                    hydrateFallbackElement: <h1>Loading...</h1>,
                    loader: patientsLoader,
                },
                {
                    path: ":patientId",
                    Component: PatientPage,
                    loader: patientLoader,
                    ErrorBoundary: ErrorBoundary,
                },
            ],
        }]
    }
]);
