import { useState, useEffect } from 'react';
import api from '../../api';

export default function CompanyRanking() {
  const [companies, setCompanies] = useState([]);

  useEffect(() => {
    // In a real app, this would fetch ranked assessments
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

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">ESGFIN Company Ranking</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Rank companies based on Integrated ESG and Financial performance</p>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg overflow-hidden shadow-sm transition-colors">
        <div className="px-6 py-4 border-b border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-800/50 transition-colors">
          <h3 className="font-bold text-slate-800 dark:text-slate-100">Company Ranking</h3>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-800 text-slate-500 dark:text-slate-400 text-xs uppercase tracking-wider transition-colors">
                <th className="px-6 py-3 font-medium">Rank</th>
                <th className="px-6 py-3 font-medium">Company</th>
                <th className="px-6 py-3 font-medium">ESG Score</th>
                <th className="px-6 py-3 font-medium">Financial Score</th>
                <th className="px-6 py-3 font-medium">Integrated Score</th>
                <th className="px-6 py-3 font-medium">Category</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50">
              {/* Using mock data for demo purposes since we don't have all assessments yet */}
              <tr className="hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors">
                <td className="px-6 py-4 font-bold text-slate-900 dark:text-white">1</td>
                <td className="px-6 py-4 font-medium text-emerald-700 dark:text-emerald-400">Britannia Industries Limited</td>
                <td className="px-6 py-4 text-slate-700 dark:text-slate-300">72.98</td>
                <td className="px-6 py-4 text-slate-700 dark:text-slate-300">100.00</td>
                <td className="px-6 py-4 font-bold text-slate-900 dark:text-white">86.49</td>
                <td className="px-6 py-4">
                  <span className="bg-emerald-100 dark:bg-emerald-900/30 text-emerald-800 dark:text-emerald-400 px-2 py-1 rounded text-xs font-bold transition-colors">Very Good</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
