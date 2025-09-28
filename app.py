import streamlit as st
import json
from analyzer import analyze_expenses

st.title("💰 Expense Tracker (PKR) with AI Insights")

st.write("Paste your expenses JSON below and click **Analyze**:")

expenses_input = st.text_area("Expenses JSON:")

if st.button("Analyze"):
    try:
        expenses_json = json.loads(expenses_input)
        result = analyze_expenses(expenses_json)
        st.markdown(result)
    except Exception as e:
        st.error(f"Error: {e}")
