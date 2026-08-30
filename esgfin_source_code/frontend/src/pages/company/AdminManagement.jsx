import { useEffect, useState } from 'react';
import api from '../../api';

export default function AdminManagement() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [editUser, setEditUser] = useState(null);
  const [formData, setFormData] = useState({ email: '', full_name: '', password: '', role: 'COMPANY_ADMIN' });
  const [error, setError] = useState('');

  const fetchUsers = async () => {
    try {
      const res = await api.get('/company/users');
      // Filter out only admins (and maybe the CEO)
      const admins = res.data.filter(u => u.role === 'COMPANY_ADMIN' || u.role === 'COMPANY_CEO');
      setUsers(admins);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUsers();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      if (editUser) {
        await api.put(`/company/users/${editUser.id}`, {
          full_name: formData.full_name,
          password: formData.password || undefined // Only send if updating
        });
      } else {
        await api.post('/company/users', formData);
      }
      setShowModal(false);
      fetchUsers();
    } catch (err) {
      setError(err.response?.data?.detail || 'An error occurred');
    }
  };

  const handleEdit = (user) => {
    setEditUser(user);
    setFormData({ email: user.email, full_name: user.full_name, password: '', role: user.role });
    setShowModal(true);
  };

  const handleCreate = () => {
    setEditUser(null);
    setFormData({ email: '', full_name: '', password: '', role: 'COMPANY_ADMIN' });
    setShowModal(true);
  };

  const handleDelete = async (userId) => {
    if (window.confirm("Are you sure you want to deactivate this admin?")) {
      try {
        await api.delete(`/company/users/${userId}`);
        fetchUsers();
      } catch (err) {
        alert(err.response?.data?.detail || 'Error deleting user');
      }
    }
  };

  return (
    <div className="max-w-7xl mx-auto transition-colors">
      <div className="mb-8 border-b border-slate-200 dark:border-slate-800 pb-4 flex justify-between items-end">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Admin Management</h1>
          <p className="text-slate-500 dark:text-slate-400 text-sm">Create and manage admins for your company</p>
        </div>
        <button 
          onClick={handleCreate}
          className="bg-indigo-600 dark:bg-indigo-500 text-white px-4 py-2 rounded-md font-medium hover:bg-indigo-700 dark:hover:bg-indigo-600 transition-colors"
        >
          + Add New Admin
        </button>
      </div>

      <div className="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg overflow-hidden shadow-sm transition-colors">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-800 text-slate-500 dark:text-slate-400 uppercase tracking-wider text-xs">
                <th className="px-6 py-3 font-medium">Name</th>
                <th className="px-6 py-3 font-medium">Email</th>
                <th className="px-6 py-3 font-medium text-center">Role</th>
                <th className="px-6 py-3 font-medium text-center">Status</th>
                <th className="px-6 py-3 font-medium text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50">
              {users.map((u) => (
                <tr key={u.id} className="hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors">
                  <td className="px-6 py-4 font-medium text-slate-800 dark:text-slate-200">{u.full_name}</td>
                  <td className="px-6 py-4 text-slate-500 dark:text-slate-400">{u.email}</td>
                  <td className="px-6 py-4 text-slate-500 dark:text-slate-400 text-center">{u.role}</td>
                  <td className="px-6 py-4 text-center">
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      u.is_active ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-900/30 dark:text-emerald-400' : 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'
                    }`}>
                      {u.is_active ? 'Active' : 'Inactive'}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-right space-x-3">
                    <button onClick={() => handleEdit(u)} className="text-blue-600 dark:text-blue-400 hover:text-blue-800 dark:hover:text-blue-300">Edit</button>
                    {u.is_active && u.role !== 'COMPANY_CEO' && (
                      <button onClick={() => handleDelete(u.id)} className="text-red-600 dark:text-red-400 hover:text-red-800 dark:hover:text-red-300">Deactivate</button>
                    )}
                  </td>
                </tr>
              ))}
              {users.length === 0 && !loading && (
                <tr>
                  <td colSpan="5" className="px-6 py-8 text-center text-slate-500 dark:text-slate-400">
                    No users found
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {showModal && (
        <div className="fixed inset-0 bg-slate-900/50 dark:bg-slate-950/80 flex items-center justify-center z-50 transition-colors">
          <div className="bg-white dark:bg-slate-900 rounded-lg p-6 w-full max-w-md shadow-xl border border-transparent dark:border-slate-800 transition-colors">
            <h2 className="text-xl font-bold mb-4 text-slate-900 dark:text-white">{editUser ? 'Edit Admin' : 'Create New Admin'}</h2>
            
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-1">Full Name</label>
                <input 
                  type="text" required
                  value={formData.full_name}
                  onChange={e => setFormData({...formData, full_name: e.target.value})}
                  className="w-full bg-white dark:bg-slate-950 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white rounded-md p-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-1">Email</label>
                <input 
                  type="email" required disabled={!!editUser}
                  value={formData.email}
                  onChange={e => setFormData({...formData, email: e.target.value})}
                  className="w-full border border-slate-300 dark:border-slate-700 rounded-md p-2 bg-slate-50 dark:bg-slate-900 text-slate-900 dark:text-slate-400 disabled:text-slate-500 dark:disabled:text-slate-500 transition-colors"
                />
              </div>

              {!editUser && (
                <div>
                  <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-1">Role</label>
                  <select 
                    value={formData.role}
                    onChange={e => setFormData({...formData, role: e.target.value})}
                    className="w-full bg-white dark:bg-slate-950 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white rounded-md p-2 transition-colors"
                    disabled // Locked to COMPANY_ADMIN
                  >
                    <option value="COMPANY_ADMIN">Company Admin</option>
                  </select>
                </div>
              )}

              <div>
                <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-1">
                  Password {editUser && <span className="font-normal text-slate-400 dark:text-slate-500">(leave blank to keep unchanged)</span>}
                </label>
                <input 
                  type="password" required={!editUser}
                  value={formData.password}
                  onChange={e => setFormData({...formData, password: e.target.value})}
                  className="w-full bg-white dark:bg-slate-950 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white rounded-md p-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                />
              </div>

              {error && <p className="text-sm text-red-600 dark:text-red-400">{error}</p>}

              <div className="flex justify-end gap-3 mt-6">
                <button type="button" onClick={() => setShowModal(false)} className="px-4 py-2 text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-md transition-colors">Cancel</button>
                <button type="submit" className="px-4 py-2 bg-indigo-600 dark:bg-indigo-500 text-white rounded-md hover:bg-indigo-700 dark:hover:bg-indigo-600 transition-colors">Save</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
