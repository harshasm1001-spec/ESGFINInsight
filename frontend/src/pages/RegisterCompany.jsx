import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import api from '../api';
import { Building2, ArrowLeft } from 'lucide-react';

export default function RegisterCompany() {
  const [formData, setFormData] = useState({
    company_name: '',
    company_code: '',
    industry: '',
    admin_full_name: '',
    admin_email: '',
    admin_password: ''
  });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/auth/company/register', formData);
      setSuccess(true);
      setTimeout(() => navigate('/login'), 3000);
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed');
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 flex flex-col p-4 transition-colors">
      <div className="p-4">
        <Link to="/login" className="flex items-center gap-2 text-slate-500 dark:text-slate-400 hover:text-emerald-600 dark:hover:text-emerald-400 transition-colors w-fit font-medium">
          <ArrowLeft className="w-4 h-4" /> Back to Login
        </Link>
      </div>
      
      <div className="flex-1 flex items-center justify-center">
        <div className="max-w-2xl w-full bg-white dark:bg-slate-900 rounded-3xl shadow-2xl border border-slate-200 dark:border-slate-800 p-8 space-y-6 relative">
        <Link to="/" className="absolute top-6 left-6 text-slate-400 hover:text-emerald-500 transition-colors flex items-center gap-1 text-sm font-medium">
          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
          </svg>
          Back
        </Link>
        <div className="flex flex-col items-center pt-4">
          <div className="bg-emerald-500/10 p-3 rounded-2xl mb-4">
            <Building2 className="w-8 h-8 text-emerald-500 dark:text-emerald-400" />
          </div>
            <div>
              <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Register Company</h1>
              <p className="text-slate-500 dark:text-slate-400 text-sm mt-1">Join the ESGFIN Insight platform</p>
            </div>
          </div>
          
          {error && <div className="bg-red-50 dark:bg-red-500/10 border border-red-200 dark:border-red-500/50 text-red-600 dark:text-red-400 p-3 rounded-lg mb-6">{error}</div>}
          {success && <div className="bg-emerald-50 dark:bg-emerald-500/10 border border-emerald-200 dark:border-emerald-500/50 text-emerald-600 dark:text-emerald-400 p-3 rounded-lg mb-6">Registration successful! Redirecting to login...</div>}

          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-4">
                <h2 className="text-sm font-semibold text-emerald-600 dark:text-emerald-400 uppercase tracking-wider">Company Details</h2>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Company Name</label>
                  <input 
                    type="text" required
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, company_name: e.target.value})}
                  />
                </div>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Company Code</label>
                  <input 
                    type="text" required placeholder="e.g. ACME001"
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, company_code: e.target.value})}
                  />
                </div>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Industry</label>
                  <input 
                    type="text" required
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, industry: e.target.value})}
                  />
                </div>
              </div>
              
              <div className="space-y-4">
                <h2 className="text-sm font-semibold text-blue-600 dark:text-blue-400 uppercase tracking-wider">Admin User Details</h2>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Admin Full Name</label>
                  <input 
                    type="text" required
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, admin_full_name: e.target.value})}
                  />
                </div>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Admin Email</label>
                  <input 
                    type="email" required
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, admin_email: e.target.value})}
                  />
                </div>
                
                <div className="space-y-1">
                  <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Password</label>
                  <input 
                    type="password" required
                    className="w-full bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 outline-none transition-colors"
                    onChange={(e) => setFormData({...formData, admin_password: e.target.value})}
                  />
                </div>
              </div>
            </div>
            
            <div className="pt-4 border-t border-slate-200 dark:border-slate-800 transition-colors">
              <button 
                type="submit" 
                className="w-full md:w-auto px-8 bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 text-white font-medium py-2.5 rounded-lg transition-colors ml-auto block"
                disabled={success}
              >
                Submit Registration
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}
