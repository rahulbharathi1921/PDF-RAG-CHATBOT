from pathlib import Path

from pdf_rag_chatbot.domain.models import AppConfig


def build_qa_chain(config: AppConfig, pdf_path: Path):
    from langchain.chains import RetrievalQA
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_community.embeddings import HuggingFaceBgeEmbeddings
    from langchain_community.vectorstores import FAISS
    from langchain_openai import OpenAI

    loader = PyPDFLoader(str(pdf_path))
    pages = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.chunk_size,
        chunk_overlap=config.chunk_overlap,
    )
    chunks = splitter.split_documents(pages)

    embeddings = HuggingFaceBgeEmbeddings(model_name=config.embedding_model)
    vectorstore = FAISS.from_documents(chunks, embeddings)
    llm = OpenAI(temperature=config.temperature, openai_api_key=config.openai_api_key)
    return RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever(), return_source_documents=True)

