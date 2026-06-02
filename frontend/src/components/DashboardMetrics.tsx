import React, { useEffect, useState } from 'react';
import { getMetrics, MetricsResponse } from '../services/api';

const DashboardMetrics: React.FC = () => {
  const [metrics, setMetrics] = useState<MetricsResponse | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const data = await getMetrics();
        setMetrics(data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchMetrics();
    const interval = setInterval(fetchMetrics, 30000); // refresh every 30s
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">Loading metrics...</div>;
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
      <div className="bg-white rounded-xl shadow-sm p-6">
        <h3 className="text-sm font-medium text-gray-500">Predicted Profit Margin</h3>
        <p className="text-2xl font-bold text-green-600">{metrics?.predicted_profit_margin}%</p>
      </div>
      <div className="bg-white rounded-xl shadow-sm p-6">
        <h3 className="text-sm font-medium text-gray-500">Average Days to Sell</h3>
        <p className="text-2xl font-bold text-orange-600">{metrics?.average_days_to_sell} days</p>
      </div>
      <div className="bg-white rounded-xl shadow-sm p-6">
        <h3 className="text-sm font-medium text-gray-500">High Demand Alerts</h3>
        <p className="text-2xl font-bold text-red-600">{metrics?.high_demand_alerts}</p>
      </div>
    </div>
  );
};

export default DashboardMetrics;