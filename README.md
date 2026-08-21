# 🤖 AI Teaching Assistant — RAG

> 🎓 An AI-powered teaching assistant that lets you ask questions about
> your own collection of educational videos.

---

## 🚀 How It Works

Videos
   ↓
🎥 Video → MP3
   ↓
🎵 MP3 → JSON
   ↓
📝 JSON → Chunks
   ↓
🧠 Embeddings
   ↓
📦 Joblib Vector Database
   ↓
🔎 Retrieve Relevant Content
   ↓
🤖 LLM
   ↓
💬 AI Answer

---

## 🧠 RAG Architecture

```mermaid
flowchart TD
    A["🎥 Video Files"] --> B["🎵 Convert to MP3"]
    B --> C["📝 Speech-to-Text"]
    C --> D["📄 JSON Files"]
    D --> E["✂️ Chunking"]
    E --> F["🧠 Generate Embeddings"]
    F --> G["📦 Joblib Vector Store"]

    H["👤 User Question"] --> I["🔎 Similarity Search"]
    G --> I
    I --> J["📚 Relevant Context"]
    J --> K["🤖 LLM"]
    K --> L["💬 AI Teaching Assistant"]
