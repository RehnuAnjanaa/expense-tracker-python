
import streamlit as st

from database import create_database, login_user

create_database()

st.set_page_config(
    page_title="Session Management",
    page_icon="🔐"
)

# Initialize session variables
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None


st.title("🔐 Expense Tracker Login")


# LOGIN PAGE
if not st.session_state.logged_in:

    st.subheader("Login")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button("Login")

        if submitted:

            if not username.strip() or not password:
                st.error("Please enter both fields.")

            else:

                success, user_id, message = login_user(
                    username,
                    password
                )

                if success:

                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    st.session_state.username = username.strip()

                    st.success("Login successful!")

                    st.rerun()

                else:

                    st.error("Invalid username or password.")


# DASHBOARD AFTER LOGIN

else:

    st.success(
        f"Welcome, {st.session_state.username}!"
    )

    st.write("You are now logged in.")

    st.write(
        "Your User ID:",
        st.session_state.user_id
    )

    st.divider()

    # LOGOUT BUTTON
    if st.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None

        st.success("You have logged out successfully!")

        st.rerun()

