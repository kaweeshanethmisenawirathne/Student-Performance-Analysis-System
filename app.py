import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Student Performance System",
    page_icon="🎓",
    layout="wide"
)

# GREEN AND WHITE PROFESSIONAL THEME
st.markdown("""
<style>

/* ALL TEXT - TIMES NEW ROMAN */
html, body, p, label, input, textarea, button,
h1, h2, h3,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] {
    font-family: "Times New Roman", serif !important;
}

/* MAIN BACKGROUND */
.stApp {
    background-color: #FFFFFF !important;
}

/* MAIN TITLE */
h1 {
    color: #145A32 !important;
    font-size: 38px !important;
    font-weight: bold !important;
    text-align: center;
}

/* SECTION HEADINGS */
h2, h3 {
    color: #145A32 !important;
    font-weight: bold !important;
}

h2 {
    font-size: 28px !important;
    border-bottom: 2px solid #A5D6A7;
    padding-bottom: 8px;
}

/* NORMAL TEXT */
.stApp p,
.stApp label {
    color: #263B2F;
    font-size: 17px;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #145A32,
        #239B56
    ) !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
    font-weight: bold !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background-color: #F1F8F2 !important;
    border: 1px solid #81C784 !important;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 3px 8px rgba(20,90,50,0.08);
}

[data-testid="stMetricLabel"] {
    color: #145A32 !important;
    font-weight: bold !important;
    font-size: 17px !important;
}

[data-testid="stMetricValue"] {
    color: #145A32 !important;
    font-size: 30px !important;
    font-weight: bold !important;
}

/* MAIN BUTTONS */
.stButton > button,
.stDownloadButton > button {
    background-color: #145A32 !important;
    color: #white !important;
    border: 1px solid #145A32 !important;
    border-radius: 9px;
    font-weight: bold !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #239B56 !important;
    color: #FFFFFF !important;
}

/* FILE UPLOADER AREA */
[data-testid="stFileUploader"] {
    background-color: #E8F5E9 !important;
    border: 2px dashed #239B56 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}


[data-testid="stFileUploader"] button:hover {
    background-color: #239B56 !important;
    color: #FFFFFF !important;
}

/* FILE UPLOADER TEXT */
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span {
    color: #white !important;
}

/* INPUT FIELDS */
.stTextInput input,
.stNumberInput input {
    background-color: #F1F8F2 !important;
    color: #145A32 !important;
    border: 1px solid #81C784 !important;
    border-radius: 8px;
}

/* SELECT BOX */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #F1F8F2 !important;
    color: #145A32 !important;
    border-color: #81C784 !important;
}

/* SUCCESS AND INFO MESSAGE */
[data-testid="stAlert"] {
    background-color: #E8F5E9 !important;
    border: 1px solid #239B56 !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: white !important;
    font-family: "Times New Roman", serif !important;
    font-weight: bold !important;
    font-size: 17px !important;
}

/* WARNING MESSAGE */
[data-testid="stAlert"][kind="warning"] {
    background-color: #FFF8E1 !important;
    color: #795548 !important;
}

/* WELCOME BANNER */
.welcome-banner {
    background: linear-gradient(
        135deg,
        #145A32,
        #239B56
    );
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 22px;
    box-shadow: 0 4px 12px rgba(20,90,50,0.15);
}

.welcome-banner h2 {
    color: #FFFFFF !important;
    border: none !important;
    font-size: 30px !important;
}

.welcome-banner p {
    color: #FFFFFF !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

/* DATA TABLE */
[data-testid="stDataFrame"] {
    border: 1px solid #A5D6A7;
    border-radius: 10px;
}

/* DIVIDERS */
hr {
    border-color: #A5D6A7 !important;
}

</style>
""", unsafe_allow_html=True)


# ADMIN LOGIN SYSTEM

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🔐 Admin Login")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

        if login_button:

           if username == "admin" and password == st.secrets["ADMIN_PASSWORD"]:

                st.session_state.logged_in = True
                st.success("Login Successful!")
                st.rerun()

            else:
                st.error("Invalid Username or Password")

    st.stop()

    # ADMIN OVERVIEW

st.subheader("📊 Admin Overview")

col1, col2 = st.columns(2)

with col1:
    st.info("👤 Logged in as: Admin")

with col2:
    st.info("🔐 Account Status: Active")

    # DATE AND TIME

now = datetime.now()

col3, col4 = st.columns(2)

with col3:
    st.info("📅 Date: " + now.strftime("%Y-%m-%d"))

with col4:
    st.info("🕒 Time: " + now.strftime("%I:%M:%S %p"))

    # ADMIN PROFILE

st.subheader("👤 Admin Profile")

st.write("**Username:** Admin")
st.write("**Role:** System Administrator")
st.write("**System:** Student Performance Management System")
st.write("**Account Status:** Active")

# ADMIN ACTIVITY LOG

st.subheader("📋 Admin Activity Log")

