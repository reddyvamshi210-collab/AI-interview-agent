import streamlit as st
from services.llm_service import get_llm_response
from utils.helpers import format_response

st.set_page_config(page_title="AI Interview Assistant")

st.title("AI Technical Interview Assistant")

query = st.text_area("Ask your question")

if st.button("Get Answer"):
    if query:
        with st.spinner("Thinking..."):
            response = get_llm_response(query)
            formatted = format_response(response)
            st.write(formatted)