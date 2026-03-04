from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from google_loader import fetch_google_docs
from langchain_core.documents import Document


def create_vectorstore():

    print("Fetching Google Docs...")
    documents = fetch_google_docs()

    docs = []

    for doc in documents:
        docs.append(
            Document(
                page_content=doc["content"],
                metadata={"source": doc["source"]}
            )
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    texts = splitter.split_documents(docs)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectordb = Chroma.from_documents(
        texts,
        embeddings,
        persist_directory="db"
    )