if "activity_log" in st.session_state and st.session_state.activity_log:

    for activity in reversed(st.session_state.activity_log):
        st.write("🟢", activity)

else:
    st.info("No admin activities recorded yet.")
    
# LOGOUT BUTTON

st.sidebar.success("Admin Logged In")

if st.sidebar.button("🚪 Logout"):

    if "activity_log" not in st.session_state:
        st.session_state.activity_log = []

    st.session_state.activity_log.append(
        "Admin Logout - " + datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
    )

    st.session_state.logged_in = False
    st.rerun()

    # ADMIN WELCOME

st.sidebar.markdown("---")
st.sidebar.success("🟢 Admin Status: Online")

st.markdown("""
<div class="welcome-banner">
    <h2>👋 Welcome, Admin!</h2>
    <p>Welcome to your Student Performance Management Dashboard.</p>
</div>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION
st.sidebar.title("🎓 Student Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Details",
        "Performance Analysis",
        "Prediction"
    ]
)

# MAIN TITLE
st.title("🎓 Student Performance Prediction System")
st.write("Student Academic Performance Analysis Dashboard")

st.divider()

# DATASET UPLOAD
st.header("📁 Upload Student Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.success("File uploaded successfully!")

    data.index = range(1, len(data) + 1)

    data["Average"] = data[
        ["Maths", "Science", "English"]
    ].mean(axis=1)

    data["Result"] = data["Average"].apply(
        lambda x: "Pass" if x >= 50 else "Fail"
    )

    def performance_category(avg):
        if avg >= 75:
            return "Excellent"
        elif avg >= 65:
            return "Good"
        elif avg >= 50:
            return "Average"
        else:
            return "Poor"

    data["Performance"] = data["Average"].apply(
        performance_category
    )

    subject_averages = data[
        ["Maths", "Science", "English"]
    ].mean()

    # HOME PAGE
    if page == "Home":

        st.header("🏠 Home Dashboard")

        st.markdown("""
        <div class="welcome-banner">
            <h2>Welcome to Student Performance Dashboard</h2>
            <p>
            Analyze student academic performance, monitor attendance
            and identify students who need improvement.
            </p>
        </div>
        """, unsafe_allow_html=True)

        total_students = len(data)
        class_average = data["Average"].mean()
        pass_count = (data["Result"] == "Pass").sum()
        pass_rate = (pass_count / total_students) * 100

        col1, col2 = st.columns(2)

        col1.metric("Total Students", total_students)
        col2.metric("Class Average", f"{class_average:.2f}%")

        col3, col4 = st.columns(2)

        col3.metric("Pass Students", pass_count)
        col4.metric("Pass Rate", f"{pass_rate:.1f}%")

        st.divider()

        st.subheader("📈 Class Performance Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Highest Average",
            f"{data['Average'].max():.2f}%"
        )

        col2.metric(
            "Lowest Average",
            f"{data['Average'].min():.2f}%"
        )

        col3.metric(
            "Average Attendance",
            f"{data['Attendance'].mean():.2f}%"
        )

        st.divider()

        st.subheader("💡 Quick Insights")

        best_subject = subject_averages.idxmax()
        lowest_subject = subject_averages.idxmin()

        at_risk_count = len(
            data[
                (data["Average"] < 50) |
                (data["Attendance"] < 75)
            ]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Best Subject", best_subject)
        col2.metric("Lowest Subject", lowest_subject)
        col3.metric("At-Risk Students", at_risk_count)

        st.subheader("📋 Student Dataset")

        st.dataframe(data, use_container_width=True)

        csv = data.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Student Report",
            data=csv,
            file_name="student_performance_report.csv",
            mime="text/csv"
        )

    # STUDENT DETAILS PAGE
    elif page == "Student Details":

        st.header("👤 Student Details")

        st.subheader("Search Student")

        search_name = st.text_input("Enter Student Name")

        if search_name:

            result = data[
                data["Student"].str.contains(
                    search_name,
                    case=False,
                    na=False
                )
            ]

            st.dataframe(result, use_container_width=True)

        st.divider()

        st.subheader("Individual Student Details")

        selected_student = st.selectbox(
            "Select Student Name",
            sorted(data["Student"].dropna().unique())
        )

        student = data[
            data["Student"] == selected_student
        ].iloc[0]

        col1, col2, col3 = st.columns(3)

        col1.metric("Maths", student["Maths"])
        col2.metric("Science", student["Science"])
        col3.metric("English", student["English"])

        col1, col2, col3 = st.columns(3)

        col1.metric("Attendance", f"{student['Attendance']}%")
        col2.metric("Average", f"{student['Average']:.2f}%")
        col3.metric("Result", student["Result"])

        st.info(
            f"Performance Category: {student['Performance']}"
        )

        st.divider()

        st.subheader("💡 Student Improvement Suggestions")

        subjects = ["Maths", "Science", "English"]

        weak_subjects = [
            subject for subject in subjects
            if student[subject] < 50
        ]

        if weak_subjects:

            st.warning(
                "Needs improvement in: "
                + ", ".join(weak_subjects)
            )

        else:
            st.success("All subject marks are above 50.")

        if student["Attendance"] < 75:
            st.warning("Suggestion: Improve class attendance.")
        else:
            st.success("Attendance is satisfactory.")

        if student["Average"] < 50:
            st.info(
                "Follow a regular study timetable and get extra support."
            )
        elif student["Average"] < 65:
            st.info(
                "Practice more questions to improve performance."
            )
        else:
            st.info("Maintain this good performance.")

    # PERFORMANCE ANALYSIS PAGE
    elif page == "Performance Analysis":

        st.header("📊 Performance Analysis")

        st.subheader("Pass and Fail Analysis")

        result_counts = data["Result"].value_counts()

        st.dataframe(result_counts)
        st.bar_chart(result_counts)

        st.divider()

        st.subheader("🔎 Filter Students by Performance")

        selected_category = st.selectbox(
            "Select Performance Category",
            ["All", "Excellent", "Good", "Average", "Poor"]
        )

        if selected_category == "All":
            filtered_data = data
        else:
            filtered_data = data[
                data["Performance"] == selected_category
            ]

        st.dataframe(filtered_data, use_container_width=True)

        st.divider()

        st.subheader("🏆 Top 5 Students")

        top_students = data.sort_values(
            by="Average",
            ascending=False
        ).head(5)

        st.dataframe(top_students, use_container_width=True)

        st.subheader("Highest and Lowest Performance")

        highest_student = data.loc[data["Average"].idxmax()]
        lowest_student = data.loc[data["Average"].idxmin()]

        col1, col2 = st.columns(2)

        col1.metric(
            "Highest Average",
            f"{highest_student['Average']:.2f}%"
        )

        col1.write(
            f"Student: {highest_student['Student']}"
        )

        col2.metric(
            "Lowest Average",
            f"{lowest_student['Average']:.2f}%"
        )

        col2.write(
            f"Student: {lowest_student['Student']}"
        )

        st.divider()

        st.subheader("📚 Subject-wise Performance")

        st.dataframe(subject_averages)
        st.bar_chart(subject_averages)

        highest_subject = subject_averages.idxmax()
        lowest_subject = subject_averages.idxmin()

        st.write("Best Subject:", highest_subject)
        st.write("Lowest Subject:", lowest_subject)

        st.subheader("Attendance vs Average")

        st.scatter_chart(
            data,
            x="Attendance",
            y="Average"
        )

        st.divider()

        st.subheader("📊 Attendance Analysis")

        low_attendance = data[
            data["Attendance"] < 75
        ]

        st.metric(
            "Students with Low Attendance",
            len(low_attendance)
        )

        st.dataframe(
            low_attendance,
            use_container_width=True
        )

        st.divider()

        st.subheader("⚠️ At-Risk Student Detection")

        at_risk_students = data[
            (data["Average"] < 50) |
            (data["Attendance"] < 75)
        ]

        st.metric(
            "At-Risk Students",
            len(at_risk_students)
        )

        st.dataframe(
            at_risk_students,
            use_container_width=True
        )

        st.divider()

        st.subheader("Performance Category Analysis")

        category_counts = data["Performance"].value_counts()

        st.bar_chart(category_counts)
        st.dataframe(category_counts)

        st.divider()

        st.subheader("📊 Student Average Distribution")

        data["Average Range"] = pd.cut(
            data["Average"],
            bins=[0, 40, 50, 60, 70, 80, 100],
            labels=[
                "0-40",
                "41-50",
                "51-60",
                "61-70",
                "71-80",
                "81-100"
            ],
            include_lowest=True
        )

        average_distribution = (
            data["Average Range"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(average_distribution)

        st.divider()

        st.subheader("📚 Subject Marks Distribution")

        subject_data = data[
            ["Maths", "Science", "English"]
        ]

        st.line_chart(subject_data)

    # PREDICTION PAGE
    elif page == "Prediction":

        st.header("🤖 Student Performance Prediction")

        st.write(
            "Enter marks to estimate the student's performance."
        )

        maths = st.number_input(
            "Maths Marks", 0, 100, 50
        )

        science = st.number_input(
            "Science Marks", 0, 100, 50
        )

        english = st.number_input(
            "English Marks", 0, 100, 50
        )

        attendance = st.number_input(
            "Attendance (%)", 0, 100, 80
        )

        if st.button("Predict Performance"):

            average = (maths + science + english) / 3

            prediction = performance_category(average)

            st.metric(
                "Average Marks",
                f"{average:.2f}%"
            )

            st.success(
                f"Predicted Performance: {prediction}"
            )

            if attendance < 75:
                st.warning(
                    "Low attendance. Improvement is recommended."
                )

else:
    st.info("Please upload a student CSV file.")
