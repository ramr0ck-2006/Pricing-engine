import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

export interface PriceRequest {
  base_market_price: number;
  condition: 'mint' | 'good' | 'fair';
  battery_health_percentage: number;
  brand_popularity_score: number;
  device_age_months: number;
}

export interface PriceResponse {
  optimal_price: number;
  confidence_interval_lower: number;
  confidence_interval_upper: number;
  depreciation_percentage: number;
  model_version: string;
}

export interface DemandPoint {
  date: string;
  predicted_demand: number;
  lower_bound: number;
  upper_bound: number;
}

export interface DemandResponse {
  device_model: string;
  forecast: DemandPoint[];
}

export interface MetricsResponse {
  predicted_profit_margin: number;
  average_days_to_sell: number;
  high_demand_alerts: number;
}

export const predictPrice = async (data: PriceRequest): Promise<PriceResponse> => {
  const response = await axios.post(`${API_BASE}/predict-price`, data);
  return response.data;
};

export const getForecast = async (deviceModel: string, daysAhead = 30): Promise<DemandResponse> => {
  const response = await axios.get(`${API_BASE}/forecast`, {
    params: { device_model: deviceModel, days_ahead: daysAhead }
  });
  return response.data;
};

export const getMetrics = async (): Promise<MetricsResponse> => {
  const response = await axios.get(`${API_BASE}/inventory-metrics`);
  return response.data;
};