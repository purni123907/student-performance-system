import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Student Performance System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Management System")

# Student Registration
st.header("Student Registration")

name = st.text_input("Student Name")
rollno = st.text_input("Roll Number")

m1 = st.number_input("Python Marks", min_value=0, max_value=100)
m2 = st.number_input("AI Marks", min_value=0, max_value=100)
m3 = st.number_input("ML Marks", min_value=0, max_value=100)

if st.button("Save Student"):

    total = m1 + m2 + m3
    average = total / 3

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "Fail"

    new_data = pd.DataFrame({
        "Name": [name],
        "Roll No": [rollno],
        "Python": [m1],
        "AI": [m2],
        "ML": [m3],
        "Total": [total],
        "Average": [average],
        "Grade": [grade]
    })

    file_name = "students.csv"

    if os.path.exists(file_name):
        new_data.to_csv(
            file_name,
            mode="a",
            header=False,
            index=False
        )
    else:
        new_data.to_csv(
            file_name,
            index=False
        )

    st.success("Student Saved Successfully")

# Display Report
st.header("Student Report")

if os.path.exists("students.csv"):

    df = pd.read_csv("students.csv")

    # Student Count
    st.metric("Total Students", len(df))

    # Search Student
    st.subheader("Search Student")

    search_name = st.text_input("Enter Student Name")

    if search_name:
        result = df[
            df["Name"].str.contains(
                search_name,
                case=False,
                na=False
            )
        ]
        st.dataframe(result)

    st.dataframe(df)

    # Top Performer
    top_student = df.loc[df["Average"].idxmax()]

    st.success(
        f"🏆 Top Performer: {top_student['Name']} "
        f"({top_student['Average']:.2f})"
    )

    # Bar Chart
    st.subheader("Student Average Marks")

    chart_data = df[["Name", "Average"]]

    st.bar_chart(
        chart_data.set_index("Name")
    )

    # Line Graph
    st.subheader("Detailed Graph")

    fig, ax = plt.subplots()

    ax.plot(
        df["Name"],
        df["Average"],
        marker="o"
    )

    ax.set_title("Average Marks Analysis")
    ax.set_xlabel("Student")
    ax.set_ylabel("Average")

    st.pyplot(fig)

    # Pie Chart
    st.subheader("Student Contribution")

    fig2, ax2 = plt.subplots()

    ax2.pie(
        df["Average"],
        labels=df["Name"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig2)

    # Download Button
    csv = df.to_csv(index=False)

    st.download_button(
        "📥 Download Report",
        csv,
        "student_report.csv",
        "text/csv"
    )

else:
    st.info("No student records found")