# YouTube AI Assistant (RAG)

A Retrieval-Augmented Generation (RAG) application built using **LangChain**, **FAISS**, **Ollama Embeddings**, **OmniRoute (OpenAI-compatible API)**, and **Streamlit**.

The application allows users to:

* Enter a YouTube video URL
* Automatically fetch the transcript
* Split the transcript into chunks
* Generate embeddings
* Store embeddings in a FAISS vector database
* Ask questions about the video
* Receive answers generated using an LLM based only on the retrieved transcript

---

# Tech Stack

* Python 3.10+
* LangChain
* Streamlit
* FAISS
* Ollama Embeddings
* OmniRoute (OpenAI-compatible endpoint)
* YouTube Transcript API

---

# Project Structure

```
project/
│
├── main.py                  # Streamlit application
├── langchain_helper.py      # LangChain helper functions
├── requirements.txt
├── README.md
├── .env
└── .venv/
```

---

# Features

* YouTube transcript loader
* Recursive text splitting
* Vector database using FAISS
* Local embeddings using Ollama
* RAG-based question answering
* Streamlit user interface

---

# Prerequisites

Install:

* Python 3.10 or newer
* Git (optional)
* Ollama

---

# Step 1: Clone the Project

```bash
git clone <repository-url>
cd <repository-name>
```

or simply open the project folder if it already exists.

---

# Step 2: Create a Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

---

# Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Step 4: Install Ollama

Download Ollama from:

https://ollama.com/download

Install it normally.

---

# Step 5: Start the Ollama Server

Open a terminal and run:

```bash
ollama serve
```

Leave this terminal running.

---

# Step 6: Download the Embedding Model

Open another terminal and run:

```bash
ollama pull nomic-embed-text
```

Verify installation:

```bash
ollama list
```

You should see:

```
nomic-embed-text
```

---

# Step 7: Create a .env File

Create a `.env` file in the project root.

Example:

```
OPENAI_API_KEY=your_api_key
```

If using OmniRoute through `base_url`, ensure your API key and endpoint are configured correctly in the code.

---

# Step 8: Start the Streamlit Application

```bash
streamlit run main.py
```

---

# Step 9: Use the Application

1. Paste a YouTube video URL.
2. Enter your question.
3. Click **Submit**.
4. Wait while:

   * Transcript is downloaded
   * Text is split into chunks
   * Embeddings are created
   * FAISS indexes the documents
   * Relevant chunks are retrieved
   * The LLM generates an answer

---

# Workflow

```
YouTube URL
      │
      ▼
Transcript Loader
      │
      ▼
Text Splitter
      │
      ▼
Ollama Embeddings
      │
      ▼
FAISS Vector Store
      │
      ▼
Similarity Search
      │
      ▼
Prompt Template
      │
      ▼
OmniRoute LLM
      │
      ▼
Final Answer
```

---

# Notes

* Ensure the Ollama server is running before starting the application.
* Download the `nomic-embed-text` model only once.
* Some YouTube videos may not expose transcripts or may block transcript requests.
* Answers are generated only from the retrieved transcript context.

---

# Future Improvements

* Chat history
* Conversational memory
* Source citations
* PDF support
* Website support
* ChromaDB/Qdrant integration
* Multi-document RAG
* Streaming responses
* LangGraph agent support

---

# Author

Deepanshu Birkhani
