import { Link } from "react-router";

export const NotFound = () => {
    return (
        <div className="h-full flex justify-center items-center">
            <article className="prose max-w-fit">
                <h2>Patient Not Found</h2>
                <p>Head back to <Link to="/">the index</Link></p>
            </article>
        </div>
    )
}
