import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Landing from './pages/Landing';
import Login from './pages/Login';
import RegisterCompany from './pages/RegisterCompany';
import PublicRegister from './pages/PublicRegister';
import DashboardLayout from './layouts/DashboardLayout';
import ReportCenter from './pages/shared/ReportCenter';

// Admin
import AdminDashboard from './pages/admin/AdminDashboard';
import CompanyManagement from './pages/admin/CompanyManagement';
import DocumentManagement from './pages/admin/DocumentManagement';
import UploadDocument from './pages/admin/UploadDocument';
import ProcessingQueue from './pages/admin/ProcessingQueue';

// Analyst
import AnalystDashboard from './pages/analyst/AnalystDashboard';
import ESGReview from './pages/analyst/ESGReview';
import FinancialReview from './pages/analyst/FinancialReview';
import IntegratedReview from './pages/analyst/IntegratedReview';

// Viewer
import ViewerDashboard from './pages/viewer/ViewerDashboard';
import CompanyRanking from './pages/viewer/CompanyRanking';

// Company Admin
import AdminManagement from './pages/company/AdminManagement';
import AnalystManagement from './pages/company/AnalystManagement';

function PrivateRoute({ children }) {
  const token = localStorage.getItem('token');
  return token ? children : <Navigate to="/login" />;
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<RegisterCompany />} />
        <Route path="/public-register" element={<PublicRegister />} />
        
        {/* Protected Dashboard Layout */}
        <Route element={<PrivateRoute><DashboardLayout /></PrivateRoute>}>
          {/* Super Admin Routes */}
          <Route path="/admin" element={<AdminDashboard />} />
          <Route path="/admin/companies" element={<CompanyManagement />} />
          <Route path="/admin/documents" element={<DocumentManagement />} />
          <Route path="/admin/upload" element={<UploadDocument />} />
          <Route path="/admin/queue" element={<ProcessingQueue />} />
          <Route path="/admin/esg" element={<ESGReview />} />
          <Route path="/admin/financial" element={<FinancialReview />} />
          <Route path="/admin/integrated" element={<IntegratedReview />} />
          <Route path="/admin/reports" element={<ReportCenter />} />
          <Route path="/admin/settings" element={<div className="p-8"><h1 className="text-2xl font-bold">Settings</h1><p className="mt-4">Under Construction</p></div>} />
          
          {/* Analyst Routes */}
          <Route path="/analyst" element={<AnalystDashboard />} />
          <Route path="/analyst/esg" element={<ESGReview />} />
          <Route path="/analyst/financial" element={<FinancialReview />} />
          <Route path="/analyst/integrated" element={<IntegratedReview />} />
          <Route path="/analyst/reports" element={<ReportCenter />} />
          
          {/* Viewer Routes */}
          <Route path="/viewer" element={<ViewerDashboard />} />
          <Route path="/viewer/ranking" element={<CompanyRanking />} />
          <Route path="/viewer/compare" element={<div className="p-8"><h1 className="text-2xl font-bold">Compare Companies</h1><p className="mt-4">Under Construction</p></div>} />
          <Route path="/viewer/reports" element={<ReportCenter />} />
          
          {/* Company Admin Routes */}
          <Route path="/company" element={<div className="p-8"><h1 className="text-2xl font-bold">Company Dashboard</h1><p className="mt-4">Under Construction</p></div>} />
          <Route path="/company/documents" element={<div className="p-8"><h1 className="text-2xl font-bold">My Documents</h1><p className="mt-4">Under Construction</p></div>} />
          <Route path="/company/assessments" element={<div className="p-8"><h1 className="text-2xl font-bold">My Assessments</h1><p className="mt-4">Under Construction</p></div>} />
          <Route path="/company/admins" element={<AdminManagement />} />
          <Route path="/company/analysts" element={<AnalystManagement />} />
        </Route>

        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
