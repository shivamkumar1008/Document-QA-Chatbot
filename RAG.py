from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint, HuggingFaceEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader, CSVLoader, TextLoader, Docx2txtLoader, GitLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.prompts import PromptTemplate
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
CORS(app)

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    temperature=0.5   
)

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
model = ChatHuggingFace(llm=llm)

# Initialize DB as None, will be set after document upload
DB = None

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=100
)

prompt = PromptTemplate(template=""" You are the the helpful Assistant.
                      Now I have Giving you a Content.chat only on basis of this content. \n
                      {Content}.
                      Only use this Content for Chatting and Do noT respond outside this content 
                      if data is not present in content reply. not Know .
                      
                      {Question}
                      """,
                      input_variables=["Content", "Question"]
                      )

@app.route('/upload', methods=['POST'])
def upload_document():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file'] 
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    # Save the uploaded file temporarily
    file_path = os.path.join('uploads', file.filename)
    os.makedirs('uploads', exist_ok=True)
    file.save(file_path)
    
    # Process the document
    global DB
    try:
        if file_path.endswith('.pdf'):
            loader = PyPDFLoader(file_path)
        elif file_path.endswith('.docx'):
            loader = Docx2txtLoader(file_path)
        elif file_path.endswith('.txt'):
            loader = TextLoader(file_path)
        elif file_path.endswith('.csv'):
            loader = CSVLoader(file_path)
        else:
            return jsonify({'error': 'Unsupported file format'}), 400
        
        docs = loader.load()
        docs = text_splitter.split_documents(docs)
        DB = Chroma.from_documents(docs, embedding)
        return jsonify({'success': True, 'message': 'Document processed successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/query', methods=['POST'])
def query_document():
    if not DB:
        return jsonify({'error': 'No document has been processed yet'}), 400
    
    data = request.json
    if not data or 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400
    
    question = data['question']
    try:
        content = DB.max_marginal_relevance_search(question, k=10, fetch_k=10)
        p = prompt.invoke({
            "Content": content,
            "Question": question
        })
        result = model.invoke(p)
        return jsonify({'answer': result.content})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
        

    