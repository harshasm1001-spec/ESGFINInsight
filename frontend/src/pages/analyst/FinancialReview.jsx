import { useState, useEffect } from 'react';
import api from '../../api';

export default function FinancialReview() {
  const [companies, setCompanies] = useState([]);
  const [selectedCompany, setSelectedCompany] = useState('');
  const [assessment, setAssessment] = useState(null);
  const [loading, setLoading] = useState(false);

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
    try {
      const res = await api.post(`/assessments/financial/${selectedCompany}/2023-2024`);
      setAssessment(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Financial Review</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Analyst verification of financial compliance assessment</p>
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
            className="bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 disabled:bg-slate-300 dark:disabled:bg-slate-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
          >
            {loading ? 'Generating...' : 'View Financial Score'}
          </button>
        </div>
      </div>

      {assessment && (
        <div>
          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-8 mb-8 shadow-sm flex items-center justify-between transition-colors">
            <div>
              <h3 className="text-lg font-bold text-slate-700 dark:text-slate-300 mb-2">Financial Compliance Score</h3>
              <p className="text-5xl font-bold text-emerald-600 dark:text-emerald-400 mb-1">
                {typeof assessment.total_score === 'number' ? assessment.total_score.toFixed(2) : assessment.total_score}
              </p>
              <p className="text-sm text-slate-500 dark:text-slate-400">Overall financial performance</p>
            </div>
            <div className="w-24 h-24 bg-emerald-50 dark:bg-emerald-900/30 rounded-full flex items-center justify-center transition-colors">
              <span className="text-4xl">💰</span>
            </div>
          </div>

          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg overflow-hidden shadow-sm mb-8 transition-colors">
            <div className="px-6 py-4 border-b border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-800/50 transition-colors">
              <h3 className="font-bold text-slate-800 dark:text-slate-100">Financial Ratio Analysis</h3>
            </div>
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-slate-200 dark:border-slate-800 text-slate-500 dark:text-slate-400">
                  <th className="px-6 py-3 font-medium">Ratio</th>
                  <th className="px-6 py-3 font-medium text-right">Raw Value</th>
                  <th className="px-6 py-3 font-medium text-right">Normalized Score (0-100)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50">
                {assessment.ratios && assessment.ratios.map((ratio, i) => (
                  <tr key={i} className="hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors">
                    <td className="px-6 py-4 font-medium text-slate-700 dark:text-slate-300">{ratio.name}</td>
                    <td className="px-6 py-4 text-right font-medium text-slate-600 dark:text-slate-400">
                      {typeof ratio.value === 'number' ? ratio.value.toFixed(2) : ratio.value}
                    </td>
                    <td className="px-6 py-4 text-right font-bold text-slate-900 dark:text-white">
                      {typeof ratio.score === 'number' ? ratio.score.toFixed(2) : ratio.score}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm transition-colors">
            <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-4">Verification Status</h3>
            <p className="text-sm mb-4">
              <span className="font-semibold text-slate-600 dark:text-slate-400 mr-2">Status:</span>
              <span className="bg-amber-100 dark:bg-amber-900/30 text-amber-800 dark:text-amber-400 px-2 py-1 rounded text-xs font-bold transition-colors">Pending</span>
            </p>
            <div className="flex gap-4 mt-6">
              <button className="bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 text-white px-6 py-2 rounded font-medium transition-colors text-sm">
                Approve Financial
              </button>
              <button className="bg-red-600 hover:bg-red-700 dark:bg-red-500 dark:hover:bg-red-600 text-white px-6 py-2 rounded font-medium transition-colors text-sm">
                Reject Financial
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
