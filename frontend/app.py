import requests
import streamlit as st

response = requests.get("http://localhost:8000")

st.title("FastAPI + Streamlit")

if response.status_code == 200:
    st.success("FastAPI connected successfully!")
    st.json(response.json())
else:
    st.error("API connection failed!")