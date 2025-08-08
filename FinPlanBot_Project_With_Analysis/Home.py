import streamlit as st

st.set_page_config(page_title="Welcome to FinPlanBot", page_icon="💰")

st.title("💰 Welcome to FinPlanBot!")
st.subheader("Your Smart Personal Finance Assistant")

with st.form("user_info_form"):
    name = st.text_input("Enter your Name")
    age = st.number_input("Age", min_value=10, max_value=100, step=1)
    email = st.text_input("Email (optional)")
    submitted = st.form_submit_button("👉 Continue")

if submitted:
    if name and age:
        st.session_state["name"] = name
        st.session_state["age"] = age
        st.session_state["email"] = email
        st.success("Welcome, " + name + "! Redirecting you to set your budget...")
        st.switch_page("pages/budget_setup.py")
    else:
        st.warning("Please enter both name and age.")
