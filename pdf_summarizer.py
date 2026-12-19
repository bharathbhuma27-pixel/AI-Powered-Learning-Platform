
import streamlit as st

from pdf_reader import (
    extract_pdf_text,
    get_pdf_page_count
)

from ai_service import summarize_text


def pdf_summarizer_page():

    # =====================================
    # PAGE HEADER
    # =====================================

    st.title("📄 AI PDF Summariser")

    st.write(
        "Upload your study PDF and let EduAI "
        "convert lengthy documents into easy summaries."
    )

    st.divider()

    # =====================================
    # PDF UPLOAD
    # =====================================

    uploaded_file = st.file_uploader(
        "Upload your PDF document",
        type=["pdf"],
        help="Choose a text-based PDF document."
    )

    if uploaded_file is None:

        st.info(
            "📌 Upload a PDF document to begin summarising."
        )

        st.markdown("""
            ### ✨ What you can do here

            - Generate short summaries.
            - Generate detailed summaries.
            - Understand important concepts.
            - Extract key points.
            - Download your summary.
        """)

        return

    # =====================================
    # PDF INFORMATION
    # =====================================

    page_count = get_pdf_page_count(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "PDF Document",
            uploaded_file.name
        )

    with col2:
        st.metric(
            "Total Pages",
            page_count
        )

    st.divider()

    # =====================================
    # EXTRACT PDF TEXT
    # =====================================

    with st.spinner("Reading your PDF document..."):

        extracted_text, error = extract_pdf_text(
            uploaded_file
        )

    if error:

        st.error(error)
        return

    st.success("PDF successfully uploaded and processed!")

    with st.expander("Preview extracted document text"):

        st.text(extracted_text[:5000])

    # =====================================
    # SUMMARY OPTIONS
    # =====================================

    st.subheader("⚙️ Summary Settings")

    summary_type = st.selectbox(
        "Choose summary length",
        [
            "Short",
            "Medium",
            "Detailed"
        ]
    )

    if summary_type == "Short":
        max_length = 1000

    elif summary_type == "Medium":
        max_length = 2000

    else:
        max_length = 4000

    # =====================================
    # GENERATE SUMMARY
    # =====================================

    if st.button(
        "✨ Generate AI Summary",
        use_container_width=True
    ):

        if not extracted_text.strip():

            st.warning("No PDF text available.")

        else:

            # Keep the input within a manageable size.
            document_text = extracted_text[:25000]

            with st.spinner(
                "EduAI is analysing your document..."
            ):

                summary = summarize_text(
                    document_text,
                    summary_type=summary_type
                )

            st.session_state.pdf_summary = summary

            st.session_state.pdf_summary_filename = (
                uploaded_file.name
            )

    # =====================================
    # DISPLAY SUMMARY
    # =====================================

    if st.session_state.get("pdf_summary"):

        st.divider()

        st.subheader("📚 Your AI Generated Summary")

        st.markdown(
            st.session_state.pdf_summary
        )

        st.download_button(
            label="⬇️ Download Summary",
            data=st.session_state.pdf_summary,
            file_name="EduAI_PDF_Summary.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.success("Your PDF summary is ready!")
