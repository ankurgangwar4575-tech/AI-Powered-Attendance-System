from src.db.config import supabase
import bcrypt


def check_teacher_exists(username):
    # check for unique teacher username
    response = (
        supabase.table("teachers").select("username").eq("username", username).execute()
    )
    return len(response.data) > 0


def create_teacher(username, password, name):
    data = {"username": username, "password": hash_password(password), "name": name}
    response = supabase.table("teachers").insert(data).execute()
    return response.data


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def teacher_login(username, password):
    response = supabase.table("teachers").select("*").eq("username", username).execute()
    if response.data:
        teacher = response.data[0]
        if check_password(password, teacher["password"]):
            return teacher
    return None


def check_password(curr_pass, db_pass):
    return bcrypt.checkpw(curr_pass.encode(), db_pass.encode())


def get_all_students():
    response = supabase.table("students").select("*").execute()
    return response.data


def create_student(new_name, face_embedding=None, voice_embedding=None):
    data = {
        "name": new_name,
        "face_embedding": face_embedding,
        "voice_embedding": voice_embedding,
    }
    response = supabase.table("students").insert(data).execute()
    return response.data
