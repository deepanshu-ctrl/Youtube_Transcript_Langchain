import streamlit as st
import langchain_helper as lch
import textwrap

st.title("youtube assistant")
with st.sidebar:
    with st.form(key="my_form"):
        video_url=st.sidebar.text_area(label="enter video url", max_chars=100)
        query=st.sidebar.text_area(label="enter your query", max_chars=100)

        submit_button=st.form_submit_button(label="submit")

if query and video_url:
    db=lch.create_vector_db(video_url)
    response ,doc=lch.get_response_from_query(db,query)
    st.subheader("Answer : ")
    st.text(textwrap.fill(response, width=100))