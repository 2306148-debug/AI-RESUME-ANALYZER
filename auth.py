import streamlit as st

# simple user database
users = {
    "admin": "1234",
    "student": "pass"
}

def login():
    st.sidebar.title("🔐 Login")

    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if st.sidebar.button("Login"):
        if username in users and users[username] == password:
            st.session_state["logged_in"] = True
            st.success("Login successful")
        else:
            st.error("Invalid credentials")

def check_auth():
    return st.session_state.get("logged_in", False)