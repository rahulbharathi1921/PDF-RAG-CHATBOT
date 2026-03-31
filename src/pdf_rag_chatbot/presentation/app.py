import hashlib

import streamlit as st

from pdf_rag_chatbot.application.services import answer_question, prepare_chain
from pdf_rag_chatbot.infrastructure.config import load_config
from pdf_rag_chatbot.infrastructure.storage import cleanup_temp_file, persist_uploaded_pdf


def render_app() -> None:
    st.set_page_config(page_title="PDF RAG Chatbot", layout="wide")
    st.title("PDF RAG Chatbot")

    try:
        config = load_config()
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if uploaded_file:
        file_bytes = uploaded_file.getvalue()
        file_hash = hashlib.sha256(file_bytes).hexdigest()

        if st.session_state.get("current_pdf_hash") != file_hash:
            temp_path = persist_uploaded_pdf(uploaded_file.name, file_bytes)
            try:
                st.session_state.qa_chain = prepare_chain(config, temp_path)
                st.session_state.current_pdf_hash = file_hash
                st.session_state.messages = []
            finally:
                cleanup_temp_file(temp_path)

        for message in st.session_state.messages:
            st.chat_message(message["role"]).markdown(message["content"])

        prompt = st.chat_input("Ask something about the PDF")
        if prompt:
            st.chat_message("user").markdown(prompt)
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.spinner("Thinking..."):
                answer = answer_question(st.session_state.qa_chain, prompt)
            st.chat_message("assistant").markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})


def main() -> None:
    render_app()


if __name__ == "__main__":
    main()

