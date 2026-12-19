
import streamlit as st

from ai_service import generate_ai_response
from pdf_reader import extract_pdf_text


def question_generator_page():

    st.title("❓ AI Question Generator")

    st.write(
        "Generate practice questions from your study "
        "topics and PDF documents."
    )

    st.divider()

    # =====================================
    # INPUT METHOD
    # =====================================

    input_method = st.radio(
        "Choose your input",
        ["Enter a topic", "Upload PDF"],
        horizontal=True
    )

    study_material = ""

    if input_method == "Enter a topic":

        study_material = st.text_area(
            "Enter your topic",
            placeholder="Example: Database Management Systems",
            height=130
        )

    else:

        uploaded_file = st.file_uploader(
            "Upload study PDF",
            type=["pdf"],
            key="question_pdf"
        )

        if uploaded_file:

            with st.spinner("Reading PDF..."):

                study_material, error = extract_pdf_text(
                    uploaded_file
                )

            if error:
                st.error(error)
                return

            st.success("PDF processed successfully!")

    # =====================================
    # QUESTION SETTINGS
    # =====================================

    col1, col2, col3 = st.columns(3)

    with col1:
        question_type = st.selectbox(
            "Question type",
            [
                "Multiple Choice",
                "Short Answer",
                "Long Answer",
                "Mixed Questions"
            ]
        )

    with col2:
        difficulty = st.selectbox(
            "Difficulty",
            [
                "Easy",
                "Medium",
                "Hard"
            ]
        )

    with col3:
        number = st.selectbox(
            "Number of questions",
            [5, 10, 15, 20]
        )

    # =====================================
    # GENERATE QUESTIONS
    # =====================================

    if st.button(
        "✨ Generate Questions",
        use_container_width=True
    ):

        if not study_material.strip():

            st.warning(
                "Please enter a topic or upload a PDF."
            )

        else:

            prompt = f"""
Create {number} educational questions.

Study material:
{study_material[:15000]}

Question type: {question_type}
Difficulty: {difficulty}

Include correct answers and explanations.
Use clear numbering and headings.
Base questions on the provided study material.
"""

            with st.spinner(
                "Generating your questions..."
            ):

                result = generate_ai_response(
                    prompt,
                    system_prompt=(
                        "You are an expert educational "
                        "assessment creator. Generate accurate "
                        "questions based on the supplied material."
                    ),
                    max_tokens=3000
                )

            st.session_state.generated_questions = result

    # =====================================
    # DISPLAY QUESTIONS
    # =====================================

    if st.session_state.get("generated_questions"):

        st.divider()

        st.subheader("📚 Generated Questions")

        st.markdown(
            st.session_state.generated_questions
        )

        st.download_button(
            "⬇️ Download Questions",
            data=st.session_state.generated_questions,
            file_name="EduAI_Questions.txt",
            mime="text/plain",
            use_container_width=True
        )
