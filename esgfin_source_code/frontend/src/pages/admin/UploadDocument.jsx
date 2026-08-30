import { useState, useEffect } from 'react';
import api from '../../api';

export default function UploadDocument() {
  const [companies, setCompanies] = useState([]);
  const [companyId, setCompanyId] = useState('');
  const [documentType, setDocumentType] = useState('');
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState('');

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

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!companyId || !documentType || !file) {
      setStatus('Please fill all fields');
      return;
    }

    const formData = new FormData();
    formData.append('company_id', companyId);
    formData.append('document_type', documentType);
    formData.append('financial_year', '2023-2024'); // Default for now
    formData.append('file', file);

    try {
      setStatus('Uploading...');
      await api.post('/documents', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setStatus('Uploaded successfully!');
      setFile(null);
    } catch (err) {
      setStatus('Error uploading: ' + (err.response?.data?.detail || err.message));
    }
  };

  return (
    <div className="max-w-4xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Upload Documents</h1>
        <p className="text-slate-500 dark:text-slate-400 text-sm">Upload BRSR and financial documents for ESGFIN assessment</p>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg shadow-sm p-6 transition-colors">
        <h2 className="text-lg font-bold text-slate-800 dark:text-slate-100 mb-6">Document Upload</h2>
        
        <form onSubmit={handleUpload} className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">Select Company</label>
            <select 
              value={companyId}
              onChange={(e) => setCompanyId(e.target.value)}
              className="w-full bg-white dark:bg-slate-950 border border-slate-300 dark:border-slate-800 text-slate-900 dark:text-white rounded-md p-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
            >
              <option value="">Select Company</option>
              {companies.map(c => (
                <option key={c.id} value={c.id}>{c.company_name}</option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">Document Type</label>
            <select 
              value={documentType}
              onChange={(e) => setDocumentType(e.target.value)}
              className="w-full bg-white dark:bg-slate-950 border border-slate-300 dark:border-slate-800 text-slate-900 dark:text-white rounded-md p-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
            >
              <option value="">Select Type</option>
              <option value="BRSR">BRSR Report (PDF)</option>
              <option value="BALANCE_SHEET">Balance Sheet (Excel)</option>
              <option value="INCOME_STATEMENT">Income Statement (Excel)</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">Choose File</label>
            <input 
              type="file"
              onChange={(e) => setFile(e.target.files[0])}
              className="w-full text-sm text-slate-500 dark:text-slate-400 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-emerald-50 file:text-emerald-700 dark:file:bg-emerald-900/30 dark:file:text-emerald-400 hover:file:bg-emerald-100 dark:hover:file:bg-emerald-900/50"
            />
          </div>

          <button 
            type="submit"
            className="bg-emerald-600 dark:bg-emerald-500 text-white px-6 py-2 rounded-md font-medium hover:bg-emerald-700 dark:hover:bg-emerald-600 transition-colors"
          >
            Upload Document
          </button>

          {status && (
            <p className={`text-sm mt-4 ${status.includes('Error') ? 'text-red-600 dark:text-red-400' : 'text-emerald-600 dark:text-emerald-400'}`}>
              {status}
            </p>
          )}
        </form>
      </div>
    </div>
  );
}
