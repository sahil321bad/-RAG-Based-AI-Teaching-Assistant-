# 🤖 AI Teaching Assistant — RAG

> 🎓 An AI-powered teaching assistant that allows you to ask questions about your own educational videos and learning material using **Retrieval-Augmented Generation (RAG)**.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![RAG](https://img.shields.io/badge/RAG-AI-purple?style=for-the-badge)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-ML-orange?style=for-the-badge)
![LLM](https://img.shields.io/badge/LLM-AI-green?style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github)

---

## 📌 About The Project

The **AI Teaching Assistant** is a RAG-based system that allows users to ask questions about their own educational videos.

Instead of manually watching hours of lectures, the system:

🎥 Processes videos  
⬇️  
🎵 Converts them to audio  
⬇️  
📝 Converts audio into text  
⬇️  
✂️ Splits text into chunks  
⬇️  
🧠 Generates embeddings  
⬇️  
🔎 Finds relevant information  
⬇️  
🤖 Sends the context to an LLM  
⬇️  
💬 Generates an answer

---

# 🧠 How RAG Works

```mermaid
flowchart TD

A["🎥 Educational Videos"] --> B["🎵 Video → MP3"]

B --> C["🎙️ Speech-to-Text"]

C --> D["📄 JSON Transcripts"]

D --> E["✂️ Text Chunking"]

E --> F["🧠 Generate Embeddings"]

F --> G["📦 Joblib Vector Store"]

H["👤 User Question"] --> I["🔎 Similarity Search"]

G --> I

I --> J["📚 Relevant Context"]

J --> K["🤖 Large Language Model"]

K --> L["💬 AI Teaching Assistant"]
