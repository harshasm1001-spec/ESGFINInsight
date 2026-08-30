import React, { useState, useRef, useEffect } from 'react';
import { 
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  LineChart, Line, AreaChart, Area
} from 'recharts';
import html2canvas from 'html2canvas';
import { Download, BarChart2, TrendingUp, Activity, Filter, FileSpreadsheet } from 'lucide-react';
import api from '../../api';
import { exportToExcel } from '../../utils/exportUtils';

const COLORS = {
  currentRatio: '#3b82f6', // blue
  cashRatio: '#f59e0b', // amber
  netProfitMargin: '#10b981', // emerald
  roa: '#8b5cf6', // purple
  assetTurnover: '#ec4899', // pink
  debtToEquity: '#64748b' // slate
};

export default function ProcessingQueue() {
  const [chartType, setChartType] = useState('bar');
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const chartRef = useRef(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await api.get('/admin/companies/analytics/ratios');
        setData(res.data);
      } catch (err) {
        console.error('Error fetching analytics:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const handleDownload = async () => {
    if (chartRef.current) {
      try {
        const canvas = await html2canvas(chartRef.current, {
          backgroundColor: '#0f172a', // slate-900 to match dark mode
          scale: 2,
        });
        
        const image = canvas.toDataURL('image/png');
        const link = document.createElement('a');
        link.href = image;
        link.download = `ESGFIN_Ratios_Analysis_${chartType}.png`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
      } catch (err) {
        console.error('Error downloading chart:', err);
      }
    }
  };

  const handleExportData = () => {
    if (!data || data.length === 0) return;
    
    // Format data for Excel
    const excelData = data.map(row => ({
      "Company Name": row.name,
      "Current Ratio Score": row.currentRatio.toFixed(2),
      "Cash Ratio Score": row.cashRatio.toFixed(2),
      "Net Profit Margin Score": row.netProfitMargin.toFixed(2),
      "ROA Score": row.roa.toFixed(2),
      "Asset Turnover Score": row.assetTurnover.toFixed(2),
      "Debt to Equity Score": row.debtToEquity.toFixed(2),
      "Final Score": row.finalScore ? row.finalScore.toFixed(2) : ((row.currentRatio + row.cashRatio + row.netProfitMargin + row.roa + row.assetTurnover + row.debtToEquity) / 6).toFixed(2)
    }));
    
    exportToExcel(excelData, 'ESGFIN_Ratios_Data');
  };

  const renderChart = () => {
    switch(chartType) {
      case 'line':
        return (
          <LineChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="name" stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" />
            <Tooltip contentStyle={{ backgroundColor: '#1e293b', borderColor: '#334155', color: '#f8fafc' }} />
            <Legend wrapperStyle={{ paddingTop: '20px' }} />
            <Line type="monotone" dataKey="currentRatio" name="Current Ratio" stroke={COLORS.currentRatio} strokeWidth={2} />
            <Line type="monotone" dataKey="cashRatio" name="Cash Ratio" stroke={COLORS.cashRatio} strokeWidth={2} />
            <Line type="monotone" dataKey="netProfitMargin" name="Net Profit Margin" stroke={COLORS.netProfitMargin} strokeWidth={2} />
            <Line type="monotone" dataKey="roa" name="ROA" stroke={COLORS.roa} strokeWidth={2} />
            <Line type="monotone" dataKey="assetTurnover" name="Asset Turnover" stroke={COLORS.assetTurnover} strokeWidth={2} />
            <Line type="monotone" dataKey="debtToEquity" name="Debt to Equity" stroke={COLORS.debtToEquity} strokeWidth={2} />
          </LineChart>
        );
      case 'area':
        return (
          <AreaChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="name" stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" />
            <Tooltip contentStyle={{ backgroundColor: '#1e293b', borderColor: '#334155', color: '#f8fafc' }} />
            <Legend wrapperStyle={{ paddingTop: '20px' }} />
            <Area type="monotone" dataKey="currentRatio" name="Current Ratio" stackId="1" stroke={COLORS.currentRatio} fill={COLORS.currentRatio} />
            <Area type="monotone" dataKey="cashRatio" name="Cash Ratio" stackId="1" stroke={COLORS.cashRatio} fill={COLORS.cashRatio} />
            <Area type="monotone" dataKey="netProfitMargin" name="Net Profit Margin" stackId="1" stroke={COLORS.netProfitMargin} fill={COLORS.netProfitMargin} />
            <Area type="monotone" dataKey="roa" name="ROA" stackId="1" stroke={COLORS.roa} fill={COLORS.roa} />
            <Area type="monotone" dataKey="assetTurnover" name="Asset Turnover" stackId="1" stroke={COLORS.assetTurnover} fill={COLORS.assetTurnover} />
            <Area type="monotone" dataKey="debtToEquity" name="Debt to Equity" stackId="1" stroke={COLORS.debtToEquity} fill={COLORS.debtToEquity} />
          </AreaChart>
        );
      case 'bar':
      default:
        return (
          <BarChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="name" stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" />
            <Tooltip cursor={{fill: '#334155', opacity: 0.4}} contentStyle={{ backgroundColor: '#1e293b', borderColor: '#334155', color: '#f8fafc' }} />
            <Legend wrapperStyle={{ paddingTop: '20px' }} />
            <Bar dataKey="currentRatio" name="Current Ratio Score" fill={COLORS.currentRatio} radius={[4, 4, 0, 0]} />
            <Bar dataKey="cashRatio" name="Cash Ratio Score" fill={COLORS.cashRatio} radius={[4, 4, 0, 0]} />
            <Bar dataKey="netProfitMargin" name="Net Profit Margin Score" fill={COLORS.netProfitMargin} radius={[4, 4, 0, 0]} />
            <Bar dataKey="roa" name="ROA Score" fill={COLORS.roa} radius={[4, 4, 0, 0]} />
            <Bar dataKey="assetTurnover" name="Asset Turnover Score" fill={COLORS.assetTurnover} radius={[4, 4, 0, 0]} />
            <Bar dataKey="debtToEquity" name="Debt to Equity Score" fill={COLORS.debtToEquity} radius={[4, 4, 0, 0]} />
          </BarChart>
        );
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[500px]">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Processing Queue</h1>
          <p className="text-slate-500 dark:text-slate-400 text-sm">Company Data and Ratio Analysis Graphs</p>
        </div>
        
        <div className="flex items-center gap-3">
          <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-1 flex">
            <button
              onClick={() => setChartType('bar')}
              className={`p-2 rounded-md flex items-center gap-2 transition-colors ${chartType === 'bar' ? 'bg-indigo-50 dark:bg-indigo-500/20 text-indigo-600 dark:text-indigo-400' : 'text-slate-500 hover:text-slate-700 dark:hover:text-slate-300'}`}
            >
              <BarChart2 size={18} />
              <span className="text-sm font-medium">Bar</span>
            </button>
            <button
              onClick={() => setChartType('line')}
              className={`p-2 rounded-md flex items-center gap-2 transition-colors ${chartType === 'line' ? 'bg-indigo-50 dark:bg-indigo-500/20 text-indigo-600 dark:text-indigo-400' : 'text-slate-500 hover:text-slate-700 dark:hover:text-slate-300'}`}
            >
              <TrendingUp size={18} />
              <span className="text-sm font-medium">Line</span>
            </button>
            <button
              onClick={() => setChartType('area')}
              className={`p-2 rounded-md flex items-center gap-2 transition-colors ${chartType === 'area' ? 'bg-indigo-50 dark:bg-indigo-500/20 text-indigo-600 dark:text-indigo-400' : 'text-slate-500 hover:text-slate-700 dark:hover:text-slate-300'}`}
            >
              <Activity size={18} />
              <span className="text-sm font-medium">Area</span>
            </button>
          </div>
          
          <button 
            onClick={handleDownload}
            className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg flex items-center gap-2 text-sm font-medium transition-colors shadow-sm cursor-pointer"
          >
            <Download size={18} />
            Download Graph
          </button>
        </div>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl p-6 shadow-sm mb-8 relative overflow-hidden">
        <div className="flex items-center gap-2 mb-6">
          <Filter size={18} className="text-slate-400" />
          <h2 className="text-lg font-bold text-slate-800 dark:text-slate-100">Financial Ratios Comparison</h2>
        </div>
        
        <div 
          ref={chartRef}
          className="w-full h-[500px] p-4 bg-white dark:bg-slate-900 rounded-xl"
        >
          <ResponsiveContainer width="100%" height="100%">
            {renderChart()}
          </ResponsiveContainer>
        </div>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl shadow-sm overflow-hidden">
        <div className="p-6 border-b border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-800/50 flex justify-between items-center">
          <h2 className="text-lg font-bold text-slate-800 dark:text-slate-100">Data Table</h2>
          <button 
            onClick={handleExportData}
            className="flex items-center gap-2 bg-emerald-600 hover:bg-emerald-700 text-white px-3 py-1.5 rounded-md text-sm font-medium transition-colors shadow-sm"
          >
            <FileSpreadsheet size={16} />
            Export to Excel
          </button>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm text-slate-600 dark:text-slate-400">
            <thead className="bg-slate-100 dark:bg-slate-800/80 text-slate-700 dark:text-slate-300 font-semibold uppercase text-xs">
              <tr>
                <th className="px-6 py-4">Company</th>
                <th className="px-6 py-4">Current Ratio</th>
                <th className="px-6 py-4">Cash Ratio</th>
                <th className="px-6 py-4">Net Profit Margin</th>
                <th className="px-6 py-4">ROA</th>
                <th className="px-6 py-4">Asset Turnover</th>
                <th className="px-6 py-4">Debt to Equity</th>
                <th className="px-6 py-4 font-bold text-indigo-600 dark:text-indigo-400">Final Score</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
              {data.map((row, i) => {
                const finalScore = row.finalScore ? row.finalScore.toFixed(2) : ((row.currentRatio + row.cashRatio + row.netProfitMargin + row.roa + row.assetTurnover + row.debtToEquity) / 6).toFixed(2);
                return (
                  <tr key={i} className="hover:bg-slate-50 dark:hover:bg-slate-800/30 transition-colors">
                    <td className="px-6 py-4 font-medium text-slate-900 dark:text-white">{row.name}</td>
                    <td className="px-6 py-4">{row.currentRatio.toFixed(2)}</td>
                    <td className="px-6 py-4">{row.cashRatio.toFixed(2)}</td>
                    <td className="px-6 py-4">{row.netProfitMargin.toFixed(2)}</td>
                    <td className="px-6 py-4">{row.roa.toFixed(2)}</td>
                    <td className="px-6 py-4">{row.assetTurnover.toFixed(2)}</td>
                    <td className="px-6 py-4">{row.debtToEquity.toFixed(2)}</td>
                    <td className="px-6 py-4 font-bold text-indigo-600 dark:text-indigo-400">{finalScore}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
