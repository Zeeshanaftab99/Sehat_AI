from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import os

VECTORSTORE_DIR = "./vectorstore"
KNOWLEDGE_BASE_DIR = "./knowledge_base"

def get_embeddings():
    """Load the embedding model"""
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

def build_knowledge_base():
    """Load PDFs, chunk them, embed and store in ChromaDB"""
    print("📚 Loading medical documents...")
    docs = []

    for file in os.listdir(KNOWLEDGE_BASE_DIR):
        if file.endswith(".pdf"):
            path = os.path.join(KNOWLEDGE_BASE_DIR, file)
            loader = PyMuPDFLoader(path)
            docs.extend(loader.load())
            print(f"✅ Loaded: {file}")

    print(f"📄 Total pages loaded: {len(docs)}")

    # Chunk
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)
    print(f"🔪 Total chunks created: {len(chunks)}")

    # Embed and store
    embeddings = get_embeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=VECTORSTORE_DIR
    )
    print("✅ Knowledge base built and saved successfully!")
    return vectorstore

def load_vectorstore():
    """Load existing vectorstore from disk"""
    embeddings = get_embeddings()
    vectorstore = Chroma(
        persist_directory=VECTORSTORE_DIR,
        embedding_function=embeddings
    )
    return vectorstore

def retrieve_context(query: str, k: int = 4) -> str:
    """Retrieve relevant chunks for a given query"""
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": k}
    )
    docs = retriever.invoke(query)
    context = "\n\n".join([d.page_content for d in docs])
    return context