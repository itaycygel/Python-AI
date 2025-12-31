import streamlit as st
from helper import *


st.set_page_config(
    page_title = ("בוט שיעורי בית"),
    page_icon = "🏐"
)


st.title("בוט שיעורי בית")

api_key = loadAPIKey()

showMessage("AI","היי אני כאן בשביל לעזור לך")

user = st.chat_input("......ההודעה שלך")

if user:
    showMessage("user",user)