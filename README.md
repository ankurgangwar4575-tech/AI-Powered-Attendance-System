# 🎓 Snap Class

Snap Class is an AI-assisted attendance web app built with Streamlit. Teachers can organize classes by subject and review attendance captured from classroom photos or recorded audio. Students can create a profile, enroll in a subject, and view their attendance history.

## 🎯 Problem statement

Taking attendance manually takes class time, makes it easy to miss or misrecord students, and leaves records scattered across paper or spreadsheets. Snap Class provides a single place to manage subjects, identify enrolled students from submitted classroom media, and keep attendance records in a database.

## 💡 How Snap Class helps

Teachers create subjects and share a subject code or QR link. Students enroll with the code. During a class, the teacher submits classroom photos for face matching or a recording for voice matching; the app prepares a present/absent review that the teacher can confirm and save. Saved records appear in the teacher’s attendance history and the student’s attendance summary.

## ✨ Features

- Teacher registration and password-based sign-in. Passwords are hashed with bcrypt before storage.
- Student profile creation with a face embedding captured from the camera; optional voice enrollment.
- Face-based student identification from classroom photos, with uploaded or camera-captured photos.
- Voice-based attendance processing for students who have enrolled voice profiles.
- Subject creation and management, including subject code and section.
- QR-code and share-link generation for subject enrollment.
- Student enrollment by subject code or shared link, and self-service unenrollment.
- Attendance review before saving, teacher attendance records, and student attendance totals.
- Supabase-backed storage for profiles, subjects, enrollments, and attendance logs.
- Light indigo theme shared across local and deployed Streamlit environments.

## 🧰 Tech stack

| Area | Technology |
| --- | --- |
| Web UI | Python, Streamlit |
| Database and API | Supabase (Postgres) |
| Face recognition | dlib, `face_recognition_models`, NumPy, scikit-learn SVM |
| Voice recognition | Resemblyzer and librosa |
| Password hashing | bcrypt |
| Image and data handling | Pillow, NumPy, pandas |
| QR codes | segno |

## 🗂️ Project structure

```text
.
├── app.py                         # Streamlit app entry point and routing
├── requirements.txt               # Python dependencies
├── .streamlit/config.toml         # Explicit light theme
└── src/
    ├── components/                # Dialogs, cards, headers, and footers
    ├── db/                        # Supabase client and database operations
    ├── pipelines/                 # Face and voice recognition pipelines
    ├── screens/                   # Home, teacher, and student screens
    └── ui/                        # Shared theme and layout styling
```

## 📋 Requirements

- Python 3.11 is recommended for compatibility with the computer-vision and audio dependencies.
- A Supabase project with the tables and columns expected by `src/db/db.py` and the attendance/enrollment screens.
- A working webcam for camera capture; classroom photos can also be uploaded.
- Voice processing may require native build tools on Windows because `resemblyzer` depends on `webrtcvad`. Install Microsoft C++ Build Tools if pip fails while building that dependency.

## 🚀 Setup

1. Clone the repository and enter its directory.

   ```bash
   git clone <repository-url>
   cd "Snap Class"
   ```

2. Create and activate a virtual environment.

   **Windows PowerShell:**

   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**

   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies.

   ```bash
   python -m pip install --upgrade pip setuptools wheel
   python -m pip install -r requirements.txt
   ```

4. Configure Supabase secrets in `.streamlit/secrets.toml`:

   ```toml
   SUPABASE_URL = "https://your-project.supabase.co"
   SUPABASE_SECRET_KEY = "your-supabase-secret-key"
   ```

   Keep this secrets file private. It is excluded from Git; only `.streamlit/config.toml` is intentionally tracked.

5. Start the app.

   ```bash
   streamlit run app.py
   ```

## 🛠️ Supabase configuration

The application expects the following tables and relationships. Configure appropriate primary keys, foreign keys, and policies for your deployment:

- `teachers`: teacher ID, username, password hash, and name.
- `students`: student ID, name, face embedding, and optional voice embedding.
- `subjects`: subject ID, subject code, name, section, and teacher ID.
- `subject_students`: student-to-subject enrollment records.
- `attendance_logs`: student ID, subject ID, timestamp, and present status.

`src/db/config.py` uses the Supabase service secret, so the database operations run with elevated server privileges. Do not expose that key in client code, logs, or a public repository. For a public deployment, add server-side access controls and use Supabase Auth or another secure authentication system before handling real user data.

## 🔄 Attendance workflow

1. A teacher registers or signs in and creates a subject.
2. The teacher shares the subject code or QR enrollment link.
3. A student creates a profile and enrolls in the subject.
4. The teacher chooses the subject and submits classroom images or audio.
5. Snap Class matches detected face or voice embeddings against enrolled profiles and displays a review.
6. The teacher confirms the review to save attendance records.
7. Teachers see class summaries in **Attendance Records**; students see totals and attended sessions on their dashboard.

## ⚠️ Notes and limitations

- Face and voice matching depend on enrollment quality and configured similarity thresholds; they can produce false matches or missed matches. Review results before saving attendance.
- Voice enrollment and bulk audio recognition require the optional voice pipeline dependencies to install and run successfully.
- The current teacher login uses a custom username/password table and bcrypt rather than Supabase Auth. Treat this as a project/demo authentication flow until it is upgraded and protected with suitable authorization policies.
- The app currently uses Streamlit session state for login state. A full browser refresh may require the user to sign in again.
- No automated test suite is currently included.

## ☁️ Deployment

Deploy the repository to a Python environment that supports the dependencies, configure `SUPABASE_URL` and `SUPABASE_SECRET_KEY` as deployment secrets, and run:

```bash
streamlit run app.py
```

The tracked `.streamlit/config.toml` sets the light theme so deployed Streamlit uses the same base palette as the local app. Never commit `.streamlit/secrets.toml`.
