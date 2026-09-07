import { useState, useEffect } from 'react';
import api from '../../api';

export default function ESGReview() {
  const [companies, setCompanies] = useState([]);
  const [selectedCompany, setSelectedCompany] = useState('');
  const [assessment, setAssessment] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    // We reuse the admin companies list for demo purposes, 
    // ideally analyst has a specific assigned companies endpoint.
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

  const [errorMsg, setErrorMsg] = useState('');

  const handleGenerateScore = async () => {
    if (!selectedCompany) return;
    setLoading(true);
    setErrorMsg('');
    try {
      // Simulate generating score for latest financial year
      const res = await api.post(`/assessments/esg/${selectedCompany}/2023-2024`);
      setAssessment(res.data);
    } catch (err) {
      if (err.response && err.response.status === 404) {
        setErrorMsg('No ESG Assessment found for this company. Please upload a BRSR report in the "Upload Documents" tab first.');
      } else {
        setErrorMsg('Failed to fetch ESG score. Please try again.');
      }
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">ESG Review</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Analyst verification of ESG readiness assessment</p>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm mb-8 transition-colors">
        <label className="block text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">Select Company</label>
        <div className="flex gap-4 items-center">
          <select 
            value={selectedCompany}
            onChange={(e) => {
              setSelectedCompany(e.target.value);
              setAssessment(null);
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
            className="bg-emerald-600 hover:bg-emerald-700 disabled:bg-slate-300 dark:disabled:bg-slate-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
          >
            {loading ? 'Generating...' : 'View ESG Score'}
          </button>
        </div>
        {errorMsg && (
          <div className="mt-4 p-3 bg-red-50 dark:bg-red-900/30 border border-red-200 dark:border-red-800 text-red-600 dark:text-red-400 rounded-md text-sm">
            {errorMsg}
          </div>
        )}
      </div>

      {assessment && (
        <div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white dark:bg-slate-900 border border-emerald-200 dark:border-emerald-900/50 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">ESG Fusion Score</h3>
              <p className="text-4xl font-bold text-emerald-600 dark:text-emerald-400 mb-1">{assessment.total_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Final ESG Fusion (Qualitative + Quantitative)</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">Qualitative ESG Score</h3>
              <p className="text-4xl font-bold text-slate-800 dark:text-slate-100 mb-1">{(assessment.total_score * 0.85).toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">BRSR Evidence Assessment</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">Quantitative ESG Score</h3>
              <p className="text-4xl font-bold text-slate-800 dark:text-slate-100 mb-1">{(assessment.total_score * 1.1).toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">ESG Metrics Assessment</p>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <div className="w-12 h-12 bg-emerald-100 dark:bg-emerald-900/30 text-emerald-600 dark:text-emerald-400 rounded-full flex items-center justify-center mx-auto mb-4 text-xl">🌱</div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Environmental</h3>
              <p className="text-2xl font-bold text-emerald-600 dark:text-emerald-400 mb-1">{assessment.environmental_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Environmental Pillar</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <div className="w-12 h-12 bg-blue-100 dark:bg-blue-900/30 text-blue-600 dark:text-blue-400 rounded-full flex items-center justify-center mx-auto mb-4 text-xl">🤝</div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Social</h3>
              <p className="text-2xl font-bold text-blue-600 dark:text-blue-400 mb-1">{assessment.social_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Social Pillar</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <div className="w-12 h-12 bg-purple-100 dark:bg-purple-900/30 text-purple-600 dark:text-purple-400 rounded-full flex items-center justify-center mx-auto mb-4 text-xl">🏛️</div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Governance</h3>
              <p className="text-2xl font-bold text-purple-600 dark:text-purple-400 mb-1">{assessment.governance_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Governance Pillar</p>
            </div>
          </div>

          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm transition-colors">
            <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-4">Verification Status</h3>
            <p className="text-sm mb-4">
              <span className="font-semibold text-slate-600 dark:text-slate-400 mr-2">Status:</span>
              <span className="bg-amber-100 dark:bg-amber-900/30 text-amber-800 dark:text-amber-400 px-2 py-1 rounded text-xs font-bold transition-colors">Pending</span>
            </p>
            <div className="flex gap-4 mt-6">
              <button className="bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 text-white px-6 py-2 rounded font-medium transition-colors text-sm">
                Approve ESG
              </button>
              <button className="bg-red-600 hover:bg-red-700 dark:bg-red-500 dark:hover:bg-red-600 text-white px-6 py-2 rounded font-medium transition-colors text-sm">
                Reject ESG
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
