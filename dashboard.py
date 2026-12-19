
import streamlit as st
from database import get_user_count


def dashboard():

    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">YOUR PERSONAL LEARNING SPACE</div>
            <h1>Welcome back! 👋</h1>
            <p>
                Keep learning, keep growing.
                Your AI-powered learning journey starts here.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # STATISTICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="stat-card">
                <h4>LEARNING PLATFORM</h4>
                <h2>🎓 EduAI</h2>
                <p>Ready to learn</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="stat-card">
                <h4>AI TOOLS</h4>
                <h2>06</h2>
                <p>Smart learning tools</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="stat-card">
                <h4>REGISTERED STUDENTS</h4>
                <h2>{get_user_count()}</h2>
                <p>EduAI community</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        """
        <div class="section-title">
            🚀 Explore AI Learning Tools
        </div>
        """,
        unsafe_allow_html=True
    )

    # LEARNING TOOLS

    tools = [
        (
            "🤖",
            "AI Chatbot",
            "Ask questions and learn with your AI assistant.",
            "AI Assistant"
        ),
        (
            "🧠",
            "Flashcards",
            "Create revision flashcards for any topic.",
            "Flashcards"
        ),
        (
            "📄",
            "PDF Summariser",
            "Convert lengthy PDF documents into summaries.",
            "PDF Summariser"
        ),
        (
            "📚",
            "Courses",
            "Explore learning subjects and courses.",
            "Courses"
        ),
        (
            "📝",
            "Smart Notes",
            "Generate organised notes from study materials.",
            "Smart Notes"
        ),
        (
            "🎯",
            "Quiz Generator",
            "Test your knowledge with AI-generated quizzes.",
            "Quiz"
        )
    ]

    columns = st.columns(3)

    for index, tool in enumerate(tools):

        emoji, title, description, page = tool

        with columns[index % 3]:

            st.markdown(
                f"""
                <div class="course-card">
                    <div style="font-size:38px;">
                        {emoji}
                    </div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                f"Explore {title} →",
                key=f"dashboard_{index}",
                use_container_width=True
            ):

                st.session_state.page = page
                st.rerun()

    st.write("")

    # MOTIVATION

    st.markdown(
        """
        <div class="auth-card">
            <h3>💡 Today's Learning Motivation</h3>
            <p>
                Every expert was once a beginner.
                Take one small step today towards your goals.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
