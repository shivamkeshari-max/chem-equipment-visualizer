import React from 'react';
import { useDropzone } from 'react-dropzone';
import './FileUpload.css';

function FileUpload({ onFileUpload, disabled }) {
  const onDrop = (acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      onFileUpload(acceptedFiles[0]);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/csv': ['.csv'],
    },
    disabled,
    maxFiles: 1,
  });

  return (
    <div
      {...getRootProps()}
      className={`file-upload ${isDragActive ? 'active' : ''} ${disabled ? 'disabled' : ''}`}
    >
      <input {...getInputProps()} />
      <div className="upload-icon">📁</div>
      <h3>Upload CSV File</h3>
      {isDragActive ? (
        <p>Drop the CSV file here...</p>
      ) : (
        <p>Drag & drop a CSV file here, or click to select</p>
      )}
      <small>Supported format: .csv</small>
    </div>
  );
}

export default FileUpload;
