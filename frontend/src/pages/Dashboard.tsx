import React from 'react';
import DashboardMetrics from '../components/DashboardMetrics';
import PricingCalculator from '../components/PricingCalculator';
import MarketTrendsChart from '../components/MarketTrendsChart';

const Dashboard: React.FC = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Pricing Intelligence Dashboard</h1>
          <p className="text-gray-500 mt-1">ML-powered pricing & demand forecasting for refurbished electronics</p>
        </header>
        
        <DashboardMetrics />
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <PricingCalculator />
          <MarketTrendsChart />
        </div>
      </div>
    </div>
  );
};

export default Dashboard;