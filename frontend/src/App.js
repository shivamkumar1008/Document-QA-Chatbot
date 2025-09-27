import React, { useState } from 'react';
import './App.css';
import FileUpload from './components/FileUpload';
import ChatInterface from './components/ChatInterface';

function App() {
  const [isFileUploaded, setIsFileUploaded] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileUploadSuccess = () => {
    setIsFileUploaded(true);
    setError('');
  };

  const handleError = (errorMessage) => {
    setError(errorMessage);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>RAG Document Question Answering System</h1>
      </header>
      <main>
        {!isFileUploaded ? (
          <FileUpload 
            onUploadSuccess={handleFileUploadSuccess} 
            onError={handleError}
            setIsLoading={setIsLoading}
          />
        ) : (
          <ChatInterface />
        )}
        {isLoading && <div className="loading">Processing document...</div>}
        {error && <div className="error">{error}</div>}
      </main>
      <footer>
        <p>Powered by LangChain and HuggingFace</p>
      </footer>
    </div>
  );
}

export default App;