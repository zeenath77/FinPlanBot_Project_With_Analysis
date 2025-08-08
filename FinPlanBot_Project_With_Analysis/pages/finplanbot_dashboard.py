import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import ollama
from datetime import datetime

st.set_page_config(page_title="FinPlanBot", layout="centered")

# ------------------------------
# Session Variables Initialization
# ------------------------------
if "step" not in st.session_state:
    st.session_state.step = 3  # Jump directly to dashboard if testing
if "expense_data" not in st.session_state:
    st.session_state.expense_data = pd.DataFrame(columns=["Date", "Category", "Sub-Category", "Amount", "Description"])
if "goals" not in st.session_state:
    st.session_state.goals = []

st.title(f"\U0001F44B Welcome, zee")
st.header("\U0001F916 FinPlanBot Dashboard")

convo = []

def stream_response(prompt):
    convo.append({'role': 'user', 'content': prompt})
    response = ''
    stream = ollama.chat(model='llama3.2', messages=convo, stream=True)
    for chunk in stream:
        response += chunk['message']['content']
    convo.append({'role': 'assistant', 'content': response})
    return response

# ------------------------------
# 💸 Expense Tracker Agent
# ------------------------------
st.subheader("💸 Expense Tracker Agent")
st.markdown("Log your daily spending with categories like groceries, rent, utilities, etc.")

category_subtypes = {
    "Food": ["Groceries", "Dining Out", "Snacks"],
    "Rent": ["House Rent", "PG/Hostel", "Loan EMI"],
    "Transport": ["Fuel", "Public Transport", "Taxi"],
    "Utilities": ["Electricity", "Water Bill", "Internet", "Mobile Recharge"],
    "Entertainment": ["Streaming", "Movies", "Games"],
    "Education": ["Tuition", "Books", "Online Courses"],
    "Others": ["Medical", "Shopping", "Donations"]
}

with st.form("expense_form"):
    col1, col2 = st.columns(2)
    with col1:
        date = st.date_input("Date", datetime.now())
        category = st.selectbox("Category", list(category_subtypes.keys()))
    with col2:
        subtype = st.selectbox("Sub-Category", category_subtypes.get(category, []))

    amount = st.number_input("Amount (₹)", min_value=0.0, format="%.2f")
    description = st.text_input("Optional Description", placeholder="e.g., Paid via UPI")

    if st.form_submit_button("Log Expense"):
        new_row = pd.DataFrame([[date, category, subtype, amount, description]],
                               columns=["Date", "Category", "Sub-Category", "Amount", "Description"])
        st.session_state.expense_data = pd.concat([st.session_state.expense_data, new_row], ignore_index=True)
        st.success(f"Expense of ₹{amount:.2f} under {subtype} logged!")
        st.info("\ud83d\udcca Want me to generate a budget based on your expenses?")

if not st.session_state.expense_data.empty:
    st.markdown("**\ud83d\udd52 Recent Expenses**")
    st.dataframe(st.session_state.expense_data.tail(5), use_container_width=True)

# ------------------------------
# 🏋️ Goal Planner Agent
# ------------------------------
st.subheader("🏋️ Goal Planner Agent")
with st.form("goal_form"):
    goal_name = st.text_input("Goal Name (e.g., Vacation, Emergency Fund)")
    target = st.number_input("Target Amount", min_value=100.0)
    months = st.slider("Timeline (months)", 1, 24, 6)
    if st.form_submit_button("Set Goal"):
        st.session_state.goals.append({"Goal": goal_name, "Amount": target, "Months": months})
        st.success(f"Goal '{goal_name}' set for ₹{target} in {months} months.")
        st.info("\ud83d\udcc8 Would you like to see your financial report?")

# -----------------------------
# 📊 Budget Recommendation via LLM
# ------------------------------
#st.subheader("\ud83d\udcca Generate a Financial Plan")  # ❌ This causes the error
st.subheader("Generate a Financial Plan")  # ✅ Emoji removed

if st.button("Generate Plan with FinPlanBot"):
    prompt = f"Suggest a financial plan based on my recent expenses: {st.session_state.expense_data.tail(10).to_dict()}"
    with st.spinner("Generating plan..."):
        response = stream_response(prompt)
    st.markdown("### 📝 FinPlanBot's Suggested Plan")
    st.write(response)

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit + Ollama + LLaMA3")
