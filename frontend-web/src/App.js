import React, { useState, useEffect } from 'react';
import axios from 'axios';
import DataTable from './components/DataTable';
import Charts from './components/Charts';
import FileUpload from './components/FileUpload';
import Statistics from './components/Statistics';
import './App.css';

function App() {
  const [datasets, setDatasets] = useState([]);
  const [currentDataset, setCurrentDataset] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const API_BASE_URL = 'http://localhost:8000/api';

  useEffect(() => {
    fetchDatasets();
  }, []);

  const fetchDatasets = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE_URL}/datasets/list_all/`);
      setDatasets(response.data);
      if (response.data.length > 0) {
        setCurrentDataset(response.data[0]);
      }
      setError(null);
    } catch (err) {
      setError('Failed to fetch datasets: ' + err.message);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (file) => {
    try {
      setLoading(true);
      const formData = new FormData();
      formData.append('file', file);
      formData.append('name', file.name.replace('.csv', ''));

      const response = await axios.post(
        `${API_BASE_URL}/datasets/upload_csv/`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        }
      );

      setCurrentDataset(response.data);
      await fetchDatasets();
      setError(null);
    } catch (err) {
      setError('Failed to upload file: ' + (err.response?.data?.error || err.message));
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleDatasetSelect = (dataset) => {
    setCurrentDataset(dataset);
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>🧪 Chemical Equipment Parameter Visualizer</h1>
        <p>Web Application</p>
      </header>

      <div className="app-container">
        <aside className="sidebar">
          <FileUpload onFileUpload={handleFileUpload} disabled={loading} />
          
          <div className="datasets-panel">
            <h3>Recent Datasets</h3>
            {datasets.length === 0 ? (
              <p className="no-data">No datasets uploaded yet</p>
            ) : (
              <ul className="dataset-list">
                {datasets.map((dataset) => (
                  <li
                    key={dataset.id}
                    className={`dataset-item ${currentDataset?.id === dataset.id ? 'active' : ''}`}
                    onClick={() => handleDatasetSelect(dataset)}
                  >
                    <strong>{dataset.name}</strong>
                    <small>{new Date(dataset.uploaded_at).toLocaleDateString()}</small>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </aside>

        <main className="main-content">
          {error && <div className="error-message">{error}</div>}
          {loading && <div className="loading">Loading...</div>}

          {currentDataset && (
            <>
              <Statistics dataset={currentDataset} />
              <Charts dataset={currentDataset} />
              <DataTable equipment={currentDataset.equipment} />
            </>
          )}

          {!currentDataset && !loading && (
            <div className="empty-state">
              <h2>No Data Available</h2>
              <p>Upload a CSV file to get started. The file should contain the following columns:</p>
              <ul>
                <li>Equipment Name</li>
                <li>Type</li>
                <li>Flowrate</li>
                <li>Pressure</li>
                <li>Temperature</li>
              </ul>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
