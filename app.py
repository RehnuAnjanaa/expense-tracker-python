
import streamlit as st
import pandas as pd
import html

from database import (
    create_database,
    register_user,
    login_user,
    add_expense,
    get_expenses,
    update_expense,
    delete_expense
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="My Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_database()


# ==================================================
# SESSION MANAGEMENT
# ==================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None


# ==================================================
# SIDEBAR BRANDING
# ==================================================

st.sidebar.markdown(
    """
    <div style="text-align:center; padding:15px 0;">
        <h1 style="font-size:42px;">💰</h1>
        <h2>Expense Tracker</h2>
        <p style="font-size:13px;">Personal Finance Manager</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()


# ==================================================
# THEME SETTINGS
# ==================================================

st.sidebar.subheader("⚙️ Settings")

theme = st.sidebar.radio(
    "Choose your theme:",
    ["Light Mode", "Dark Mode"]
)


if theme == "Dark Mode":

    background_color = "#0E1117"
    text_color = "#FAFAFA"
    card_color = "#1E2530"
    border_color = "#343B48"
    button_color = "#238B57"
    button_text_color = "#FFFFFF"

else:

    background_color = "#F5F7FB"
    text_color = "#202938"
    card_color = "#FFFFFF"
    border_color = "#E2E8F0"
    button_color = "#2563EB"
    button_text_color = "#FFFFFF"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {background_color};
        color: {text_color};
    }}

    [data-testid="stSidebar"] {{
        background-color: {card_color};
    }}

    /* Keep normal sidebar text readable in both themes */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {{
        color: {text_color} !important;
    }}

    /* The user card always uses white text on its dark background */
    .user-card,
    .user-card * {{
        color: #FFFFFF !important;
    }}

    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stWidgetLabel"] span {{
        color: {text_color} !important;
    }}

    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .stMarkdown p {{
        color: {text_color} !important;
    }}

    [data-testid="stMetric"] {{
        background-color: {card_color};
        border: 1px solid {border_color};
        padding: 18px;
        border-radius: 12px;
    }}

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {{
        color: {text_color} !important;
    }}

    .stButton > button,
    .stFormSubmitButton > button,
    [data-testid="stFormSubmitButton"] button,
    [data-testid="stButton"] button {{
        background-color: {button_color} !important;
        color: {button_text_color} !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 8px 18px !important;
    }}

    .stButton > button *,
    .stFormSubmitButton > button *,
    [data-testid="stFormSubmitButton"] button *,
    [data-testid="stButton"] button * {{
        color: {button_text_color} !important;
    }}

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {{
        filter: brightness(1.10);
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# LOGIN AND SIGN UP
# ==================================================

if not st.session_state.logged_in:

    st.markdown(
        """
        <div style="text-align:center; padding:20px;">
            <h1>💰 My Expense Tracker</h1>
            <p>Your personal finance management system.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    auth_option = st.radio(
        "Choose an option:",
        ["Login", "Sign Up"],
        horizontal=True
    )

    # ---------------- LOGIN ----------------

    if auth_option == "Login":

        st.subheader("🔐 Welcome Back!")

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button("Login")

            if submitted:

                if not username.strip() or not password:

                    st.error(
                        "Please enter both username and password."
                    )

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

                        st.error(
                            "Invalid username or password."
                        )

    # ---------------- SIGN UP ----------------

    else:

        st.subheader("📝 Create Your Account")

        with st.form("signup_form"):

            new_username = st.text_input(
                "Choose a username"
            )

            new_password = st.text_input(
                "Create a password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm your password",
                type="password"
            )

            signup_button = st.form_submit_button(
                "Create Account"
            )

            if signup_button:

                if not new_username.strip():

                    st.error("Please enter a username.")

                elif len(new_username.strip()) < 3:

                    st.error(
                        "Username must contain at least 3 characters."
                    )

                elif not new_password:

                    st.error("Please enter a password.")

                elif len(new_password) < 8:

                    st.error(
                        "Password must contain at least 8 characters."
                    )

                elif new_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    success, message = register_user(
                        new_username,
                        new_password
                    )

                    if success:

                        st.success(message)

                        st.info(
                            "Your account is ready! "
                            "Select Login above to continue."
                        )

                    else:

                        st.error(message)


# ==================================================
# MAIN APPLICATION
# ==================================================

else:

    # ---------------- USER INFORMATION ----------------

    safe_username = html.escape(str(st.session_state.username or ""))

    st.sidebar.markdown(
    f"""
    <div class="user-card" style="
        background-color: #263B32;
        color: #FFFFFF;
        padding: 14px;
        border-radius: 10px;
        margin-bottom: 12px;
        font-size: 14px;
        font-weight: 600;
    ">
        👤 Logged in as:<br>
        <span style="color: #A7F3D0 !important;">
            {safe_username}
        </span>
    </div>
    """,
    unsafe_allow_html=True
)

    if st.sidebar.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None

        st.rerun()

    st.sidebar.divider()

    # ---------------- PAGE NAVIGATION ----------------

    st.sidebar.subheader("📌 Navigation")

    page = st.sidebar.radio(
        "Go to:",
        [
            "Dashboard",
            "Add Expense",
            "Manage Expenses"
        ]
    )

    # ---------------- DASHBOARD HEADER ----------------

    st.markdown(
        f"""
        <div style="padding:10px 0 20px 0;">
            <h1>💰 My Expense Tracker</h1>
            <p style="font-size:17px;">
                Welcome back, {safe_username}!
                Here's your personal finance dashboard.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # ---------------- GET USER EXPENSES ----------------

    user_id = st.session_state.user_id

    expenses = get_expenses(user_id)

    df = pd.DataFrame(
        expenses,
        columns=[
            "ID",
            "Name",
            "Amount",
            "Category",
            "Date"
        ]
    )

    categories = [
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Bills",
        "Other"
    ]

    # ==================================================
    # PAGE 1: DASHBOARD
    # ==================================================

    if page == "Dashboard":

        st.header("📊 Your Dashboard")

        if df.empty:

            st.info(
                "No expenses recorded yet. "
                "Add your first expense!"
            )

        else:

            # SPENDING SUMMARY

            total_spending = df["Amount"].sum()

            total_transactions = len(df)

            average_spending = df["Amount"].mean()

            st.subheader("Your Spending Overview")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    label="💰 Total Spending",
                    value=f"₹{total_spending:,.2f}"
                )

            with col2:

                st.metric(
                    label="🧾 Total Transactions",
                    value=f"{total_transactions:,}"
                )

            with col3:

                st.metric(
                    label="📊 Average Expense",
                    value=f"₹{average_spending:,.2f}"
                )

            st.divider()

            # SPENDING ANALYTICS

            st.subheader("📈 Spending Analytics")

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:

                st.markdown("#### Category-wise Spending")

                category_totals = (
                    df.groupby("Category")["Amount"].sum()
                )

                st.bar_chart(category_totals)

            with chart_col2:

                st.markdown("#### Monthly Spending")

                chart_df = df.copy()

                chart_df["Date"] = pd.to_datetime(
                    chart_df["Date"]
                )

                chart_df["Month"] = (
                    chart_df["Date"]
                    .dt.to_period("M")
                    .astype(str)
                )

                monthly_totals = (
                    chart_df.groupby("Month")["Amount"].sum()
                )

                st.line_chart(monthly_totals)

            st.divider()

            # RECENT TRANSACTIONS

            st.subheader("🕒 Recent Transactions")

            recent_expenses = (
                df.sort_values("Date", ascending=False)
                .head(5)
            )

            st.dataframe(
                recent_expenses,
                hide_index=True,
                use_container_width=True,
                column_config={

                    "ID": st.column_config.NumberColumn("ID"),

                    "Name": st.column_config.TextColumn(
                        "Expense"
                    ),

                    "Amount": st.column_config.NumberColumn(
                        "Amount",
                        format="₹%.2f"
                    ),

                    "Category": st.column_config.TextColumn(
                        "Category"
                    ),

                    "Date": st.column_config.DateColumn(
                        "Date",
                        format="DD/MM/YYYY"
                    )
                }
            )

    # ==================================================
    # PAGE 2: ADD EXPENSE
    # ==================================================

    elif page == "Add Expense":

        st.header("➕ Add a New Expense")

        st.write("Record a new transaction below.")

        with st.form("expense_form"):

            expense_name = st.text_input(
                "What did you spend on?"
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                step=1.0
            )

            category = st.selectbox(
                "Category",
                categories
            )

            expense_date = st.date_input("Date")

            submitted = st.form_submit_button(
                "Add Expense"
            )

            if submitted:

                if expense_name.strip() and amount > 0:

                    add_expense(
                        user_id,
                        expense_name.strip(),
                        amount,
                        category,
                        expense_date.isoformat()
                    )

                    st.success(
                        "Expense saved successfully!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Enter a name and a valid amount."
                    )

    # ==================================================
    # PAGE 3: MANAGE EXPENSES
    # ==================================================

    elif page == "Manage Expenses":

        st.header("📝 Manage Your Expenses")

        if df.empty:

            st.info(
                "No expenses available to manage yet."
            )

        else:

            # SEARCH AND FILTER

            st.subheader("🔎 Search Your Expenses")

            search_name = st.text_input(
                "Search by expense name"
            )

            filter_category = st.selectbox(
                "Filter by category",
                ["All"] + df["Category"].unique().tolist()
            )

            filtered_df = df.copy()

            if search_name:

                filtered_df = filtered_df[
                    filtered_df["Name"].str.contains(
                        search_name,
                        case=False,
                        na=False,
                        regex=False
                    )
                ]

            if filter_category != "All":

                filtered_df = filtered_df[
                    filtered_df["Category"] == filter_category
                ]

            st.dataframe(
                filtered_df,
                hide_index=True,
                use_container_width=True
            )

            st.divider()

            # EDIT EXPENSE

            st.subheader("✏️ Edit an Expense")

            selected_id = st.selectbox(
                "Select an expense ID to edit",
                df["ID"].tolist(),
                key="edit_expense_id"
            )

            selected_expense = df[
                df["ID"] == selected_id
            ].iloc[0]

            with st.form("edit_form"):

                new_name = st.text_input(
                    "Expense Name",
                    value=selected_expense["Name"]
                )

                new_amount = st.number_input(
                    "Amount (₹)",
                    min_value=0.0,
                    value=float(selected_expense["Amount"]),
                    step=1.0
                )

                current_category = selected_expense["Category"]

                edit_categories = categories.copy()

                if current_category not in edit_categories:

                    edit_categories.append(current_category)

                new_category = st.selectbox(
                    "Category",
                    edit_categories,
                    index=edit_categories.index(current_category)
                )

                new_date = st.date_input(
                    "Date",
                    value=pd.to_datetime(
                        selected_expense["Date"]
                    ).date()
                )

                update_button = st.form_submit_button(
                    "Save Changes"
                )

                if update_button:

                    if new_name.strip() and new_amount > 0:

                        update_expense(
                            user_id,
                            int(selected_id),
                            new_name.strip(),
                            new_amount,
                            new_category,
                            new_date.isoformat()
                        )

                        st.success(
                            "Expense updated successfully!"
                        )

                        st.rerun()

                    else:

                        st.error(
                            "Enter a valid name and amount."
                        )

            st.divider()

            # DELETE EXPENSE

            st.subheader("🗑️ Delete an Expense")

            delete_id = st.selectbox(
                "Select an expense ID to delete",
                df["ID"].tolist(),
                key="delete_expense_id"
            )

            confirm_delete = st.checkbox(
                "I confirm that I want to delete this expense."
            )

            if st.button("Delete Expense"):

                if confirm_delete:

                    delete_expense(
                        user_id,
                        int(delete_id)
                    )

                    st.success(
                        "Expense deleted successfully!"
                    )

                    st.rerun()

                else:

                    st.warning(
                        "Please confirm before deleting."
                    )
