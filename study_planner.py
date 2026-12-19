
import streamlit as st

from ai_service import generate_ai_response


def study_planner_page():

    st.title("📅 AI Study Planner")

    st.write(
        "Create a personalised study schedule "
        "with help from EduAI."
    )

    st.divider()

    # STUDY PLAN SETTINGS

    st.subheader("🎯 Plan Your Learning")

    subject = st.text_input(
        "Subject or examination",
        placeholder="Example: Python Programming"
    )

    topics = st.text_area(
        "Topics you want to study",
        placeholder=(
            "Example:\n"
            "1. Python Basics\n"
            "2. Functions\n"
            "3. Object-Oriented Programming\n"
            "4. File Handling"
        ),
        height=130
    )

    col1, col2 = st.columns(2)

    with col1:

        hours = st.selectbox(
            "Daily study hours",
            [1, 2, 3, 4, 5, 6, 7, 8]
        )

    with col2:

        duration = st.selectbox(
            "Study plan duration",
            [7, 14, 21, 30]
        )

    priority = st.selectbox(
        "Learning priority",
        [
            "Balanced Learning",
            "Exam Preparation",
            "Concept Understanding",
            "Quick Revision"
        ]
    )

    st.divider()

    # GENERATE STUDY PLAN

    if st.button(
        "✨ Generate My Study Plan",
        use_container_width=True
    ):

        if not subject.strip():

            st.warning("Please enter your subject.")

        elif not topics.strip():

            st.warning("Please enter the topics you want to study.")

        else:

            prompt = f"""
Create a practical study timetable for a student.

Subject: {subject}

Topics:
{topics}

Daily available study hours: {hours}

Plan duration: {duration} days

Learning priority: {priority}

Include:

1. A clear day-by-day study timetable.
2. Topics to cover each day.
3. Recommended time allocation.
4. Practice activities.
5. Revision sessions.
6. Short breaks.
7. Weekly revision and self-assessment.
8. Final revision strategy.

Make the schedule realistic and easy to follow.
Use headings and tables where useful.
"""

            with st.spinner(
                "EduAI is preparing your personalised study plan..."
            ):

                result = generate_ai_response(
                    prompt,
                    system_prompt=(
                        "You are an experienced academic study planner. "
                        "Create realistic, organised and practical "
                        "study schedules for students."
                    ),
                    max_tokens=4000
                )

            st.session_state.study_plan = result

            st.success("Your study plan is ready!")

    # DISPLAY GENERATED PLAN

    if st.session_state.get("study_plan"):

        st.divider()

        st.subheader("📖 Your Personalised Study Plan")

        st.markdown(
            st.session_state.study_plan
        )

        st.download_button(
            "⬇️ Download Study Plan",
            data=st.session_state.study_plan,
            file_name="EduAI_Study_Plan.txt",
            mime="text/plain",
            use_container_width=True
        )
