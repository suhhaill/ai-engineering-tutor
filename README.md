# ⚡ AI Engineering Tutor

A Retrieval-Augmented Generation (RAG) based electronics learning assistant that answers engineering questions using information retrieved from an engineering document.

## 🎯 Project Overview

AI Engineering Tutor is an AI-powered learning assistant designed for electronics and ECE students.

Instead of asking an AI model to answer entirely from its general knowledge, the system first searches an engineering document for relevant information and then provides the retrieved information to the AI model as context.

This creates a more grounded question-answering system where responses are based on the information available in the provided engineering document.

## 🚀 Features

* Ask electronics-related questions
* Semantic search using text embeddings
* Local vector database using ChromaDB
* Retrieval-Augmented Generation (RAG)
* Answers generated using retrieved document context
* Source information displayed with answers
* Detects when the document does not contain enough information
* Interactive Streamlit user interface
* Local embedding model using Sentence Transformers
* OpenRouter API integration
* Persistent local vector database

## 🧠 How It Works

```text
                 User Question
                       │
                       ▼
              Sentence Transformer
                       │
                       ▼
               Question Embedding
                       │
                       ▼
                 ChromaDB Search
                       │
                       ▼
              Relevant PDF Chunks
                       │
                       ▼
                  RAG Prompt
                       │
                       ▼
                OpenRouter LLM
                       │
                       ▼
                 Grounded Answer
                       │
                       ▼
                Source Information
```

## 🔍 RAG Pipeline

The project follows these main stages:

### 1. Document Extraction

The engineering PDF is processed using PyMuPDF.

```text
electronics.pdf
      ↓
PyMuPDF
      ↓
Extracted text
```

### 2. Text Chunking

The extracted document text is divided into smaller chunks so that relevant sections can be retrieved efficiently.

### 3. Embeddings

Each text chunk is converted into a numerical vector using the local Sentence Transformers model:

```text
all-MiniLM-L6-v2
```

The embedding model converts text into 384-dimensional vectors.

### 4. Vector Database

The generated embeddings are stored locally using ChromaDB.

```text
Text Chunks
     ↓
Embeddings
     ↓
ChromaDB
```

### 5. Semantic Retrieval

When the user asks a question, the question is also converted into an embedding.

ChromaDB then searches for the most semantically relevant document chunks.

### 6. RAG Generation

The retrieved chunks are inserted into a prompt and sent to the LLM through OpenRouter.

The model is instructed to answer using only the retrieved context.

### 7. Source Information

The application displays the retrieved document information along with the generated answer so the user can understand where the answer came from.

## 🖥️ User Interface

The application uses Streamlit to provide an interactive chat-style interface.

The interface includes:

* Project title and description
* Electronics question input
* AI-generated answers
* Conversation history
* Retrieved source information
* Document-grounded responses

## 🛠️ Technologies Used

* Python
* Streamlit
* PyMuPDF
* Sentence Transformers
* ChromaDB
* OpenRouter API
* OpenAI Python SDK
* RAG
* Semantic Search
* Vector Embeddings

## 📁 Project Structure

```text
AI Engineering Tutor/
│
├── app.py
├── ui.py
├── rag.py
├── search.py
├── pdf_reader.py
├── embeddings.py
├── vector_db.py
│
├── electronics.pdf
├── README.md
├── .gitignore
│
└── chroma_db/
```

## 📄 File Responsibilities

### `app.py`

Main application entry point and project configuration.

### `ui.py`

Contains the Streamlit user interface and chat experience.

### `rag.py`

Implements the Retrieval-Augmented Generation pipeline and communicates with the LLM.

### `search.py`

Handles semantic searching and retrieval from the vector database.

### `pdf_reader.py`

Extracts text from the engineering PDF.

### `embeddings.py`

Generates vector embeddings using Sentence Transformers.

### `vector_db.py`

Creates and stores document embeddings in the local ChromaDB database.

### `electronics.pdf`

Engineering knowledge document used as the source for the current RAG system.

## ▶️ How to Run

### 1. Install Python

Python 3.10+ is recommended.

### 2. Install Dependencies

Install the required packages using pip.

```bash
pip install streamlit pymupdf chromadb sentence-transformers openai python-dotenv
```

### 3. Configure the API Key

Create a `.env` file in the project directory.

```text
OPENROUTER_API_KEY=your_api_key_here
```

Do not share or publish your API key.

### 4. Prepare the Vector Database

Run the vector database creation script:

```bash
python vector_db.py
```

This processes the document, creates embeddings, and stores them in ChromaDB.

### 5. Start the Application

Run:

```bash
streamlit run ui.py
```

Streamlit will provide a local URL that can be opened in a web browser.

## 💡 Example Questions

The tutor can answer questions related to the information contained in the engineering document.

Example questions:

```text
What is a MOSFET?

Why does a MOSFET act as a switch?

What are the terminals of a MOSFET?

What is threshold voltage?

What is RDS(on)?
```

If the requested information is not available in the document, the system is designed to respond:

```text
The provided document does not contain enough information.
```

## 🔒 Security

Sensitive information is not included in the GitHub repository.

The `.gitignore` file excludes:

```text
.env
__pycache__/
chroma_db/
*.pyc
```

The `.env` file contains the private OpenRouter API key and must never be uploaded to GitHub.

## 📊 Project Architecture

```text
                 ┌──────────────────┐
                 │  Engineering PDF │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   PDF Reader     │
                 │   (PyMuPDF)      │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ Text Chunking    │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ Sentence        │
                 │ Transformers    │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │    ChromaDB      │
                 │  Vector Store    │
                 └────────┬─────────┘
                          │
                          │
User Question ────────────┤
                          ▼
                 ┌──────────────────┐
                 │ Semantic Search  │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ Retrieved        │
                 │ Context          │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   RAG Prompt     │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ OpenRouter LLM   │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ Grounded Answer  │
                 └──────────────────┘
```

## 🧪 What This Project Demonstrates

This project demonstrates practical implementation of:

* Document processing
* Text extraction
* Text chunking
* Vector embeddings
* Semantic search
* Vector databases
* Retrieval-Augmented Generation
* LLM integration
* Prompt engineering
* Source-grounded AI responses
* Streamlit application development
* API integration
* Basic AI application architecture

## 🚧 Current Limitations

The current version uses a single engineering PDF as its knowledge source.

The PDF needs to be processed into the local vector database before the application can retrieve information from it.

The system intentionally limits answers to the retrieved document context rather than allowing unrestricted general-knowledge answers.

## 🔮 Future Improvements

Possible future improvements include:

* Support for changing the knowledge PDF
* Multi-PDF knowledge bases
* PDF upload directly through the UI
* Improved source citations
* Page-number-based source references
* Conversation memory
* Better document management
* Improved retrieval techniques
* Authentication
* Cloud deployment

## 🎓 Project Goal

The goal of AI Engineering Tutor is to demonstrate how modern AI techniques can be combined with engineering knowledge to create a practical educational assistant.

The project combines document processing, semantic search, vector databases, Retrieval-Augmented Generation, and an interactive user interface into one complete AI application.

## 👨‍💻 Project Status

**Status: Completed — Version 1**

The core RAG pipeline and Streamlit interface are working successfully.

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
ChromaDB
 ↓
Semantic Retrieval
 ↓
RAG
 ↓
OpenRouter
 ↓
AI Answer
 ↓
Source Information
```

---

⭐ Built as a hands-on AI engineering project to understand how RAG systems work from the ground up.
