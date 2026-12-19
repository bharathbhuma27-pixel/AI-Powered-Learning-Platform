
import streamlit as st
import pandas as pd
import plotly.express as px


def progress_page():

    st.title("📊 My Learning Progress")

    st.write(
        "Track your learning activity, study goals "
        "and achievements."
    )

    st.divider()

    # INITIALIZE SESSION DATA

    if "study_sessions" not in st.session_state:
        st.session_state.study_sessions = []

    if "weekly_goal" not in st.session_state:
        st.session_state.weekly_goal = 10

    # ADD STUDY SESSION

    st.subheader("➕ Record Study Time")

    with st.form("study_progress_form"):

        subject = st.text_input(
            "Subject",
            placeholder="Example: Python Programming"
        )

        hours = st.number_input(
            "Hours studied",
            min_value=0.5,
            max_value=24.0,
            step=0.5
        )

        submitted = st.form_submit_button(
            "Save Study Session",
            use_container_width=True
        )

        if submitted:

            if subject.strip():

                st.session_state.study_sessions.append({
                    "Subject": subject.strip(),
                    "Hours": hours
                })

                st.success("Study session saved!")
                st.rerun()

            else:
                st.warning("Please enter a subject.")

    st.divider()

    # CALCULATE STATISTICS

    sessions = st.session_state.study_sessions

    total_hours = sum(
        session["Hours"] for session in sessions
    )

    total_sessions = len(sessions)

    subjects = len(set(
        session["Subject"] for session in sessions
    ))

    col1, col2, col3 = st.columns(3)

    col1.metric("📚 Total Study Hours", f"{total_hours:.1f}")
    col2.metric("⏱️ Study Sessions", total_sessions)
    col3.metric("🎯 Subjects Studied", subjects)

    st.divider()

    # WEEKLY GOAL

    st.subheader("🎯 Weekly Study Goal")

    goal = st.number_input(
        "Set your weekly target (hours)",
        min_value=1,
        max_value=100,
        value=st.session_state.weekly_goal,
        step=1
    )

    st.session_state.weekly_goal = goal

    progress_value = min(total_hours / goal, 1.0)

    st.progress(progress_value)

    st.write(
        f"You have studied **{total_hours:.1f} / {goal} hours**."
    )

    if total_hours >= goal:
        st.success("🎉 Congratulations! Your study goal is complete.")
    else:
        st.info(
            f"{goal - total_hours:.1f} more hours to reach your goal."
        )

    st.divider()

    # SUBJECT CHART

    st.subheader("📈 Study Hours by Subject")

    if sessions:

        df = pd.DataFrame(sessions)

        chart_data = (
            df.groupby("Subject", as_index=False)["Hours"]
            .sum()
        )

        fig = px.bar(
            chart_data,
            x="Subject",
            y="Hours",
            color="Subject",
            title="Your Study Activity"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("📋 Study History")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Download Progress Report",
            data=df.to_csv(index=False),
            file_name="EduAI_Progress.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No study sessions recorded yet. "
            "Add your first session above!"
        )
