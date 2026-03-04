from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.chat_models import ChatOllama


def ask_question(question):

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectordb = Chroma(
        persist_directory="db",
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 2}
    )

    docs = retriever.invoke(question)

    context = "\n\n".join([doc.page_content for doc in docs])

    sources = list(set(
        doc.metadata.get("source", "Unknown Document")
        for doc in docs
    ))

    prompt = (
        "Answer the question based only on the context below.\n\n"
        f"Context:\n{context}\n\n"
        f"Question:\n{question}"
    )

    llm = ChatOllama(model="phi3")

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": sources
    } 