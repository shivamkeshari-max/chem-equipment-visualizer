import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './Statistics.css';

function Statistics({ dataset }) {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchStatistics();
  }, [dataset]);

  const fetchStatistics = async () => {
    try {
      setLoading(true);
      const response = await axios.get(
        `http://localhost:8000/api/datasets/${dataset.id}/statistics/`
      );
      setStats(response.data);
    } catch (err) {
      console.error('Failed to fetch statistics:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading || !stats) {
    return <div className="loading">Loading statistics...</div>;
  }

  return (
    <div className="statistics-panel">
      <h2>Dataset Statistics: {stats.dataset_name}</h2>
      
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">📊</div>
          <div className="stat-content">
            <h4>Total Equipment</h4>
            <p className="stat-value">{stats.total_equipment}</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">💨</div>
          <div className="stat-content">
            <h4>Avg Flowrate</h4>
            <p className="stat-value">{stats.avg_flowrate.toFixed(2)}</p>
            <small>Min: {stats.flowrate_stats.min.toFixed(2)} | Max: {stats.flowrate_stats.max.toFixed(2)}</small>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">⚡</div>
          <div className="stat-content">
            <h4>Avg Pressure</h4>
            <p className="stat-value">{stats.avg_pressure.toFixed(2)}</p>
            <small>Min: {stats.pressure_stats.min.toFixed(2)} | Max: {stats.pressure_stats.max.toFixed(2)}</small>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">🌡️</div>
          <div className="stat-content">
            <h4>Avg Temperature</h4>
            <p className="stat-value">{stats.avg_temperature.toFixed(2)}</p>
            <small>Min: {stats.temperature_stats.min.toFixed(2)} | Max: {stats.temperature_stats.max.toFixed(2)}</small>
          </div>
        </div>
      </div>

      <div className="equipment-types">
        <h3>Equipment Types Distribution</h3>
        <div className="type-list">
          {Object.entries(stats.equipment_types).map(([type, count]) => (
            <div key={type} className="type-item">
              <span className="type-name">{type}</span>
              <span className="type-count">{count}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Statistics;
