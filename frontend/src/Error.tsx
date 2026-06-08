import { isRouteErrorResponse, useRouteError } from "react-router";

export const ErrorBoundary = () => {
    const error = useRouteError();
    if (isRouteErrorResponse(error)) {
        return (
            <article className="m-auto prose">
                <h1>Error {error.status}: {error.statusText}</h1>
                <p>{error.data}</p>
            </article>
        );
    }

    return (
        <article className="m-auto prose">
            <h1>Error</h1>
            <p>{error instanceof Error ? error.message : "Unknown Error"}</p>
        </article>
    );
}
