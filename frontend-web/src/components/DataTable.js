import React, { useState } from 'react';
import './DataTable.css';

function DataTable({ equipment }) {
  const [sortKey, setSortKey] = useState('name');
  const [sortOrder, setSortOrder] = useState('asc');

  if (!equipment || equipment.length === 0) {
    return <div>No equipment data available</div>;
  }

  const sortedEquipment = [...equipment].sort((a, b) => {
    const aValue = a[sortKey];
    const bValue = b[sortKey];

    if (typeof aValue === 'string') {
      return sortOrder === 'asc'
        ? aValue.localeCompare(bValue)
        : bValue.localeCompare(aValue);
    }

    return sortOrder === 'asc' ? aValue - bValue : bValue - aValue;
  });

  const handleSort = (key) => {
    if (sortKey === key) {
      setSortOrder(sortOrder === 'asc' ? 'desc' : 'asc');
    } else {
      setSortKey(key);
      setSortOrder('asc');
    }
  };

  const SortIcon = ({ column }) => {
    if (sortKey !== column) return ' ⇅';
    return sortOrder === 'asc' ? ' ↑' : ' ↓';
  };

  return (
    <div className="data-table-container">
      <h2>Equipment Details</h2>
      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th onClick={() => handleSort('name')} className="sortable">
                Equipment Name <SortIcon column="name" />
              </th>
              <th onClick={() => handleSort('equipment_type')} className="sortable">
                Type <SortIcon column="equipment_type" />
              </th>
              <th onClick={() => handleSort('flowrate')} className="sortable">
                Flowrate <SortIcon column="flowrate" />
              </th>
              <th onClick={() => handleSort('pressure')} className="sortable">
                Pressure <SortIcon column="pressure" />
              </th>
              <th onClick={() => handleSort('temperature')} className="sortable">
                Temperature <SortIcon column="temperature" />
              </th>
            </tr>
          </thead>
          <tbody>
            {sortedEquipment.map((item, index) => (
              <tr key={item.id} className={index % 2 === 0 ? 'even' : 'odd'}>
                <td>{item.name}</td>
                <td>
                  <span className="type-badge">{item.equipment_type}</span>
                </td>
                <td className="numeric">{item.flowrate.toFixed(2)}</td>
                <td className="numeric">{item.pressure.toFixed(2)}</td>
                <td className="numeric">{item.temperature.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default DataTable;
