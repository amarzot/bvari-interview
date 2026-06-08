import { StrictMode } from 'react'
import { RouterProvider } from "react-router";
import { router } from "./routes";

export default (
    <StrictMode>
        <RouterProvider router={router} />
    </StrictMode>
)
