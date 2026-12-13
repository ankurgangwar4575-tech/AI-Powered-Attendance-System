import streamlit as st
from src.db.config import supabase
from src.db.db import enroll_student_to_subject


@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write("Enter the subject code provided by your teacher to enroll")
    join_code = st.text_input("Subject Code", placeholder="E.g. CS101")

    if st.button("Enroll now", type="primary", width="stretch"):
        if join_code:
            res = (
                supabase.table("subjects")
                .select("subject_id, name, subject_code")
                .eq("subject_code", join_code)
                .execute()
            )
            if res.data:
                subject = res.data[0]
                student_id = st.session_state.student_data["student_id"]
                check = (
                    supabase.table("subject_students")
                    .select("*")
                    .eq("subject_id", subject["subject_id"])
                    .eq("student_id", student_id)
                    .execute()
                )
                if check.data:
                    st.warning("You are already enrolled in this program")
                else:
                    enroll_student_to_subject(student_id, subject["subject_id"])
                    st.success(
                        f"Enrolled Successfully in **{subject["name"]}**! Course"
                    )
                    import time

                    time.sleep(1)
                    st.rerun()
            else:
                st.warning("Invalid Subject Code")
        else:
            st.warning("Subject Code Required!")
