import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line, Bar, Pie } from 'react-chartjs-2';
import './Charts.css';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend
);

function Charts({ dataset }) {
  if (!dataset || !dataset.equipment || dataset.equipment.length === 0) {
    return <div>No data available for charts</div>;
  }

  const equipmentNames = dataset.equipment.map((e) => e.name);
  const flowrateData = dataset.equipment.map((e) => e.flowrate);
  const pressureData = dataset.equipment.map((e) => e.pressure);
  const temperatureData = dataset.equipment.map((e) => e.temperature);

  const typeDistribution = {};
  dataset.equipment.forEach((e) => {
    typeDistribution[e.equipment_type] = (typeDistribution[e.equipment_type] || 0) + 1;
  });

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        font: {
          size: 14,
        },
      },
    },
  };

  const flowrateChartData = {
    labels: equipmentNames,
    datasets: [
      {
        label: 'Flowrate',
        data: flowrateData,
        borderColor: '#667eea',
        backgroundColor: 'rgba(102, 126, 234, 0.1)',
        borderWidth: 2,
        fill: true,
        tension: 0.4,
      },
    ],
  };

  const pressureChartData = {
    labels: equipmentNames,
    datasets: [
      {
        label: 'Pressure',
        data: pressureData,
        backgroundColor: '#764ba2',
        borderColor: '#764ba2',
        borderWidth: 1,
      },
    ],
  };

  const temperatureChartData = {
    labels: equipmentNames,
    datasets: [
      {
        label: 'Temperature',
        data: temperatureData,
        backgroundColor: '#f093fb',
        borderColor: '#f093fb',
        borderWidth: 1,
      },
    ],
  };

  const distributionChartData = {
    labels: Object.keys(typeDistribution),
    datasets: [
      {
        data: Object.values(typeDistribution),
        backgroundColor: [
          '#667eea',
          '#764ba2',
          '#f093fb',
          '#4d96ff',
          '#ff6b9d',
          '#ffa500',
        ],
        borderColor: '#fff',
        borderWidth: 2,
      },
    ],
  };

  return (
    <div className="charts-container">
      <div className="chart-wrapper">
        <div className="chart-content">
          <h3>Flowrate Trend</h3>
          <Line data={flowrateChartData} options={chartOptions} />
        </div>
      </div>

      <div className="chart-wrapper">
        <div className="chart-content">
          <h3>Pressure by Equipment</h3>
          <Bar data={pressureChartData} options={chartOptions} />
        </div>
      </div>

      <div className="chart-wrapper">
        <div className="chart-content">
          <h3>Temperature by Equipment</h3>
          <Bar data={temperatureChartData} options={chartOptions} />
        </div>
      </div>

      <div className="chart-wrapper">
        <div className="chart-content">
          <h3>Equipment Type Distribution</h3>
          <Pie data={distributionChartData} options={chartOptions} />
        </div>
      </div>
    </div>
  );
}

export default Charts;
