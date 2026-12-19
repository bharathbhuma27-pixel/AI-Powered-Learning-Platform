
import streamlit as st

from ai_service import generate_notes
from pdf_reader import extract_pdf_text


def notes_generator_page():

    st.title("📝 Smart Notes Generator")

    st.write(
        "Transform your study material into clear, "
        "organised and easy-to-understand notes."
    )

    st.divider()

    input_method = st.radio(
        "Choose your study material",
        ["Enter a topic", "Upload PDF"],
        horizontal=True
    )

    study_text = ""

    # =====================================
    # TOPIC INPUT
    # =====================================

    if input_method == "Enter a topic":

        study_text = st.text_area(
            "Enter your topic or study material",
            height=200,
            placeholder="Example: Introduction to Machine Learning..."
        )

    # =====================================
    # PDF INPUT
    # =====================================

    else:

        uploaded_file = st.file_uploader(
            "Upload your study PDF",
            type=["pdf"],
            key="notes_pdf"
        )

        if uploaded_file:

            with st.spinner("Extracting PDF text..."):

                study_text, error = extract_pdf_text(
                    uploaded_file
                )

            if error:
                st.error(error)
                return

            st.success("PDF text extracted successfully!")

    st.divider()

    # =====================================
    # GENERATE NOTES
    # =====================================

    if st.button(
        "✨ Generate Smart Notes",
        use_container_width=True
    ):

        if not study_text.strip():

            st.warning(
                "Please enter a topic or upload a PDF."
            )

        else:

            with st.spinner(
                "EduAI is preparing your study notes..."
            ):

                notes = generate_notes(
                    study_text[:20000]
                )

            st.session_state.generated_notes = notes

    # =====================================
    # DISPLAY NOTES
    # =====================================

    if st.session_state.get("generated_notes"):

        st.divider()

        st.subheader("📚 Your Study Notes")

        st.markdown(
            st.session_state.generated_notes
        )

        st.download_button(
            "⬇️ Download Study Notes",
            data=st.session_state.generated_notes,
            file_name="EduAI_Study_Notes.txt",
            mime="text/plain",
            use_container_width=True
        )
