#%%
# Custom LLM-Powered Chatbot using Phi-3 (Generative AI)
# End-to-end Python code (Load model, Create embeddings, Setup RAG, Build Chatbot)

# -------------------------------------------
# 1. INSTALL LIBRARIES 
# -------------------------------------------
 pip install langchain langchain-community langchain-huggingface chromadb transformers fastapi uvicorn

# -------------------------------------------
# 2. IMPORTS
# -------------------------------------------
from langchain.llms import HuggingFacePipeline
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
import os

# -------------------------------------------
# 3. LOAD PHI-3 MODEL LOCALLY
# -------------------------------------------
model_name = "microsoft/Phi-3-mini-4k-instruct"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

pipe = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=300,
    temperature=0.4
)

llm = HuggingFacePipeline(pipeline=pipe)

# -------------------------------------------
# 4. CREATE EMBEDDINGS MODEL
# -------------------------------------------
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# -------------------------------------------
# 5. CREATE LOCAL VECTOR DATABASE (CHROMA)
# -------------------------------------------
docs_folder = "knowledge_base/"  # put your txt/pdf docs here

vector_db = Chroma.from_texts(
    texts=["This is your custom knowledge base. Add more docs here."],
    embedding=embeddings,
    persist_directory="./chroma_store"
)

# -------------------------------------------
# 6. RAG PIPELINE - MAKE CHATBOT
# -------------------------------------------
retriever = vector_db.as_retriever()
rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff"
)

# -------------------------------------------
# 7. CHAT FUNCTION
# -------------------------------------------
def ask_bot(query):
    response = rag_chain.run(query)
    return response

# -------------------------------------------
# 8. TEST CHATBOT
# -------------------------------------------
if __name__ == "__main__":
    print("Chatbot Ready! Ask anything...\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        answer = ask_bot(user_input)
        print("Bot:", answer)
