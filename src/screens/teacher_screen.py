import streamlit as st
from src.ui.base_layout import style_base_dashboard
from src.ui.base_layout import style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard


def teacher_screen():
    style_base_dashboard()
    style_base_layout()

    if (
        "teacher_login_type" not in st.session_state
        or st.session_state.teacher_login_type == "sign-in"
    ):
        teacher_screen_sign_in()
    elif st.session_state.teacher_login_type == "sign-up":
        teacher_screen_sign_up()


def teacher_screen_sign_in():
    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with col1:
        header_dashboard()
    with col2:
        if st.button(
            "Go Back to Home",
            type="secondary",
            key="loginbackbtn",
            shortcut="Control+Backspace",
        ):
            st.session_state["login_type"] = None
            st.rerun()
    st.header("Sign In using password", text_alignment="center")
    st.space()
    teacher_username = st.text_input("Username", placeholder="ankur123")
    teacher_password = st.text_input("Password", type="password", placeholder="*******")

    st.divider()

    btn1, btn2 = st.columns(2)
    with btn1:
        st.button(
            "Sign In Now",
            icon=":material/passkey:",
            shortcut="Control+Enter",
            width="stretch",
        )
    with btn2:
        if st.button(
            "Sign Up Instead",
            type="primary",
            icon=":material/passkey:",
            width="stretch",
        ):
            st.session_state.teacher_login_type = "sign-up"
            st.rerun()
    footer_dashboard()


def teacher_screen_sign_up():
    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with col1:
        header_dashboard()
    with col2:
        if st.button(
            "Go Back to Home",
            type="secondary",
            key="loginbackbtn",
            shortcut="Control+Backspace",
        ):
            st.session_state["login_type"] = None
            st.rerun()
    st.header("Register your teacher profile", text_alignment="center")
    st.space()
    teacher_name = st.text_input("Name", placeholder="Ankur Gangwar")
    teacher_username = st.text_input("Username", placeholder="ankur123")
    teacher_password = st.text_input("Password", type="password", placeholder="*******")
    teacher_confirm_password = st.text_input(
        "Confirm Password", type="password", placeholder="*******"
    )

    st.divider()

    btn1, btn2 = st.columns(2)
    with btn1:
        st.button(
            "Sign Up Now",
            icon=":material/passkey:",
            shortcut="Control+Enter",
            width="stretch",
        )
    with btn2:
        if st.button(
            "Sign In Instead",
            type="primary",
            icon=":material/passkey:",
            width="stretch",
        ):
            st.session_state.teacher_login_type = "sign-in"
            st.rerun()
    footer_dashboard()
