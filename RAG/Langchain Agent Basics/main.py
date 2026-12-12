import streamlit as st
import yt_agent as ya 
import textwrap

st.title("Youtube video summarising agent {Youtube assistant} ")

with st.sidebar:
    with st.form(key = "my_form"):
        youtub_url = st.sidebar.text_area(
            label = "What is the Youtube video URL?",
            max_chars= 100
        )

        query= st.sidebar.text_area(
            label = "Ask me about the video",
            max_chars=50,
            key = "query"

        )

        submit_button = st.form_submit_button(label = "Submit")

if query and youtub_url:
    db = ya.add_video(youtub_url)
    response = ya.get_response_from_query(query,db)
    st.subheader("Answer:")
    st.text(textwrap.fill(response,width=80))



