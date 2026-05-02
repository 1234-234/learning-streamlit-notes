import streamlit as st

st.set_page_config(
    page_title="程尊毅",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get help': 'https://www.streamlit.io/help',
        'Report a bug': "https://www.streamlit.io/bug",
        'About': 'https://www.streamlit.io/about'
    }
)

st.title("程尊毅")
st.write("这是一个Streamlit应用，用于展示程尊毅的个人信息。")
st.sidebar.title("API列表")
st.sidebar.write("函数")