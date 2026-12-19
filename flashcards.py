
import streamlit as st

from ai_service import generate_flashcards
from pdf_reader import extract_pdf_text


def flashcards_page():

    st.title("🧠 AI Flashcards")

    st.write(
        "Learn faster with AI-generated question "
        "and answer flashcards."
    )

    st.divider()

    # =====================================
    # INPUT METHOD
    # =====================================

    input_method = st.radio(
        "Choose your learning material",
        ["Enter a topic", "Upload PDF"],
        horizontal=True
    )

    study_material = ""

    if input_method == "Enter a topic":

        study_material = st.text_input(
            "Enter your topic",
            placeholder="Example: Python Programming"
        )

    else:

        uploaded_file = st.file_uploader(
            "Upload a PDF",
            type=["pdf"],
            key="flashcard_pdf"
        )

        if uploaded_file:

            with st.spinner("Reading PDF..."):

                study_material, error = extract_pdf_text(
                    uploaded_file
                )

            if error:
                st.error(error)
                return

            st.success("PDF successfully processed!")

    # =====================================
    # GENERATE FLASHCARDS
    # =====================================

    if st.button(
        "✨ Generate Flashcards",
        use_container_width=True
    ):

        if not study_material.strip():

            st.warning("Please provide a topic or PDF.")

        else:

            with st.spinner(
                "Creating your flashcards..."
            ):

                result = generate_flashcards(
                    study_material[:15000]
                )

            st.session_state.flashcard_content = result

            st.session_state.flashcard_topic = (
                study_material[:100]
            )

    # =====================================
    # DISPLAY FLASHCARDS
    # =====================================

    if st.session_state.get("flashcard_content"):

        st.divider()

        st.subheader("📚 Generated Flashcards")

        st.markdown(
            st.session_state.flashcard_content
        )

        st.download_button(
            "⬇️ Download Flashcards",
            data=st.session_state.flashcard_content,
            file_name="EduAI_Flashcards.txt",
            mime="text/plain",
            use_container_width=True
        )
