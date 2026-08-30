import { useState, useEffect } from 'react';
import api from '../../api';
import { exportToPDF, exportToExcel } from '../../utils/exportUtils';
import { Download, FileText, FileSpreadsheet } from 'lucide-react';

export default function ViewerDashboard() {
  const [companies, setCompanies] = useState([]);
  const [selectedCompany, setSelectedCompany] = useState('');
  const [summary, setSummary] = useState(null);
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

  const handleViewPerformance = async () => {
    if (!selectedCompany) return;
    setLoading(true);
    try {
      const res = await api.get(`/assessments/company/${selectedCompany}/summary`);
      setSummary(res.data);
    } catch (err) {
      console.error("Error fetching summary:", err);
      // Fallback or alert if not found
      alert("No completed assessment found for this company.");
      setSummary(null);
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadPDF = () => {
    if (!summary) return;
    
    const data = [
      { metric: 'ESG Readiness Score', value: summary.esg_score },
      { metric: 'Environmental Score', value: summary.environmental_score },
      { metric: 'Social Score', value: summary.social_score },
      { metric: 'Governance Score', value: summary.governance_score },
      { metric: 'Financial Compliance Score', value: summary.financial_score },
      { metric: 'Integrated ESGFIN Score', value: summary.integrated_score },
      { metric: 'Performance Category', value: summary.performance_category },
    ];
    
    const columns = [
      { header: 'Metric', dataKey: 'metric' },
      { header: 'Value', dataKey: 'value' }
    ];
    
    exportToPDF(data, columns, `${summary.company_name} - ESGFIN Assessment Report`, `${summary.company_name.replace(/\s+/g, '_')}_Report`);
  };

  const handleDownloadExcel = () => {
    if (!summary) return;
    
    const data = [{
      "Company Name": summary.company_name,
      "Industry": summary.industry,
      "ESG Score": summary.esg_score.toFixed(2),
      "Environmental Score": summary.environmental_score.toFixed(2),
      "Social Score": summary.social_score.toFixed(2),
      "Governance Score": summary.governance_score.toFixed(2),
      "Financial Score": summary.financial_score.toFixed(2),
      "Integrated Score": summary.integrated_score.toFixed(2),
      "Category": summary.performance_category
    }];
    
    exportToExcel(data, `${summary.company_name.replace(/\s+/g, '_')}_Data`);
  };

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Viewer Dashboard</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Company ESGFIN Performance Overview</p>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-6 shadow-sm mb-8 transition-colors">
        <label className="block text-sm font-bold text-slate-700 dark:text-slate-300 mb-2">Select Company</label>
        <div className="flex gap-4 items-center">
          <select 
            value={selectedCompany}
            onChange={(e) => {
              setSelectedCompany(e.target.value);
              setSummary(null);
            }}
            className="border border-slate-300 dark:border-slate-700 rounded-md p-2 w-64 bg-white dark:bg-slate-950 text-slate-900 dark:text-white focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
          >
            <option value="">Select Company</option>
            {companies.map(c => (
              <option key={c.id} value={c.id}>{c.company_name}</option>
            ))}
          </select>
          <button 
            onClick={handleViewPerformance}
            disabled={!selectedCompany || loading}
            className="bg-emerald-600 hover:bg-emerald-700 dark:bg-emerald-500 dark:hover:bg-emerald-600 disabled:bg-slate-300 dark:disabled:bg-slate-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
          >
            {loading ? 'Loading...' : 'View Performance'}
          </button>
        </div>
      </div>

      {summary && (
        <>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">ESG Score</h3>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mb-1">{summary.esg_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">ESG Readiness</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Financial Compliance Score</h3>
              <p className="text-2xl font-bold text-slate-900 dark:text-white mb-1">{summary.financial_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Financial Performance</p>
            </div>
            
            <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 text-center shadow-sm transition-colors">
              <h3 className="font-bold text-slate-800 dark:text-slate-100 mb-1">Integrated ESGFIN Score</h3>
              <p className="text-2xl font-bold text-emerald-600 dark:text-emerald-400 mb-1">{summary.integrated_score.toFixed(2)}</p>
              <p className="text-xs text-slate-500 dark:text-slate-400">Category: {summary.performance_category}</p>
            </div>
          </div>

          <div className="mt-8 bg-slate-50 dark:bg-slate-800/50 border border-slate-200 dark:border-slate-800 rounded-lg p-6 flex flex-col md:flex-row justify-between items-start md:items-center gap-4 transition-colors">
            <div>
              <h3 className="font-bold text-slate-800 dark:text-slate-100">Public Reports</h3>
              <p className="text-sm text-slate-500 dark:text-slate-400">Download the processed assessment data and analysis</p>
            </div>
            <div className="flex gap-3">
              <button 
                onClick={handleDownloadPDF}
                className="flex items-center gap-2 bg-slate-800 hover:bg-slate-900 dark:bg-slate-700 dark:hover:bg-slate-600 text-white px-5 py-2.5 rounded-lg text-sm font-medium transition-colors shadow-sm"
              >
                <FileText size={18} />
                Download PDF
              </button>
              <button 
                onClick={handleDownloadExcel}
                className="flex items-center gap-2 bg-emerald-600 hover:bg-emerald-700 text-white px-5 py-2.5 rounded-lg text-sm font-medium transition-colors shadow-sm"
              >
                <FileSpreadsheet size={18} />
                Download Excel
              </button>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
