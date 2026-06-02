import React, { useState } from 'react';
import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

const BatchUpload: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);
    try {
      const res = await axios.post(`${API_BASE}/batch-predict`, formData);
      setResults(res.data.results);
    } catch (err) {
      console.error(err);
      alert('Batch prediction failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-6 mt-6">
      <h2 className="text-xl font-semibold mb-4">Batch Price Prediction</h2>
      <input type="file" accept=".csv" onChange={(e) => setFile(e.target.files?.[0] || null)} />
      <button
        onClick={handleUpload}
        disabled={!file || loading}
        className="ml-4 bg-blue-600 text-white px-4 py-2 rounded disabled:opacity-50"
      >
        {loading ? 'Processing...' : 'Upload & Predict'}
      </button>
      {results.length > 0 && (
        <div className="mt-4 overflow-auto max-h-96">
          <table className="min-w-full text-sm">
            <thead><tr><th>Optimal Price</th><th>Depreciation</th><th>Confidence</th></tr></thead>
            <tbody>
              {results.map((r, i) => (
                <tr key={i}>
                  <td>${r.optimal_price}</td>
                  <td>{r.depreciation_percentage}%</td>
                  <td>${r.confidence_interval_lower} – ${r.confidence_interval_upper}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default BatchUpload;