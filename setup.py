import os

# Create uploads directory for storing uploaded files temporarily
if not os.path.exists('uploads'):
    os.makedirs('uploads')
    print("Created 'uploads' directory for storing uploaded files.")
else:
    print("'uploads' directory already exists.")

print("\nSetup complete! Follow these steps to run the application:")
print("\n1. Install backend dependencies:")
print("   pip install -r requirments.txt")
print("\n2. Start the backend server:")
print("   python RAG.py")
print("\n3. In a new terminal, navigate to the frontend directory:")
print("   cd frontend")
print("\n4. Install frontend dependencies:")
print("   npm install")
print("\n5. Start the frontend development server:")
print("   npm start")
print("\nThe application will be available at http://localhost:3000")