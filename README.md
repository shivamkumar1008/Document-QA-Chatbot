# RAG Document Question Answering System

This project implements a Retrieval-Augmented Generation (RAG) system that allows users to upload documents and ask questions about them. The system uses LangChain and HuggingFace models to process documents and generate answers based on the document content.

## Project Structure

- `RAG.py`: Backend Flask API that handles document processing and question answering
- `frontend/`: React frontend application for user interaction

## Setup Instructions

### Backend Setup

1. Install the required Python packages:

```bash
pip install -r requirements.txt
```

2. Run the Flask backend:

```bash
python RAG.py
```

The backend will start on http://localhost:5000

### Frontend Setup

1. Navigate to the frontend directory:

```bash
cd frontend
```

2. Install the required npm packages:

```bash
npm install
```

3. Start the React development server:

```bash
npm start
```

The frontend will start on http://localhost:3000

## How to Use

1. Open the application in your browser at http://localhost:3000
2. Upload a document (PDF, DOCX, TXT, or CSV)
3. Wait for the document to be processed
4. Start asking questions about the document content
5. The system will retrieve relevant information from the document and generate answers

## Features

- Document upload and processing
- Question answering based on document content
- Support for multiple file formats (PDF, DOCX, TXT, CSV)
- Real-time chat interface

## Technologies Used

- **Backend**: Python, Flask, LangChain, HuggingFace
- **Frontend**: React, Axios
- **Document Processing**: PyPDF, Docx2txt
- **Vector Database**: Chroma