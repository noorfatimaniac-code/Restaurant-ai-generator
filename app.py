import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq


def get_llm() -> ChatGroq:
    load_dotenv()
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Create a local .env (gitignored) or set it in your environment."
        )

    return ChatGroq(
        model_name="llama-3.3-70b-versatile",
        groq_api_key=groq_api_key,
        temperature=0,
    )


st.title("Restaurant Idea Generator")

cuisine = st.sidebar.selectbox(
    "Pick a Cuisine",
    ("Pakistani", "Mexican", "Italian", "Arabic", "Indian", "Chinese"),
)

llm = get_llm()

name_prompt = PromptTemplate.from_template("Suggest a fancy name for a {cuisine} restaurant.")
menu_prompt = PromptTemplate.from_template(
    "Suggest some food menu items for {restaurant_name}. Return it as a comma separated list."
)

chain = (
    {"restaurant_name": name_prompt | llm}
    | RunnablePassthrough.assign(menu_items=menu_prompt | llm)
)

with st.spinner("Cooking up ideas..."):
    response = chain.invoke({"cuisine": cuisine})

st.header(response["restaurant_name"].content)
st.write(response["menu_items"].content)
