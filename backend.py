
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
import os
# LOAD & SPLIT PDF
loader = PyPDFLoader("historical_figures.pdf")
documents = loader.load()

splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=30)
chunks = splitter.split_documents(documents)

# VECTOR STORE
embedding_model = OllamaEmbeddings(model="granite-embedding:latest")

vectorstore = Chroma(
    collection_name="historical_figures",
    embedding_function=embedding_model
)

vectorstore.add_documents(chunks)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# LLM (Llama3.2:latest)
llm = ChatOllama(model="llama3.2:latest")

# PROMPT TEMPLATE
prompt_template = """
You are HistoryBot, an expert on historical figures.
Answer only using the context below.
If the answer is not found, say:
"I don't know that from the documents."

Context:
{context}

Question:
{question}

Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=prompt_template
)

# MAIN CHAT FUNCTION USED BY UI
def chat_with_bot(user_input: str) -> str:
    docs = retriever.invoke(user_input)
    context = "\n\n".join([d.page_content for d in docs])
    final_prompt = prompt.format(context=context, question=user_input)
    response = llm.invoke(final_prompt)
    return response.content

def clear_history():
    return ""
