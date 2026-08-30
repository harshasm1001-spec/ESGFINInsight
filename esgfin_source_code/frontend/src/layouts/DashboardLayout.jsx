import { useEffect, useState } from 'react';
import { useNavigate, Outlet, Link, useLocation } from 'react-router-dom';
import api from '../api';
import ThemeToggle from '../components/ThemeToggle';
import { 
  LogOut, 
  LayoutDashboard, 
  Building2, 
  FileText, 
  Upload, 
  Settings, 
  BarChart3, 
  FileCheck, 
  PieChart, 
  Award,
  ListOrdered,
  Layers
} from 'lucide-react';

export default function DashboardLayout() {
  const [user, setUser] = useState(null);
  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    const fetchUser = async () => {
      try {
        const res = await api.get('/auth/me');
        setUser(res.data);
      } catch (err) {
        navigate('/login');
      }
    };
    fetchUser();
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/login');
  };

  if (!user) return <div className="min-h-screen bg-slate-50 dark:bg-slate-950 flex items-center justify-center text-emerald-900 dark:text-emerald-400">Loading...</div>;

  // Define sidebar links based on role
  let links = [];
  if (user.role === 'SUPER_ADMIN') {
    links = [
      { name: 'Dashboard', path: '/admin', icon: LayoutDashboard },
      { name: 'Companies', path: '/admin/companies', icon: Building2 },
      { name: 'Documents', path: '/admin/documents', icon: FileText },
      { name: 'Upload Documents', path: '/admin/upload', icon: Upload },
      { name: 'Processing Queue', path: '/admin/queue', icon: Layers },
      { name: 'ESG Assessment', path: '/admin/esg', icon: LeafIcon },
      { name: 'Financial Assessment', path: '/admin/financial', icon: BarChart3 },
      { name: 'Integrated Score', path: '/admin/integrated', icon: Award },
      { name: 'Reports', path: '/admin/reports', icon: FileCheck },
      { name: 'Settings', path: '/admin/settings', icon: Settings },
    ];
  } else if (user.role === 'ANALYST') {
    links = [
      { name: 'Dashboard', path: '/analyst', icon: LayoutDashboard },
      { name: 'ESG Review', path: '/analyst/esg', icon: LeafIcon },
      { name: 'Financial Review', path: '/analyst/financial', icon: BarChart3 },
      { name: 'Integrated Review', path: '/analyst/integrated', icon: Award },
      { name: 'Reports', path: '/analyst/reports', icon: FileCheck },
    ];
  } else if (user.role === 'VIEWER') {
    links = [
      { name: 'Dashboard', path: '/viewer', icon: LayoutDashboard },
      { name: 'Ranking', path: '/viewer/ranking', icon: ListOrdered },
      { name: 'Compare Companies', path: '/viewer/compare', icon: PieChart },
      { name: 'Reports', path: '/viewer/reports', icon: FileCheck },
    ];
  } else if (user.role === 'COMPANY_CEO') {
    links = [
      { name: 'Dashboard', path: '/company', icon: LayoutDashboard },
      { name: 'My Documents', path: '/company/documents', icon: FileText },
      { name: 'My Assessments', path: '/company/assessments', icon: Award },
      { name: 'Admin Management', path: '/company/admins', icon: Settings },
      { name: 'Analyst Management', path: '/company/analysts', icon: Settings },
    ];
  } else if (user.role === 'COMPANY_ADMIN') {
    links = [
      { name: 'Dashboard', path: '/company', icon: LayoutDashboard },
      { name: 'My Documents', path: '/company/documents', icon: FileText },
      { name: 'My Assessments', path: '/company/assessments', icon: Award },
      { name: 'Analyst Management', path: '/company/analysts', icon: Settings },
    ];
  }

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100 font-sans flex selection:bg-emerald-500/30">
      
      {/* Sidebar */}
      <aside className="w-72 bg-white dark:bg-slate-900/80 dark:backdrop-blur-xl border-r border-slate-200 dark:border-white/5 flex flex-col fixed h-screen overflow-y-auto shadow-2xl z-50">
        <div className="px-6 py-8 border-b border-slate-200 dark:border-white/5 mb-6 flex flex-col items-center text-center">
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-emerald-400 to-emerald-600 flex items-center justify-center shadow-lg shadow-emerald-500/20 mb-4">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className="text-white">
              <path d="M11 20A7 7 0 0 1 14 6c2.5 0 5 2.5 5 2.5s-2.5 5-2.5 5a7 7 0 0 1-7 7z"/>
              <path d="M11 20c-3.9 0-7-3.1-7-7 0-2.5 1.4-4.8 3.5-6"/>
              <path d="M14 6v4"/>
              <path d="M14 6h-4"/>
            </svg>
          </div>
          <h1 className="text-2xl font-black text-slate-900 dark:text-white tracking-tight">
            ESGFIN<span className="text-emerald-500 dark:text-emerald-400 font-light">Insight</span>
          </h1>
          <span className="inline-block mt-3 px-3 py-1 bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 text-xs font-bold rounded-full uppercase tracking-widest">
            {user.role.replace('_', ' ')}
          </span>
        </div>
        
        <nav className="flex-1 px-4 space-y-2">
          {links.map((link) => {
            const Icon = link.icon;
            const isActive = location.pathname === link.path || (location.pathname.startsWith(link.path) && link.path !== '/admin' && link.path !== '/analyst' && link.path !== '/viewer' && link.path !== '/company');
            
            return (
              <Link 
                key={link.path} 
                to={link.path}
                className={`flex items-center gap-4 px-4 py-3.5 rounded-xl transition-all font-medium ${
                  isActive 
                    ? 'bg-emerald-50 dark:bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-500/20 shadow-sm' 
                    : 'text-slate-600 dark:text-slate-400 hover:bg-slate-50 dark:hover:bg-slate-800/50 hover:text-slate-900 dark:hover:text-slate-200 border border-transparent'
                }`}
              >
                <Icon className={`w-5 h-5 ${isActive ? 'text-emerald-600 dark:text-emerald-400' : 'text-slate-400 dark:text-slate-500'}`} />
                <span className="text-sm">{link.name}</span>
              </Link>
            )
          })}
        </nav>
        
        <div className="px-4">
          <ThemeToggle />
        </div>
        
        <div className="p-4 mt-auto">
          <div className="bg-slate-50 dark:bg-slate-950/50 border border-slate-200 dark:border-white/5 rounded-2xl p-4 flex flex-col gap-4 shadow-sm">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-slate-200 to-slate-300 dark:from-slate-800 dark:to-slate-700 flex items-center justify-center text-sm font-bold text-slate-700 dark:text-slate-300 shadow-inner">
                {user.full_name.charAt(0).toUpperCase()}
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-bold text-slate-900 dark:text-white truncate">{user.full_name}</p>
                <p className="text-xs text-slate-500 dark:text-slate-400 truncate">{user.email}</p>
              </div>
            </div>
            <button 
              onClick={handleLogout}
              className="flex items-center justify-center gap-2 w-full py-2.5 bg-white dark:bg-slate-900 hover:bg-red-50 dark:hover:bg-red-500/10 text-slate-600 dark:text-slate-400 hover:text-red-600 dark:hover:text-red-400 border border-slate-200 dark:border-white/5 hover:border-red-200 dark:hover:border-red-500/30 rounded-xl transition-all text-sm font-bold"
            >
              <LogOut className="w-4 h-4" />
              Sign Out
            </button>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 ml-72 p-8 lg:p-12 min-h-screen relative">
        <Outlet context={{ user }} />
      </main>
    </div>
  );
}

function LeafIcon(props) {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}>
      <path d="M11 20A7 7 0 0 1 14 6c2.5 0 5 2.5 5 2.5s-2.5 5-2.5 5a7 7 0 0 1-7 7z"/>
      <path d="M11 20c-3.9 0-7-3.1-7-7 0-2.5 1.4-4.8 3.5-6"/>
      <path d="M14 6v4"/>
      <path d="M14 6h-4"/>
    </svg>
  )
}
