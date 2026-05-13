
 LegalDoc AI - Document-Based AI Question Answering System

LegalDoc AI is an AI-based document question answering system where users can upload documents and ask questions from the document content.

 Tech Stack
- Python
- Flask
- FAISS
- SentenceTransformers
- REST APIs
- LLM API

Features
- Document upload
- Text chunking
- Embedding generation
- FAISS-based vector search
- Context-based answer generation using LLM
- REST API endpoints for upload and question answering

 My Role
I designed the complete RAG workflow, including document processing, embedding generation, vector search, context retrieval, and LLM-based answer generation.

 Challenge Faced
The main challenge was making the system answer from the document context instead of giving random general answers. I improved this by retrieving relevant document chunks first and passing them as context to the LLM.

 What I Learned
- How RAG workflow works
- How embeddings convert text into numerical form
- How FAISS helps in fast similarity search
- How LLM output becomes better when proper context is provided
