import React, { useState } from 'react';
import { predictPrice, PriceRequest } from '../services/api';

const PricingCalculator: React.FC = () => {
  const [formData, setFormData] = useState<PriceRequest>({
    base_market_price: 799,
    condition: 'mint',
    battery_health_percentage: 95,
    brand_popularity_score: 7.5,
    device_age_months: 12,
  });
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'condition' ? value : parseFloat(value),
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await predictPrice(formData);
      setResult(res);
    } catch (err) {
      console.error(err);
      alert('Prediction failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Pricing Calculator</h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700">Base Market Price ($)</label>
          <input
            type="number"
            name="base_market_price"
            value={formData.base_market_price}
            onChange={handleChange}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            required
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Condition</label>
          <select
            name="condition"
            value={formData.condition}
            onChange={handleChange}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
          >
            <option value="mint">Mint</option>
            <option value="good">Good</option>
            <option value="fair">Fair</option>
          </select>
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Battery Health (%)</label>
          <input
            type="number"
            name="battery_health_percentage"
            value={formData.battery_health_percentage}
            onChange={handleChange}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            min="0"
            max="100"
            required
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Brand Popularity (0-10)</label>
          <input
            type="number"
            name="brand_popularity_score"
            value={formData.brand_popularity_score}
            onChange={handleChange}
            step="0.1"
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            min="0"
            max="10"
            required
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Device Age (months)</label>
          <input
            type="number"
            name="device_age_months"
            value={formData.device_age_months}
            onChange={handleChange}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            min="0"
            required
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 transition disabled:opacity-50"
        >
          {loading ? 'Calculating...' : 'Get Price Recommendation'}
        </button>
      </form>
      {result && (
        <div className="mt-6 p-4 bg-gray-50 rounded-lg">
          <h3 className="font-semibold text-gray-800">Optimal Price</h3>
          <p className="text-2xl font-bold text-blue-600">${result.optimal_price}</p>
          <p className="text-sm text-gray-500">Confidence: ${result.confidence_interval_lower} - ${result.confidence_interval_upper}</p>
          <p className="text-sm text-gray-500">Depreciation: {result.depreciation_percentage}%</p>
          <p className="text-xs text-gray-400 mt-2">Model: {result.model_version}</p>
        </div>
      )}
    </div>
  );
};

export default PricingCalculator;