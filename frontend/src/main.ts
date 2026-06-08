import { createRoot } from 'react-dom/client';
import Root from "./Root";


const appRoot = document.createElement('div')
document.body.replaceChildren(appRoot)

createRoot(appRoot).render(Root);
