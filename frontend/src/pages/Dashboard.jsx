import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';
import { LogOut, LayoutDashboard, FileText, BarChart3, Upload, CheckCircle2, AlertCircle, Leaf } from 'lucide-react';

export default function Dashboard() {
  const [user, setUser] = useState(null);
  const [documents, setDocuments] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchData = async () => {
      try {
        const userRes = await api.get('/auth/me');
        setUser(userRes.data);
        
        if (userRes.data.company_id) {
          const docRes = await api.get('/documents');
          setDocuments(docRes.data);
        }
      } catch (err) {
        navigate('/login');
      }
    };
    fetchData();
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/login');
  };

  if (!user) return <div className="min-h-screen bg-slate-950 flex items-center justify-center text-emerald-400">Loading...</div>;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-300 font-sans">
      {/* Sidebar */}
      <aside className="fixed left-0 top-0 h-screen w-64 bg-slate-900 border-r border-slate-800 p-4 flex flex-col">
        <div className="flex items-center gap-3 px-2 py-4 mb-8">
          <div className="bg-emerald-500/20 p-2 rounded-lg">
            <BarChart3 className="w-6 h-6 text-emerald-400" />
          </div>
          <span className="text-xl font-bold text-white tracking-tight">ESGFIN Insight</span>
        </div>
        
        <nav className="flex-1 space-y-2">
          <button className="flex items-center gap-3 w-full px-4 py-2.5 bg-emerald-500/10 text-emerald-400 rounded-lg transition-colors">
            <LayoutDashboard className="w-5 h-5" />
            <span className="font-medium">Overview</span>
          </button>
          <button className="flex items-center gap-3 w-full px-4 py-2.5 hover:bg-slate-800 text-slate-400 hover:text-slate-200 rounded-lg transition-colors">
            <FileText className="w-5 h-5" />
            <span className="font-medium">Documents</span>
          </button>
        </nav>
        
        <div className="mt-auto border-t border-slate-800 pt-4">
          <div className="px-4 py-3 flex items-center gap-3 mb-2">
            <div className="w-8 h-8 rounded-full bg-slate-800 flex items-center justify-center text-sm font-bold text-slate-300">
              {user.full_name.charAt(0)}
            </div>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-white truncate">{user.full_name}</p>
              <p className="text-xs text-slate-500 truncate">{user.role}</p>
            </div>
          </div>
          <button 
            onClick={handleLogout}
            className="flex items-center gap-3 w-full px-4 py-2.5 hover:bg-red-500/10 text-slate-400 hover:text-red-400 rounded-lg transition-colors"
          >
            <LogOut className="w-5 h-5" />
            <span className="font-medium">Logout</span>
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="pl-64">
        <div className="max-w-6xl mx-auto p-8">
          <header className="mb-8 flex justify-between items-end">
            <div>
              <h1 className="text-3xl font-bold text-white mb-2">Welcome back, {user.full_name}</h1>
              <p className="text-slate-400">Here's your ESG & Financial Assessment overview.</p>
            </div>
            <button className="bg-emerald-500 hover:bg-emerald-600 text-white px-4 py-2 rounded-lg font-medium flex items-center gap-2 transition-colors">
              <Upload className="w-4 h-4" />
              Upload Document
            </button>
          </header>

          {/* KPI Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 relative overflow-hidden group">
              <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                <Leaf className="w-24 h-24 text-emerald-400" />
              </div>
              <h3 className="text-slate-400 text-sm font-medium mb-1">ESG Score</h3>
              <p className="text-4xl font-bold text-white">85.1<span className="text-emerald-400 text-lg ml-1">/100</span></p>
              <div className="mt-4 flex items-center gap-2 text-sm text-emerald-400">
                <CheckCircle2 className="w-4 h-4" />
                <span>Excellent Performance</span>
              </div>
            </div>
            
            <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 relative overflow-hidden group">
              <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                <BarChart3 className="w-24 h-24 text-blue-400" />
              </div>
              <h3 className="text-slate-400 text-sm font-medium mb-1">Financial Score</h3>
              <p className="text-4xl font-bold text-white">90.0<span className="text-blue-400 text-lg ml-1">/100</span></p>
              <div className="mt-4 flex items-center gap-2 text-sm text-blue-400">
                <CheckCircle2 className="w-4 h-4" />
                <span>Strong Solvency</span>
              </div>
            </div>
            
            <div className="bg-gradient-to-br from-emerald-900/40 to-blue-900/40 border border-emerald-500/20 rounded-xl p-6 relative overflow-hidden">
              <h3 className="text-slate-300 text-sm font-medium mb-1">Integrated Score</h3>
              <p className="text-4xl font-bold text-white mb-2">87.5</p>
              <p className="text-sm text-slate-400 leading-relaxed">
                Excellent integrated performance. Leader in industry sustainability.
              </p>
            </div>
          </div>

          {/* Recent Documents Table */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden">
            <div className="px-6 py-4 border-b border-slate-800">
              <h2 className="text-lg font-semibold text-white">Recent Documents</h2>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse">
                <thead>
                  <tr className="bg-slate-800/50 text-slate-400 text-sm uppercase tracking-wider">
                    <th className="px-6 py-3 font-medium">Filename</th>
                    <th className="px-6 py-3 font-medium">Type</th>
                    <th className="px-6 py-3 font-medium">Year</th>
                    <th className="px-6 py-3 font-medium">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/50">
                  {documents.length > 0 ? documents.map((doc) => (
                    <tr key={doc.id} className="hover:bg-slate-800/20 transition-colors">
                      <td className="px-6 py-4 font-medium text-slate-300">{doc.original_filename}</td>
                      <td className="px-6 py-4 text-slate-400">{doc.document_type}</td>
                      <td className="px-6 py-4 text-slate-400">{doc.financial_year}</td>
                      <td className="px-6 py-4">
                        <span className={`px-3 py-1 rounded-full text-xs font-medium border ${
                          doc.processing_status === 'COMPLETED' ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/20' : 
                          doc.processing_status === 'FAILED' ? 'bg-red-500/10 text-red-400 border-red-500/20' : 
                          'bg-blue-500/10 text-blue-400 border-blue-500/20'
                        }`}>
                          {doc.processing_status}
                        </span>
                      </td>
                    </tr>
                  )) : (
                    <tr>
                      <td colSpan="4" className="px-6 py-8 text-center text-slate-500">
                        <AlertCircle className="w-8 h-8 mx-auto mb-2 opacity-50" />
                        No documents uploaded yet
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
