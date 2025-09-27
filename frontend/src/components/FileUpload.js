import React, { useState } from 'react';
import axios from 'axios';
import './FileUpload.css';

const FileUpload = ({ onUploadSuccess, onError, setIsLoading }) => {
  const [selectedFile, setSelectedFile] = useState(null);

  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    
    if (!selectedFile) {
      onError('Please select a file to upload');
      return;
    }

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      setIsLoading(true);
      const response = await axios.post('http://localhost:5000/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      });

      if (response.data.success) {
        onUploadSuccess();
      } else {
        onError(response.data.error || 'Failed to process document');
      }
    } catch (error) {
      console.error('Error uploading file:', error);
      onError(error.response?.data?.error || 'Error uploading file. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="file-upload-container">
      <h2>Upload Your Document</h2>
      <p>Upload a PDF, DOCX, TXT, or CSV file to start asking questions about it.</p>
      
      <form onSubmit={handleSubmit} className="upload-form">
        <div className="file-input-container">
          <input 
            type="file" 
            onChange={handleFileChange} 
            accept=".pdf,.docx,.txt,.csv"
            id="file-upload"
            className="file-input"
          />
          <label htmlFor="file-upload" className="file-label">
            {selectedFile ? selectedFile.name : 'Choose a file'}
          </label>
        </div>
        
        <button type="submit" className="upload-button" disabled={!selectedFile}>
          Upload and Process
        </button>
      </form>
      
      <div className="supported-formats">
        <p>Supported formats: PDF, DOCX, TXT, CSV</p>
      </div>
    </div>
  );
};

export default FileUpload;