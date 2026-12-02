
import streamlit as st

from database import create_database, login_user

create_database()

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Welcome Back!")
st.write("Login to access your Expense Tracker.")

with st.form("login_form"):

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    submitted = st.form_submit_button("Login")

    if submitted:

        if not username.strip() or not password:
            st.error("Please enter both username and password.")

        else:

            success, user_id, message = login_user(
                username,
                password
            )

            if success:

                st.success(message)

                st.write("Your User ID:", user_id)

            else:

                st.error(message)
