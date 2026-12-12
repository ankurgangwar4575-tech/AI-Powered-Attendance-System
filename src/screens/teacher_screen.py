import streamlit as st
from src.ui.base_layout import style_base_dashboard
from src.ui.base_layout import style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.db.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login,
    get_teacher_subjects,
)
from src.components.subject_dialog import create_subject_dialog
from src.components.subject_card import subject_card
from src.components.share_subject_dialog import share_subject_dialog


def teacher_screen():
    style_base_dashboard()
    style_base_layout()

    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif (
        "teacher_login_type" not in st.session_state
        or st.session_state.teacher_login_type == "sign-in"
    ):
        teacher_screen_sign_in()
    elif st.session_state.teacher_login_type == "sign-up":
        teacher_screen_sign_up()


def teacher_dashboard():
    teacher_data = st.session_state.teacher_data
    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with col1:
        header_dashboard()
    with col2:
        st.subheader(f"""Welcome, {teacher_data['name']}""")
        if st.button(
            "Sign Out",
            type="secondary",
            key="loginbackbtn",
            shortcut="Control+Backspace",
        ):
            st.session_state["is_logged_in"] = False
            del st.session_state.teacher_data
            st.rerun()
    st.space()

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = "take_attendance"
    tab1, tab2, tab3 = st.columns(3)
    with tab1:
        type1 = (
            "primary"
            if st.session_state.current_teacher_tab == "take_attendance"
            else "tertiary"
        )
        if st.button(
            "Take Attendance", width="stretch", icon=":material/ar_on_you:", type=type1
        ):
            st.session_state.current_teacher_tab = "take_attendance"
            st.rerun()
    with tab2:
        type2 = (
            "primary"
            if st.session_state.current_teacher_tab == "manage_subjects"
            else "tertiary"
        )
        if st.button(
            "Manage Subjects",
            width="stretch",
            icon=":material/book_ribbon:",
            type=type2,
        ):
            st.session_state.current_teacher_tab = "manage_subjects"
            st.rerun()
    with tab3:
        type3 = (
            "primary"
            if st.session_state.current_teacher_tab == "attendance_records"
            else "tertiary"
        )
        if st.button(
            "Attendance Records",
            width="stretch",
            icon=":material/cards_stack:",
            type=type3,
        ):
            st.session_state.current_teacher_tab = "attendance_records"
            st.rerun()

    st.divider()
    if st.session_state.current_teacher_tab=="take_attendance":
        teacher_tab_take_attendance()
    if st.session_state.current_teacher_tab=="attendance_records":
        teacher_tab_attendance_records()
    if st.session_state.current_teacher_tab == "manage_subjects":
        teacher_tab_manage_subjects()

    footer_dashboard()


def teacher_tab_take_attendance():


def teacher_tab_attendance_records():


def teacher_tab_manage_subjects():
    teacher_id = st.session_state.teacher_data["teacher_id"]
    col1, col2 = st.columns(2)
    with col1:
        st.header("Manage Subjects", width="stretch")
    with col2:
        if st.button("New Subject", width="stretch"):
            create_subject_dialog(teacher_id)

    subjects = get_teacher_subjects(teacher_id)
    if subjects:
        for subject in subjects:
            stats = [
                ("🧑‍🎓", "Students", subject["total_students"]),
                ("🕰️", "Classes", subject["total_classes"]),
            ]

        def share_btn():
            if st.button(
                f"Share Code: {subject["name"]}",
                key=f"share_{subject["subject_code"]}",
                icon=":material/share:",
            ):
                share_subject_dialog(subject["name"], subject["subject_code"])
            st.space()

        subject_card(
            name=subject["name"],
            code=subject["subject_code"],
            section=subject["section"],
            stats=stats,
            footer_callback=share_btn,
        )
    else:
        st.info("NO SUBJECT FOUND! CREATE ONE")


def login_teacher(username, pwd):
    if not username or not pwd:
        return False
    teacher = teacher_login(username, pwd)
    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True
    return False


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
        if st.button(
            "Sign In Now",
            icon=":material/passkey:",
            shortcut="Control+Enter",
            width="stretch",
        ):
            if login_teacher(teacher_username, teacher_password):
                st.toast("Welcome back!", icon="👋")
                import time

                time.sleep(1)
                st.rerun()
            else:
                st.error("Invalid Credentials!")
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


def register_teacher(username, pwd, cpwd, name):
    if not username or not pwd or not cpwd or not name:
        return False, "All fields are required!"
    if check_teacher_exists(username):
        return False, "Username already taken!"
    if pwd != cpwd:
        return False, "Password doesn't match!"
    try:
        create_teacher(username, pwd, name)
        return True, "Successfully registered! Sign In Now"
    except Exception as e:
        return False, "Unexpected Error!"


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
        if st.button(
            "Sign Up Now",
            icon=":material/passkey:",
            shortcut="Control+Enter",
            width="stretch",
        ):
            success, message = register_teacher(
                teacher_username,
                teacher_password,
                teacher_confirm_password,
                teacher_name,
            )
            if success:
                st.success(message)
                import time

                time.sleep(2)
                st.session_state.teacher_login_type = "sign-in"
                st.rerun()
            else:
                st.error(message)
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
