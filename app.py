
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Job Application Tracker",
                   page_icon="💼", layout="wide")

st.title("💼 Job Application Tracker")
st.caption("Manage your job search journey in one place.")

if "jobs" not in st.session_state:
    st.session_state.jobs = []

st.divider()

st.subheader("📊 Dashboard")

df = pd.DataFrame(st.session_state.jobs)

total = len(df)
interviews = len(df[df["Status"] == "Interview"]) if total else 0
selected = len(df[df["Status"] == "Selected"]) if total else 0
rejected = len(df[df["Status"] == "Rejected"]) if total else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Applications", total)
c2.metric("Interviews", interviews)
c3.metric("Selected", selected)
c4.metric("Rejected", rejected)

st.divider()

st.subheader("➕ Add New Application")

with st.form("job_form"):
    col1, col2 = st.columns(2)

    with col1:
        company = st.text_input("Company Name")
        position = st.text_input("Job Position")

    with col2:
        job_date = st.date_input("Application Date", date.today())
        status = st.selectbox(
            "Application Status",
            ["Applied", "Interview", "Selected", "Rejected"]
        )

    notes = st.text_input("Additional Notes")

    submit = st.form_submit_button("Add Application")

    if submit:
        if company.strip() and position.strip():
            st.session_state.jobs.append({
                "Company": company,
                "Position": position,
                "Date": str(job_date),
                "Status": status,
                "Notes": notes
            })
            st.success("Application added successfully!")
            st.rerun()
        else:
            st.warning("Enter company and job position.")

st.divider()

st.subheader("📋 My Job Applications")

if st.session_state.jobs:
    df = pd.DataFrame(st.session_state.jobs)

    search = st.text_input("🔍 Search Company or Position")

    filtered = df[
        df["Company"].str.contains(search, case=False, na=False) |
        df["Position"].str.contains(search, case=False, na=False)
    ]

    st.dataframe(filtered, use_container_width=True)

    st.subheader("📈 Application Status Analysis")
    st.bar_chart(df["Status"].value_counts())

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Applications CSV",
        csv,
        "job_applications.csv",
        "text/csv"
    )

else:
    st.info("No applications yet. Add your first job application!")

st.divider()
st.caption("Job Application Tracker | Built with Python & Streamlit")
