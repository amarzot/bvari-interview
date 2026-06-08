import { Link, Outlet } from "react-router";


export const Layout = () => {
    return (
        <div className="h-dvh grid grid-rows-[5em_1fr]">
            <nav className="navbar">
                <div className="navbar-start items-baseline">
                    <h1 className="p-5 text-2xl">BVARI Fake Patients</h1>
                    <Link to="/" className="link link-hover">Home</Link>
                </div>
            </nav>
            <div className="overflow-y-auto min-h-0 m-1.5">
                <Outlet />
            </div>
        </div >
    );
}
