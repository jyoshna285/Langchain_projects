import streamlit as st
from langchain_helper import generate_restaurant_name

st.set_page_config(
    page_title="Restaurant Name Generator",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ AI Restaurant Name Generator")
st.subheader("Powered by Ollama (Local LLM, No API Key)")

cuisine = st.text_input(
    "Enter cuisine type",
    placeholder="e.g. Italian, Chinese, Mexican"
)

if st.button("Generate Name"):
    if cuisine.strip():
        with st.spinner("Generating restaurant name..."):
            name = generate_restaurant_name(cuisine)
        st.success("✨ Suggested Restaurant Name:")
        st.write(f"### {name}")
    else:
        st.warning("Please enter a cuisine type.")
