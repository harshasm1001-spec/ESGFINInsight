import { useOutletContext } from 'react-router-dom';

export default function AnalystDashboard() {
  const { user } = useOutletContext();

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">ESGFIN Insight</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Analyst Workflow and Assessments</p>
      </div>
      
      <div className="mb-6">
        <h2 className="text-xl font-bold text-slate-800 dark:text-slate-100">Analyst Dashboard</h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">Review ESG and Financial Assessments</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 shadow-sm border-t-4 border-t-slate-500 dark:border-t-slate-400 transition-colors">
          <h3 className="text-sm font-semibold text-slate-700 dark:text-slate-300 mb-2">Assigned Companies</h3>
          <p className="text-3xl font-bold text-slate-900 dark:text-white">0</p>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">Companies assigned for review</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 shadow-sm border-t-4 border-t-emerald-500 dark:border-t-emerald-400 transition-colors">
          <h3 className="text-sm font-semibold text-slate-700 dark:text-slate-300 mb-2">Pending ESG Reviews</h3>
          <p className="text-3xl font-bold text-slate-900 dark:text-white">2</p>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">ESG verification tasks</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 shadow-sm border-t-4 border-t-blue-500 dark:border-t-blue-400 transition-colors">
          <h3 className="text-sm font-semibold text-slate-700 dark:text-slate-300 mb-2">Pending Financial Reviews</h3>
          <p className="text-3xl font-bold text-slate-900 dark:text-white">4</p>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">Financial verification tasks</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-6 shadow-sm border-t-4 border-t-purple-500 dark:border-t-purple-400 transition-colors">
          <h3 className="text-sm font-semibold text-slate-700 dark:text-slate-300 mb-2">Completed Reviews</h3>
          <p className="text-3xl font-bold text-slate-900 dark:text-white">0</p>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">Completed assessments</p>
        </div>
      </div>

      <div className="mb-12">
        <h2 className="text-lg font-bold text-slate-800 dark:text-slate-100 mb-4">Assigned Companies</h2>
        <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-8 text-center shadow-sm transition-colors">
          <p className="text-slate-500 dark:text-slate-400">No assigned companies yet.</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <div>
          <h3 className="text-lg font-bold text-slate-800 dark:text-slate-100 mb-2">ESG Verification</h3>
          <p className="text-sm text-slate-500 dark:text-slate-400 mb-4">Review environmental, social and governance evidence submitted by companies.</p>
          <a href="/analyst/esg" className="text-emerald-600 dark:text-emerald-400 hover:underline text-sm font-medium">Start ESG Review →</a>
        </div>
        <div>
          <h3 className="text-lg font-bold text-slate-800 dark:text-slate-100 mb-2">Financial Verification</h3>
          <p className="text-sm text-slate-500 dark:text-slate-400 mb-4">Verify financial compliance calculations and supporting documents.</p>
          <a href="/analyst/financial" className="text-blue-600 dark:text-blue-400 hover:underline text-sm font-medium">Start Financial Review →</a>
        </div>
      </div>
    </div>
  );
}
