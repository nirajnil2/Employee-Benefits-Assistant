import time

import streamlit as st
from dotenv import load_dotenv
from google import genai

from app.llm import generate
from app.logger import log_query
from app.search import Index
from app.validate import check

load_dotenv()
st.title("Employee Benefits Assistant")
st.caption("Prototype: use test questions only. Questions are logged.")


@st.cache_resource
def get_index():
    return Index(genai.Client())


with st.form("ask"):
    question = st.text_input("Your question", max_chars=500)
    asked = st.form_submit_button("Ask question")

if asked and len(question.strip()) >= 3:
    start, status = time.time(), "error"
    try:
        with st.spinner("Searching the handbook..."):
            index = get_index()
            chunks = index.search(question)
            result = generate(index.client, question, chunks)
        status, text, ids = check(result.found, result.answer, result.sources, len(chunks))
        st.write(text)
        if status == "ok":
            st.info(f"Eligibility: {result.eligibility}")
        for i in ids:
            with st.expander(f"Source: {chunks[i - 1]['source']}"):
                st.write(chunks[i - 1]["text"])
    except Exception as e:
        st.error(f"Request failed: {e}")
    finally:
        log_query(question, status, time.time() - start)