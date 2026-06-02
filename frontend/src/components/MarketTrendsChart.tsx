import React, { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { getForecast, DemandPoint } from '../services/api';

const MarketTrendsChart: React.FC = () => {
  const [deviceModel, setDeviceModel] = useState('iPhone 13');
  const [data, setData] = useState<DemandPoint[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchForecast = async () => {
    setLoading(true);
    try {
      const res = await getForecast(deviceModel, 30);
      setData(res.forecast);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchForecast();
  }, [deviceModel]);

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-xl font-semibold text-gray-800">Demand Forecast</h2>
        <div className="flex gap-2">
          <input
            type="text"
            value={deviceModel}
            onChange={(e) => setDeviceModel(e.target.value)}
            className="px-3 py-1 border rounded-md text-sm"
            placeholder="Device model"
          />
          <button
            onClick={fetchForecast}
            className="px-3 py-1 bg-gray-200 rounded-md text-sm hover:bg-gray-300"
          >
            Refresh
          </button>
        </div>
      </div>
      {loading ? (
        <div className="h-64 flex items-center justify-center">Loading...</div>
      ) : (
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" tick={{ fontSize: 12 }} angle={-45} textAnchor="end" height={60} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="predicted_demand" stroke="#3b82f6" name="Predicted Demand" />
            <Line type="monotone" dataKey="lower_bound" stroke="#9ca3af" name="Lower Bound" strokeDasharray="5 5" />
            <Line type="monotone" dataKey="upper_bound" stroke="#9ca3af" name="Upper Bound" strokeDasharray="5 5" />
          </LineChart>
        </ResponsiveContainer>
      )}
    </div>
  );
};

export default MarketTrendsChart;