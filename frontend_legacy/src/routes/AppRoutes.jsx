import { Routes, Route } from "react-router-dom";



// PUBLIC

import Landing from "../pages/Landing";

import Register from "../pages/Register";

import Login from "../pages/Login";




// DASHBOARDS

import AdminDashboard from "../pages/dashboards/AdminDashboard";

import AnalystDashboard from "../pages/dashboards/AnalystDashboard";

import CompanyDashboard from "../pages/dashboards/CompanyDashboard";

import ViewerDashboard from "../pages/dashboards/ViewerDashboard";




// ADMIN

import CompanyManagement from "../pages/admin/CompanyManagement";

import CompanyDetails from "../pages/admin/CompanyDetails";

import DocumentManagement from "../pages/admin/DocumentManagement";

import DocumentUpload from "../pages/admin/DocumentUpload";

import ProcessingQueue from "../pages/admin/ProcessingQueue";

import Reports from "../pages/admin/Reports";

import Settings from "../pages/admin/Settings";

import ESGStatus from "../pages/admin/ESGStatus";

import FinancialStatus from "../pages/admin/FinancialStatus";

import IntegratedScore from "../pages/admin/IntegratedScore";




// ANALYST

import ESGReview from "../pages/analyst/ESGReview";

import FinancialReview from "../pages/analyst/FinancialReview";

import IntegratedReview from "../pages/analyst/IntegratedReview";

import AnalystReports from "../pages/analyst/AnalystReports";




// COMPANY

import MyScores from "../pages/company/MyScores";

import ChangeRequest from "../pages/company/ChangeRequest";

import Recommendations from "../pages/company/Recommendations";

import CompanyReports from "../pages/company/CompanyReports";




// VIEWER

import Ranking from "../pages/viewer/Ranking";

import Compare from "../pages/viewer/Compare";

import ViewerReports from "../pages/viewer/ViewerReports";




// SECURITY

import ProtectedRoute from "./ProtectedRoute";







function AppRoutes(){


return(


<Routes>





{/* ======================
PUBLIC
====================== */}



<Route

path="/"

element={<Landing/>}

/>



<Route

path="/register"

element={<Register/>}

/>



<Route

path="/login"

element={<Login/>}

/>









{/* ======================
ADMIN
====================== */}



<Route

path="/admin"

element={

<ProtectedRoute role="Admin">

<AdminDashboard/>

</ProtectedRoute>

}

/>





<Route

path="/admin/companies"

element={

<ProtectedRoute role="Admin">

<CompanyManagement/>

</ProtectedRoute>

}

/>





<Route

path="/admin/companies/:id"

element={

<ProtectedRoute role="Admin">

<CompanyDetails/>

</ProtectedRoute>

}

/>





<Route

path="/admin/documents"

element={

<ProtectedRoute role="Admin">

<DocumentManagement/>

</ProtectedRoute>

}

/>





{/* Document Upload */}

<Route

path="/admin/documents/upload"

element={

<ProtectedRoute role="Admin">

<DocumentUpload/>

</ProtectedRoute>

}

/>





{/* Keeping old upload route also for compatibility */}

<Route

path="/admin/upload"

element={

<ProtectedRoute role="Admin">

<DocumentUpload/>

</ProtectedRoute>

}

/>





<Route

path="/admin/processing"

element={

<ProtectedRoute role="Admin">

<ProcessingQueue/>

</ProtectedRoute>

}

/>





<Route

path="/admin/esg"

element={

<ProtectedRoute role="Admin">

<ESGStatus/>

</ProtectedRoute>

}

/>





<Route

path="/admin/financial"

element={

<ProtectedRoute role="Admin">

<FinancialStatus/>

</ProtectedRoute>

}

/>





<Route

path="/admin/integrated"

element={

<ProtectedRoute role="Admin">

<IntegratedScore/>

</ProtectedRoute>

}

/>





<Route

path="/admin/reports"

element={

<ProtectedRoute role="Admin">

<Reports/>

</ProtectedRoute>

}

/>





<Route

path="/admin/settings"

element={

<ProtectedRoute role="Admin">

<Settings/>

</ProtectedRoute>

}

/>









{/* ======================
ANALYST
====================== */}



<Route

path="/analyst"

element={

<ProtectedRoute role="Analyst">

<AnalystDashboard/>

</ProtectedRoute>

}

/>





<Route

path="/analyst/esg"

element={

<ProtectedRoute role="Analyst">

<ESGReview/>

</ProtectedRoute>

}

/>





<Route

path="/analyst/financial"

element={

<ProtectedRoute role="Analyst">

<FinancialReview/>

</ProtectedRoute>

}

/>





<Route

path="/analyst/integrated"

element={

<ProtectedRoute role="Analyst">

<IntegratedReview/>

</ProtectedRoute>

}

/>





<Route

path="/analyst/reports"

element={

<ProtectedRoute role="Analyst">

<AnalystReports/>

</ProtectedRoute>

}

/>









{/* ======================
COMPANY
====================== */}



<Route

path="/company"

element={

<ProtectedRoute role="Company">

<CompanyDashboard/>

</ProtectedRoute>

}

/>





<Route

path="/company/scores"

element={

<ProtectedRoute role="Company">

<MyScores/>

</ProtectedRoute>

}

/>





<Route

path="/company/requests"

element={

<ProtectedRoute role="Company">

<ChangeRequest/>

</ProtectedRoute>

}

/>





<Route

path="/company/recommendations"

element={

<ProtectedRoute role="Company">

<Recommendations/>

</ProtectedRoute>

}

/>





<Route

path="/company/reports"

element={

<ProtectedRoute role="Company">

<CompanyReports/>

</ProtectedRoute>

}

/>









{/* ======================
VIEWER
====================== */}



<Route

path="/viewer"

element={

<ProtectedRoute role="Viewer">

<ViewerDashboard/>

</ProtectedRoute>

}

/>





<Route

path="/viewer/ranking"

element={

<ProtectedRoute role="Viewer">

<Ranking/>

</ProtectedRoute>

}

/>





<Route

path="/viewer/compare"

element={

<ProtectedRoute role="Viewer">

<Compare/>

</ProtectedRoute>

}

/>





<Route

path="/viewer/reports"

element={

<ProtectedRoute role="Viewer">

<ViewerReports/>

</ProtectedRoute>

}

/>







</Routes>


);


}



export default AppRoutes;