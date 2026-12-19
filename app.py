
import streamlit as st

from database import initialize_database
from styles import load_styles
from auth import authentication_page
from dashboard import dashboard
from courses import courses_page
from materials import materials_page
from chatbot import assistant_page
from quiz import quiz_page
from pdf_summarizer import pdf_summarizer_page
from notes_generator import notes_generator_page
from flashcards import flashcards_page
from question_generator import question_generator_page
from study_planner import study_planner_page
from progress import progress_page
from bookmarks import bookmarks_page


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="EduAI | Learn Smarter",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================
# INITIALIZATION
# =========================================

initialize_database()
load_styles()

defaults = {
    "logged_in": False,
    "user": None,
    "page": "Dashboard",
    "public_page": "home",
    "messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================
# LANDING PAGE
# =========================================

def landing_page():

    st.write("")
    st.write("")

    # HERO SECTION

    st.markdown(
        "<div class='eyebrow'>✨ YOUR PERSONAL AI LEARNING COMPANION</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        # Learn Smarter.
        # Grow Faster.
        """
    )

    st.markdown(
        """
        Discover a smarter way to learn with AI.
        Understand difficult concepts, create notes,
        practise quizzes and achieve your learning goals.
        """
    )

    st.write("")

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        if st.button(
            "🚀 Get Started",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.auth_mode = "Register"
            st.session_state.public_page = "auth"
            st.rerun()

        c1, c2 = st.columns(2)

        with c1:
            if st.button("🔐 Login", use_container_width=True):
                st.session_state.auth_mode = "Login"
                st.session_state.public_page = "auth"
                st.rerun()

        with c2:
            if st.button("✨ Register", use_container_width=True):
                st.session_state.auth_mode = "Register"
                st.session_state.public_page = "auth"
                st.rerun()

    st.divider()

    # FEATURES

    st.markdown("## ✨ Explore EduAI Features")

    st.caption(
        "Powerful tools designed to make learning easier."
    )

    features = [
        ("🤖", "AI Learning Assistant",
         "Ask questions and understand difficult concepts with AI."),

        ("🧠", "Flashcards",
         "Remember important information through revision cards."),

        ("📄", "PDF Summariser",
         "Turn lengthy study documents into simple summaries."),

        ("🎯", "Quiz Generator",
         "Test your knowledge with AI-generated questions."),

        ("📝", "Smart Notes",
         "Generate organised notes from your learning materials."),

        ("📅", "Study Planner",
         "Create a study routine and manage your learning goals.")
    ]

    columns = st.columns(3)

    for index, feature in enumerate(features):

        emoji, title, description = feature

        with columns[index % 3]:

            with st.container(border=True):

                st.markdown(f"# {emoji}")
                st.markdown(f"### {title}")
                st.write(description)

    st.write("")
    st.divider()

    # MOTIVATION

    with st.container(border=True):

        st.markdown("## 💡 Your Learning Journey Starts Here!")

        st.write(
            "Every expert was once a beginner. "
            "Take your first step today towards smarter learning."
        )

        if st.button(
            "🎓 Join EduAI Today",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.auth_mode = "Register"
            st.session_state.public_page = "auth"
            st.rerun()

    st.write("")
    st.divider()

    st.markdown(
        "<div style='text-align:center;'>"
        "**🎓 EduAI**<br>"
        "Your Personal AI Learning Space<br>"
        "© 2026 EduAI. All rights reserved."
        "</div>",
        unsafe_allow_html=True
    )


# =========================================
# SIDEBAR NAVIGATION
# =========================================

def navigation():

    with st.sidebar:

        st.markdown("## 🎓 EduAI")
        st.caption("YOUR PERSONAL LEARNING SPACE")

        st.divider()

        st.markdown(
            f"### Hello, {st.session_state.user['name']}! 👋"
        )

        st.caption(st.session_state.user["email"])

        st.divider()

        pages = {
            "Dashboard": "🏠 Dashboard",
            "Courses": "📚 Courses",
            "Learning Materials": "📄 Learning Materials",
            "PDF Summariser": "📑 PDF Summariser",
            "AI Assistant": "🤖 AI Assistant",
            "Smart Notes": "📝 Smart Notes",
            "Flashcards": "🃏 Flashcards",
            "Question Generator": "❓ Question Generator",
            "Quiz": "🧠 Quiz",
            "Study Planner": "📅 Study Planner",
            "Progress": "📊 My Progress",
            "Bookmarks": "🔖 Bookmarks"
        }

        for page_name, page_label in pages.items():

            if st.button(
                page_label,
                key=f"nav_{page_name}",
                use_container_width=True
            ):
                st.session_state.page = page_name
                st.rerun()

        st.divider()

        if st.button("🚪 Logout", use_container_width=True):

            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.page = "Dashboard"
            st.session_state.public_page = "home"
            st.session_state.messages = []

            st.rerun()

        st.caption("EduAI © 2026")


# =========================================
# PAGE ROUTING
# =========================================

def show_selected_page():

    page = st.session_state.page

    page_functions = {
        "Dashboard": dashboard,
        "Courses": courses_page,
        "Learning Materials": materials_page,
        "PDF Summariser": pdf_summarizer_page,
        "AI Assistant": assistant_page,
        "Smart Notes": notes_generator_page,
        "Flashcards": flashcards_page,
        "Question Generator": question_generator_page,
        "Quiz": quiz_page,
        "Study Planner": study_planner_page,
        "Progress": progress_page,
        "Bookmarks": bookmarks_page
    }

    selected_function = page_functions.get(page)

    if selected_function:
        selected_function()
    else:
        st.warning("Page not found.")


# =========================================
# MAIN APPLICATION
# =========================================

def main():

    if st.session_state.logged_in:

        navigation()
        show_selected_page()

    elif st.session_state.public_page == "auth":

        authentication_page()

        st.divider()

        if st.button("← Back to Home"):

            st.session_state.public_page = "home"
            st.rerun()

    else:

        landing_page()


if __name__ == "__main__":
    main()
