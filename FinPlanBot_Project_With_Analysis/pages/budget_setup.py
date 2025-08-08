import streamlit as st

st.title("💸 Let's Set Up Your Budget")

monthly_budget = st.number_input("Enter your Monthly Budget (₹)", min_value=0.0, format="%.2f")

if st.button("Save and Continue"):
    st.session_state["budget"] = monthly_budget
    st.success(f"Your budget of ₹{monthly_budget} is saved!")
    st.switch_page("pages/finplanbot_dashboard.py")
