
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import database

# Initialize database
database.create_table()

# Page configuration
st.set_page_config(
    page_title="DevOps Activity Dashboard",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ DevOps Daily Activity Dashboard")
st.caption("Track your daily DevOps tasks and productivity")

# Add new task
st.sidebar.header("Add New Task")

with st.sidebar.form("task_form"):
    task_name = st.text_input("Task Name")

    category = st.selectbox(
        "Technology",
        ["AWS", "Jenkins", "Docker", "Kubernetes",
         "Terraform", "Python", "Linux", "Git",
         "Monitoring", "Other"]
    )

    status = st.selectbox(
        "Status",
        ["Completed", "In Progress", "Pending"]
    )

    hours = st.number_input(
        "Hours Spent",
        min_value=0.0,
        max_value=24.0,
        step=0.5
    )

    task_date = st.date_input("Task Date", value=date.today())

    description = st.text_area("Description")

    submit = st.form_submit_button("Save Task")

    if submit:
        if task_name.strip():
            database.add_task(
                task_name,
                category,
                status,
                hours,
                str(task_date),
                description
            )
            st.success("Task added successfully!")
            st.rerun()
        else:
            st.error("Please enter a task name.")

# Retrieve tasks
tasks = database.get_tasks()

if tasks:
    df = pd.DataFrame(
        tasks,
        columns=[
            "ID", "Task Name", "Category",
            "Status", "Hours", "Date", "Description"
        ]
    )

    df["Date"] = pd.to_datetime(df["Date"])

    # Date filters
    st.subheader("Task Filters")

    selected_category = st.selectbox(
        "Filter by Technology",
        ["All"] + sorted(df["Category"].unique().tolist())
    )

    filtered_df = df.copy()

    if selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["Category"] == selected_category
        ]

    # Dashboard metrics
    total = len(filtered_df)

    completed = len(
        filtered_df[filtered_df["Status"] == "Completed"]
    )

    in_progress = len(
        filtered_df[filtered_df["Status"] == "In Progress"]
    )

    pending = len(
        filtered_df[filtered_df["Status"] == "Pending"]
    )

    today = pd.Timestamp(date.today())

    today_tasks = len(
        filtered_df[filtered_df["Date"] == today]
    )

    today_completed = len(
        filtered_df[
            (filtered_df["Date"] == today) &
            (filtered_df["Status"] == "Completed")
        ]
    )

    st.subheader("Productivity Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed)
    col3.metric("In Progress", in_progress)
    col4.metric("Pending", pending)

    col5, col6 = st.columns(2)

    col5.metric("Today's Tasks", today_tasks)
    col6.metric("Today's Completed", today_completed)

    # Charts
    st.subheader("Task Analytics")

    chart1, chart2 = st.columns(2)

    with chart1:
        status_counts = (
            filtered_df["Status"]
            .value_counts()
            .reset_index()
        )

        status_counts.columns = ["Status", "Count"]

        fig = px.pie(
            status_counts,
            names="Status",
            values="Count",
            title="Task Status Distribution",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    with chart2:
        category_counts = (
            filtered_df["Category"]
            .value_counts()
            .reset_index()
        )

        category_counts.columns = ["Technology", "Tasks"]

        fig = px.bar(
            category_counts,
            x="Technology",
            y="Tasks",
            title="Tasks by Technology"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Daily completed task chart
    st.subheader("Daily Completed Tasks")

    daily = filtered_df[
        filtered_df["Status"] == "Completed"
    ].groupby("Date").size().reset_index(name="Tasks")

    if not daily.empty:
        fig = px.bar(
            daily,
            x="Date",
            y="Tasks",
            title="Completed Tasks Per Day"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No completed tasks available.")

    # Task details
    st.subheader("All Task Details")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # CSV download
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Task Report",
        data=csv,
        file_name="devops_task_report.csv",
        mime="text/csv"
    )

else:
    st.info("No tasks found. Add your first DevOps task using the sidebar.")
