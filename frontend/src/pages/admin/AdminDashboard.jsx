import { useOutletContext } from 'react-router-dom';

export default function AdminDashboard() {
  const { user } = useOutletContext();

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">ESGFIN Insight</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Integrated ESG & Financial Intelligence Platform</p>
      </div>
      
      <div className="mb-6">
        <h2 className="text-xl font-bold text-slate-800 dark:text-slate-100">Admin Dashboard</h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">Review ESG, Financial and Integrated ESGFIN assessments</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
        <div className="bg-white dark:bg-slate-900/50 backdrop-blur-xl border border-slate-200 dark:border-white/5 rounded-2xl p-6 shadow-xl shadow-slate-200/20 dark:shadow-none relative overflow-hidden group hover:-translate-y-1 transition-all duration-300">
          <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-amber-400 to-amber-600"></div>
          <div className="absolute -right-6 -top-6 w-24 h-24 bg-amber-500/10 rounded-full blur-2xl group-hover:bg-amber-500/20 transition-all"></div>
          <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-4 flex items-center gap-3">
            <span className="w-8 h-8 rounded-lg bg-amber-100 dark:bg-amber-500/20 text-amber-600 dark:text-amber-400 flex items-center justify-center text-xs shadow-inner">1</span>
            Assigned Companies
          </h3>
          <p className="text-4xl font-black text-slate-900 dark:text-white tracking-tight">22</p>
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400 mt-2">Companies pending review</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900/50 backdrop-blur-xl border border-slate-200 dark:border-white/5 rounded-2xl p-6 shadow-xl shadow-slate-200/20 dark:shadow-none relative overflow-hidden group hover:-translate-y-1 transition-all duration-300">
          <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-emerald-400 to-emerald-600"></div>
          <div className="absolute -right-6 -top-6 w-24 h-24 bg-emerald-500/10 rounded-full blur-2xl group-hover:bg-emerald-500/20 transition-all"></div>
          <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-4 flex items-center gap-3">
            <span className="w-8 h-8 rounded-lg bg-emerald-100 dark:bg-emerald-500/20 text-emerald-600 dark:text-emerald-400 flex items-center justify-center text-xs shadow-inner">2</span>
            ESG Reviews
          </h3>
          <p className="text-4xl font-black text-slate-900 dark:text-white tracking-tight">10</p>
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400 mt-2">Pending ESG approval</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900/50 backdrop-blur-xl border border-slate-200 dark:border-white/5 rounded-2xl p-6 shadow-xl shadow-slate-200/20 dark:shadow-none relative overflow-hidden group hover:-translate-y-1 transition-all duration-300">
          <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-blue-400 to-blue-600"></div>
          <div className="absolute -right-6 -top-6 w-24 h-24 bg-blue-500/10 rounded-full blur-2xl group-hover:bg-blue-500/20 transition-all"></div>
          <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-4 flex items-center gap-3">
            <span className="w-8 h-8 rounded-lg bg-blue-100 dark:bg-blue-500/20 text-blue-600 dark:text-blue-400 flex items-center justify-center text-xs shadow-inner">3</span>
            Financial Reviews
          </h3>
          <p className="text-4xl font-black text-slate-900 dark:text-white tracking-tight">8</p>
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400 mt-2">Pending financial approval</p>
        </div>
        
        <div className="bg-white dark:bg-slate-900/50 backdrop-blur-xl border border-slate-200 dark:border-white/5 rounded-2xl p-6 shadow-xl shadow-slate-200/20 dark:shadow-none relative overflow-hidden group hover:-translate-y-1 transition-all duration-300">
          <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-purple-400 to-purple-600"></div>
          <div className="absolute -right-6 -top-6 w-24 h-24 bg-purple-500/10 rounded-full blur-2xl group-hover:bg-purple-500/20 transition-all"></div>
          <h3 className="text-sm font-bold text-slate-700 dark:text-slate-300 mb-4 flex items-center gap-3">
            <span className="w-8 h-8 rounded-lg bg-purple-100 dark:bg-purple-500/20 text-purple-600 dark:text-purple-400 flex items-center justify-center text-xs shadow-inner">4</span>
            Integrated Reviews
          </h3>
          <p className="text-4xl font-black text-slate-900 dark:text-white tracking-tight">5</p>
          <p className="text-xs font-medium text-slate-500 dark:text-slate-400 mt-2">Final approval pending</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
        <div className="col-span-1 md:col-span-3 border-b border-slate-200 dark:border-white/10 pb-4 mb-2">
          <h2 className="text-xl font-black text-slate-800 dark:text-white tracking-tight">Assessment Modules</h2>
        </div>
        
        <div className="bg-gradient-to-br from-emerald-50 to-white dark:from-emerald-950/40 dark:to-slate-900/40 border border-emerald-100 dark:border-emerald-500/20 rounded-2xl p-6 text-center hover:shadow-lg transition-all duration-300 relative overflow-hidden group">
          <div className="absolute inset-0 bg-emerald-500/0 group-hover:bg-emerald-500/5 transition-colors"></div>
          <h3 className="font-bold text-lg text-emerald-900 dark:text-emerald-400 mb-3 relative z-10">ESG Review</h3>
          <a href="/admin/esg" className="inline-block text-sm font-semibold text-emerald-600 dark:text-emerald-300 hover:text-emerald-700 dark:hover:text-emerald-200 transition-colors relative z-10 bg-emerald-100 dark:bg-emerald-500/20 px-4 py-2 rounded-full">Explore Module →</a>
        </div>
        
        <div className="bg-gradient-to-br from-blue-50 to-white dark:from-blue-950/40 dark:to-slate-900/40 border border-blue-100 dark:border-blue-500/20 rounded-2xl p-6 text-center hover:shadow-lg transition-all duration-300 relative overflow-hidden group">
          <div className="absolute inset-0 bg-blue-500/0 group-hover:bg-blue-500/5 transition-colors"></div>
          <h3 className="font-bold text-lg text-blue-900 dark:text-blue-400 mb-3 relative z-10">Financial Review</h3>
          <a href="/admin/financial" className="inline-block text-sm font-semibold text-blue-600 dark:text-blue-300 hover:text-blue-700 dark:hover:text-blue-200 transition-colors relative z-10 bg-blue-100 dark:bg-blue-500/20 px-4 py-2 rounded-full">Explore Module →</a>
        </div>
        
        <div className="bg-gradient-to-br from-purple-50 to-white dark:from-purple-950/40 dark:to-slate-900/40 border border-purple-100 dark:border-purple-500/20 rounded-2xl p-6 text-center hover:shadow-lg transition-all duration-300 relative overflow-hidden group">
          <div className="absolute inset-0 bg-purple-500/0 group-hover:bg-purple-500/5 transition-colors"></div>
          <h3 className="font-bold text-lg text-purple-900 dark:text-purple-400 mb-3 relative z-10">Integrated Review</h3>
          <a href="/admin/integrated" className="inline-block text-sm font-semibold text-purple-600 dark:text-purple-300 hover:text-purple-700 dark:hover:text-purple-200 transition-colors relative z-10 bg-purple-100 dark:bg-purple-500/20 px-4 py-2 rounded-full">Explore Module →</a>
        </div>
      </div>

      <div className="mb-12">
        <div className="border-b border-slate-200 dark:border-slate-800 pb-2 mb-4">
          <h2 className="text-lg font-bold text-slate-800 dark:text-slate-100">Analyst Workflow</h2>
        </div>
        <ol className="list-decimal list-inside text-sm text-slate-600 dark:text-slate-400 space-y-2 ml-2">
          <li>Review assigned company documents</li>
          <li>Verify ESG evidence</li>
          <li>Verify Financial Ratios</li>
          <li>Approve integrated ESGFIN score</li>
        </ol>
      </div>
    </div>
  );
}
