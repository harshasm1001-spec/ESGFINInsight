import React, { useState, useEffect } from 'react';
import { useOutletContext } from 'react-router-dom';
import { 
  Search, Filter, Calendar, FileText, Download, 
  BarChart2, PieChart, Activity, Shield, Users, 
  FileSpreadsheet, Eye, Plus, ArrowDownToLine 
} from 'lucide-react';
import api from '../../api';

export default function ReportCenter() {
  const { user } = useOutletContext();
  const [activeTab, setActiveTab] = useState('EXECUTIVE');
  const [searchQuery, setSearchQuery] = useState('');
  
  // Mock data for UI layout demonstration until APIs are wired
  const reportCategories = [
    { id: 'EXECUTIVE', name: 'Executive Reports', icon: BarChart2, roles: ['SUPER_ADMIN', 'COMPANY_CEO', 'COMPANY_ADMIN', 'COMPANY', 'VIEWER'] },
    { id: 'ESG', name: 'ESG Reports', icon: LeafIcon, roles: ['SUPER_ADMIN', 'ANALYST', 'COMPANY_CEO', 'COMPANY_ADMIN'] },
    { id: 'FINANCIAL', name: 'Financial Reports', icon: PieChart, roles: ['SUPER_ADMIN', 'ANALYST', 'COMPANY_CEO', 'COMPANY_ADMIN'] },
    { id: 'INTEGRATED', name: 'Integrated ESGFIN', icon: Activity, roles: ['SUPER_ADMIN', 'ANALYST', 'COMPANY_CEO', 'VIEWER'] },
    { id: 'ANALYST', name: 'Analyst / Verification', icon: Shield, roles: ['SUPER_ADMIN', 'ANALYST'] },
    { id: 'MANAGEMENT', name: 'Management / Ops', icon: Users, roles: ['SUPER_ADMIN', 'COMPANY_ADMIN'] },
    { id: 'AUDIT', name: 'Audit & Security', icon: FileText, roles: ['SUPER_ADMIN'] }
  ];

  // Filter tabs based on user role
  const permittedTabs = reportCategories.filter(cat => cat.roles.includes(user?.role));

  const availableReports = {
    EXECUTIVE: [
      { id: 'exec-1', name: 'ESGFIN Executive Assessment Report', desc: 'Flagship CEO-level report containing integrated scores, gaps, and recommendations.', lastGenerated: '2026-08-29', status: 'READY', version: 'v2' },
      { id: 'exec-2', name: 'Company Performance Report', desc: 'High-level overview of company strengths and weaknesses.', lastGenerated: '2026-08-28', status: 'READY', version: 'v1' },
    ],
    ESG: [
      { id: 'esg-1', name: 'ESG Readiness Report', desc: 'Detailed environmental, social, and governance analysis.', lastGenerated: '2026-08-29', status: 'READY', version: 'v1' },
      { id: 'esg-2', name: 'ESG Gap Analysis', desc: 'Identify missing variables, policies, and KPIs.', lastGenerated: '-', status: 'NOT_GENERATED', version: '-' },
      { id: 'esg-3', name: 'AI Recommendations', desc: 'Actionable steps for ESG improvement.', lastGenerated: '-', status: 'NOT_GENERATED', version: '-' },
    ]
  };

  const reportsToShow = availableReports[activeTab] || [];

  return (
    <div className="max-w-7xl mx-auto transition-colors pb-12">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-3xl font-bold text-slate-900 dark:text-white">Report Center</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm mt-1">Enterprise reporting, exports, and analytics</p>
      </div>

      {/* Filters and Search Bar */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-4 shadow-sm mb-8 flex flex-col md:flex-row gap-4 justify-between transition-colors">
        <div className="relative w-full md:w-96">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
          <input 
            type="text" 
            placeholder="Search reports..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-10 pr-4 py-2 border border-slate-300 dark:border-slate-700 rounded-lg bg-slate-50 dark:bg-slate-950 text-slate-900 dark:text-white focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-all text-sm"
          />
        </div>
        
        <div className="flex gap-3 overflow-x-auto pb-2 md:pb-0">
          <select className="border border-slate-300 dark:border-slate-700 rounded-lg px-3 py-2 bg-slate-50 dark:bg-slate-950 text-slate-700 dark:text-slate-300 text-sm min-w-[150px]">
            <option>All Companies</option>
            <option>Chatan Foods</option>
            <option>Britannia</option>
          </select>
          <select className="border border-slate-300 dark:border-slate-700 rounded-lg px-3 py-2 bg-slate-50 dark:bg-slate-950 text-slate-700 dark:text-slate-300 text-sm min-w-[150px]">
            <option>All Periods</option>
            <option>FY 2023-2024</option>
          </select>
          <button className="flex items-center gap-2 px-4 py-2 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-lg text-sm font-medium transition-colors border border-slate-200 dark:border-slate-700">
            <Filter size={16} />
            Filters
          </button>
        </div>
      </div>

      <div className="flex flex-col lg:flex-row gap-8">
        {/* Sidebar Categories */}
        <div className="lg:w-64 flex-shrink-0">
          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl overflow-hidden shadow-sm transition-colors sticky top-8">
            <div className="p-4 border-b border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-800/50">
              <h2 className="text-sm font-bold text-slate-800 dark:text-slate-200 uppercase tracking-wider">Categories</h2>
            </div>
            <ul className="flex flex-col">
              {permittedTabs.map(tab => (
                <li key={tab.id}>
                  <button
                    onClick={() => setActiveTab(tab.id)}
                    className={`w-full flex items-center gap-3 px-4 py-3 text-sm font-medium transition-colors border-l-4 ${
                      activeTab === tab.id 
                        ? 'border-emerald-500 bg-emerald-50 dark:bg-emerald-500/10 text-emerald-700 dark:text-emerald-400' 
                        : 'border-transparent text-slate-600 dark:text-slate-400 hover:bg-slate-50 dark:hover:bg-slate-800/50 hover:text-slate-900 dark:hover:text-slate-200'
                    }`}
                  >
                    <tab.icon size={18} className={activeTab === tab.id ? 'text-emerald-600 dark:text-emerald-400' : 'text-slate-400'} />
                    {tab.name}
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Report Cards Grid */}
        <div className="flex-1">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-xl font-bold text-slate-800 dark:text-slate-100">
              {permittedTabs.find(t => t.id === activeTab)?.name}
            </h2>
            <button className="flex items-center gap-2 px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg text-sm font-bold shadow-sm transition-colors">
              <Plus size={16} />
              Generate New
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {reportsToShow.length > 0 ? reportsToShow.map(report => (
              <div key={report.id} className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-5 shadow-sm hover:shadow-md transition-all flex flex-col h-full">
                <div className="flex justify-between items-start mb-3">
                  <h3 className="font-bold text-slate-900 dark:text-white text-lg">{report.name}</h3>
                  <span className={`px-2 py-1 rounded text-xs font-bold ${
                    report.status === 'READY' ? 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900/30 dark:text-emerald-400' : 
                    'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-400'
                  }`}>
                    {report.status}
                  </span>
                </div>
                
                <p className="text-sm text-slate-500 dark:text-slate-400 mb-6 flex-1">
                  {report.desc}
                </p>
                
                <div className="grid grid-cols-2 gap-y-2 mb-6 text-xs text-slate-600 dark:text-slate-400">
                  <div>
                    <span className="font-semibold text-slate-700 dark:text-slate-300 block">Version</span>
                    {report.version}
                  </div>
                  <div>
                    <span className="font-semibold text-slate-700 dark:text-slate-300 block">Last Generated</span>
                    {report.lastGenerated}
                  </div>
                </div>

                <div className="pt-4 border-t border-slate-100 dark:border-slate-800 flex justify-between items-center gap-2">
                  <button 
                    disabled={report.status !== 'READY'}
                    className="flex-1 flex items-center justify-center gap-2 py-2 bg-slate-50 hover:bg-slate-100 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-lg text-sm font-medium transition-colors border border-slate-200 dark:border-slate-700 disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <Eye size={16} />
                    Preview
                  </button>
                  
                  <div className="flex gap-2">
                    <button 
                      disabled={report.status !== 'READY'}
                      className="p-2 bg-indigo-50 hover:bg-indigo-100 dark:bg-indigo-500/10 dark:hover:bg-indigo-500/20 text-indigo-700 dark:text-indigo-400 rounded-lg transition-colors border border-indigo-200 dark:border-indigo-500/20 disabled:opacity-50"
                      title="Download PDF"
                    >
                      <ArrowDownToLine size={18} />
                    </button>
                    <button 
                      disabled={report.status !== 'READY'}
                      className="p-2 bg-emerald-50 hover:bg-emerald-100 dark:bg-emerald-500/10 dark:hover:bg-emerald-500/20 text-emerald-700 dark:text-emerald-400 rounded-lg transition-colors border border-emerald-200 dark:border-emerald-500/20 disabled:opacity-50"
                      title="Download Excel"
                    >
                      <FileSpreadsheet size={18} />
                    </button>
                  </div>
                </div>
              </div>
            )) : (
              <div className="col-span-full py-12 text-center border-2 border-dashed border-slate-200 dark:border-slate-800 rounded-xl">
                <FileText className="w-12 h-12 text-slate-300 dark:text-slate-600 mx-auto mb-3" />
                <h3 className="text-lg font-medium text-slate-900 dark:text-white mb-1">No reports available</h3>
                <p className="text-slate-500 dark:text-slate-400 text-sm">Select a different category or generate a new report.</p>
              </div>
            )}
          </div>
        </div>
      </div>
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
