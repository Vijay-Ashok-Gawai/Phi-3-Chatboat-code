🚀 Custom LLM-Powered Chatbot using Phi-3 (Generative AI)

A lightweight, fully local Generative AI Chatbot built using Phi-3 Mini, LangChain, ChromaDB, and Python.
This chatbot runs offline, uses RAG (Retrieval-Augmented Generation), and does not require any API key.

✨ Features

🧠 Local LLM using Phi-3 Mini (4K instruct)

🔍 RAG pipeline with ChromaDB

📄 Custom knowledge base using your own text/PDF data

💬 Real-time Q&A from terminal

🪶 Lightweight – works on 8GB RAM laptop

🌐 No API, no cloud, fully offline

🛠 Built using LangChain + HuggingFace + Python

📌 Project Structure
project-folder/
│── chatbot.py
│── requirements.txt
│── knowledge_base/
│      └── your_docs_here.txt
│── chroma_store/   (auto created)
│── README.md

🔧 Installation
1. Clone the repository
git clone https://github.com/YOUR-USERNAME/phi3-chatbot.git
cd phi3-chatbot

2. Install dependencies
pip install -r requirements.txt

3. Download the Phi-3 model (auto-downloads at runtime)

No extra setup needed — 🤝 Hugging Face Transformers will download it automatically.

▶️ Run the Chatbot
python chatbot.py

Example:
You: What is climate change?
Bot: Climate change refers to long-term shifts in temperature and weather patterns...

🧩 How It Works
🟦 1. Load Phi-3 LLM

Using AutoModelForCausalLM + HuggingFace pipeline.

🟩 2. Create Embeddings

Using sentence-transformers/all-MiniLM-L6-v2.

🟨 3. Store Knowledge

ChromaDB stores vectors locally in chroma_store/.

🟧 4. RAG Retrieval

Relevant chunks → LLM → Final Answer.

📚 Add Your Own Knowledge

Place any .txt or .pdf file into:

knowledge_base/


Then re-run the script, and the chatbot will use your custom data.

🛠 Tech Stack

Python, LangChain, HuggingFace, Phi-3, ChromaDB, Transformers, RAG

🤝 Contributing

Pull requests are welcome!
For major changes, please open an issue first.

📄 License

This project uses the MIT License.

⭐ Support

If you like this project, please give it a ⭐ on GitHub — it motivates me to build more cool Generative AI projects!
