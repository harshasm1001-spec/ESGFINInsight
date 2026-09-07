import { useState, useEffect } from 'react';
import api from '../../api';

export default function IntegratedReview() {
  const [companies, setCompanies] = useState([]);
  const [selectedCompany, setSelectedCompany] = useState('');
  const [assessment, setAssessment] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchCompanies = async () => {
      try {
        const res = await api.get('/admin/companies');
        setCompanies(res.data);
      } catch (err) {
        console.error(err);
      }
    };
    fetchCompanies();
  }, []);

  const handleGenerateScore = async () => {
    if (!selectedCompany) return;
    setLoading(true);
    setError('');
    try {
      const res = await api.post(`/assessments/integrated/${selectedCompany}/2023-2024`);
      setAssessment(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate integrated score.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Integrated Review</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Analyst review of the ESGFIN assessment</p>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm mb-8 transition-colors">
        <label className="block text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">Select Company</label>
        <div className="flex gap-4 items-center">
          <select 
            value={selectedCompany}
            onChange={(e) => {
              setSelectedCompany(e.target.value);
              setAssessment(null);
              setError('');
            }}
            className="border border-slate-300 dark:border-slate-700 rounded-md p-2 w-64 bg-white dark:bg-slate-950 text-slate-900 dark:text-white focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
          >
            <option value="">Select Company</option>
            {companies.map(c => (
              <option key={c.id} value={c.id}>{c.company_name}</option>
            ))}
          </select>
          <button 
            onClick={handleGenerateScore}
            disabled={!selectedCompany || loading}
            className="bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 disabled:bg-slate-300 dark:disabled:bg-slate-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
          >
            {loading ? 'Generating...' : 'View Integrated Score'}
          </button>
        </div>
        {error && <p className="text-red-500 dark:text-red-400 text-sm mt-4 font-medium">{error}</p>}
      </div>

      {assessment && (
        <div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <div className="w-12 h-12 bg-emerald-100 dark:bg-emerald-900/30 text-emerald-600 dark:text-emerald-400 rounded-full flex items-center justify-center mx-auto mb-4 text-xl">🌱</div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">ESG Score</h3>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mb-1">{assessment.esg_score !== undefined ? assessment.esg_score.toFixed(2) : "N/A"}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">ESG Readiness</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <div className="w-12 h-12 bg-amber-100 dark:bg-amber-900/30 text-amber-600 dark:text-amber-400 rounded-full flex items-center justify-center mx-auto mb-4 text-xl">💰</div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Financial Score</h3>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mb-1">{assessment.financial_score !== undefined ? assessment.financial_score.toFixed(2) : "N/A"}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Financial Compliance</p>
            </div>
            
            <div className="bg-gradient-to-br from-emerald-50 to-emerald-100 dark:from-emerald-900/20 dark:to-emerald-800/20 border border-emerald-200 dark:border-emerald-800/50 rounded-xl p-6 text-center shadow-sm relative overflow-hidden transition-colors">
              <div className="absolute top-0 right-0 p-4 text-4xl opacity-10 dark:opacity-20">⭐</div>
              <h3 className="font-bold text-emerald-900 dark:text-emerald-100 mb-1">Integrated ESGFIN Score</h3>
              <p className="text-4xl font-bold text-emerald-700 dark:text-emerald-400 mb-1">{assessment.total_score !== undefined ? assessment.total_score.toFixed(2) : "N/A"}</p>
              <p className="text-xs text-emerald-600 dark:text-emerald-400 font-medium">Final Assessment</p>
            </div>
          </div>

          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm transition-colors">
            <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-4">Performance Category</h3>
            <p className="text-xl font-bold text-emerald-600 dark:text-emerald-400">{assessment.performance_category || "N/A"}</p>
          </div>
        </div>
      )}
    </div>
  );
}
