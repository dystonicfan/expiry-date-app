import streamlit as st
import pandas as pd

# Load Excel data
@st.cache_data
def load_data():
    return pd.read_excel("EMBY_Expiry.xlsx")

data = load_data()

st.title("🔒 Expiry Date Lookup")

# --- Password protection ---
ACCESS_CODE = "letmein"  # Change this to your own secret password!

st.subheader("Enter Access Code")
access = st.text_input("Access Code:", type="password")

if access == ACCESS_CODE:
    st.success("Access granted ✅")

    username = st.text_input("Enter your username:")

    if username:
        result = data[data['Username'].str.lower() == username.lower()]
        if not result.empty:
            expiry = result.iloc[0]['Expiry']
            st.success(f"Your expiry date is: {expiry}")
        else:
            st.error("Username not found.")
elif access:
    st.error("Invalid access code ❌")
else:
    st.info("Please enter the access code to continue.")
