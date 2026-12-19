
import streamlit as st

from pdf_reader import extract_pdf_text, get_pdf_page_count


def materials_page():

    st.title("📚 Learning Materials")

    st.write(
        "Upload, organise and explore your study documents "
        "in one place."
    )

    st.divider()

    # INITIALIZE SESSION STATE

    if "learning_materials" not in st.session_state:
        st.session_state.learning_materials = {}

    # UPLOAD SECTION

    st.subheader("📤 Upload Study Material")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"],
        help="Upload your PDF notes, textbooks or study materials."
    )

    if uploaded_file is not None:

        file_name = uploaded_file.name

        if st.button(
            "➕ Add Material",
            use_container_width=True
        ):

            with st.spinner("Reading your document..."):

                text, error = extract_pdf_text(uploaded_file)

                if error:

                    st.error(error)

                else:

                    pages = get_pdf_page_count(uploaded_file)

                    st.session_state.learning_materials[file_name] = {
                        "text": text,
                        "pages": pages
                    }

                    st.success(
                        f"{file_name} added successfully!"
                    )

                    st.rerun()

    st.divider()

    # MATERIAL STATISTICS

    materials = st.session_state.learning_materials

    col1, col2 = st.columns(2)

    col1.metric(
        "Uploaded Documents",
        len(materials)
    )

    total_pages = sum(
        material["pages"]
        for material in materials.values()
    )

    col2.metric(
        "Total Pages",
        total_pages
    )

    st.divider()

    # DISPLAY MATERIALS

    st.subheader("📖 Your Study Library")

    if not materials:

        st.info(
            "No study materials uploaded yet. "
            "Upload your first PDF to get started."
        )

    else:

        for file_name, material in list(materials.items()):

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"### 📄 {file_name}"
                    )

                    st.caption(
                        f"{material['pages']} pages"
                    )

                with col2:

                    if st.button(
                        "🗑️",
                        key=f"delete_{file_name}",
                        help="Remove this document"
                    ):

                        del st.session_state.learning_materials[file_name]

                        st.rerun()

                with st.expander("Read Document"):

                    st.text_area(
                        "Extracted PDF Text",
                        value=material["text"],
                        height=300,
                        key=f"material_text_{file_name}"
                    )

                    st.download_button(
                        "⬇️ Download Extracted Text",
                        data=material["text"],
                        file_name=f"{file_name}.txt",
                        mime="text/plain",
                        key=f"download_{file_name}"
                    )
