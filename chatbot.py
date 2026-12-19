
import streamlit as st

from ai_service import (
    chatbot_response,
    analyze_uploaded_file
)


def assistant_page():

    # ---------------- PAGE HEADER ----------------

    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">
                YOUR PERSONAL AI LEARNING COMPANION
            </div>
            <h1>🤖 EduAI Assistant</h1>
            <p>
                Ask questions, upload images or PDFs, and learn smarter.
                Your personal AI tutor is always ready to help.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- SESSION STATE ----------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "pending_question" not in st.session_state:
        st.session_state.pending_question = ""

    # ---------------- CHAT HEADING ----------------

    st.markdown("### 💬 Learning Conversation")

    # ---------------- WELCOME SCREEN ----------------

    if not st.session_state.messages:

        st.info(
            """
            👋 **Hello! I'm EduAI!**

            Ask me questions, upload images or PDFs,
            and I'll help you understand them step by step.
            """
        )

        suggestions = [
            "Explain Python in simple words",
            "What is Artificial Intelligence?",
            "Explain photosynthesis",
            "Teach me algebra basics"
        ]

        st.caption("✨ Try asking me:")

        cols = st.columns(2)

        for index, suggestion in enumerate(suggestions):

            with cols[index % 2]:

                if st.button(
                    suggestion,
                    key=f"suggestion_{index}",
                    use_container_width=True
                ):
                    st.session_state.pending_question = suggestion
                    st.rerun()

    # ---------------- DISPLAY CHAT HISTORY ----------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            if message.get("file_name"):
                st.caption(
                    f"📎 {message['file_name']}"
                )

            if message.get("image_bytes"):
                st.image(
                    message["image_bytes"],
                    width=300
                )

            st.markdown(message["content"])

    # ---------------- CLEAR CONVERSATION ----------------

    if st.session_state.messages:

        if st.button(
            "🗑️ Clear Conversation",
            use_container_width=False
        ):
            st.session_state.messages = []
            st.session_state.pending_question = ""
            st.rerun()

    st.divider()

    # ---------------- FILE UPLOAD ----------------

    st.markdown("### 📎 Attach an Image or PDF")

    uploaded_file = st.file_uploader(
        "Choose an image or PDF",
        type=["png", "jpg", "jpeg", "webp", "pdf"],
        key="chat_upload"
    )

    file_bytes = None
    mime_type = None

    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()
        mime_type = uploaded_file.type

        if mime_type and mime_type.startswith("image/"):

            st.image(
                file_bytes,
                caption="Your image is ready to send",
                width=350
            )

        elif mime_type == "application/pdf":

            st.success(
                f"📄 PDF attached: {uploaded_file.name}"
            )

        st.caption(
            "Your file is attached. Type your question below "
            "and click Send to EduAI."
        )

    # ---------------- QUESTION INPUT ----------------

    with st.form(
        "eduai_chat_form",
        clear_on_submit=True
    ):

        prompt = st.text_area(
            "Your question",
            placeholder=(
                "Ask something about your uploaded image or PDF, "
                "or type any learning question..."
            ),
            height=100,
            key="chat_question"
        )

        submitted = st.form_submit_button(
            "🚀 Send to EduAI",
            use_container_width=True
        )

    # ---------------- SUGGESTION HANDLING ----------------

    if st.session_state.pending_question:

        prompt = st.session_state.pending_question
        st.session_state.pending_question = ""
        submitted = True

        # Suggestions should be normal text questions,
        # not questions about an old attached file.
        uploaded_file = None
        file_bytes = None
        mime_type = None

    # ---------------- PROCESS QUESTION ----------------

    if submitted:

        if not prompt.strip() and uploaded_file is None:

            st.warning(
                "Please type a question or attach an image/PDF."
            )

        else:

            user_prompt = (
                prompt.strip()
                if prompt.strip()
                else "Please explain this uploaded file in simple words."
            )

            # Save user message
            user_message = {
                "role": "user",
                "content": user_prompt
            }

            if uploaded_file is not None:

                user_message["file_name"] = uploaded_file.name

                if mime_type and mime_type.startswith("image/"):
                    user_message["image_bytes"] = file_bytes

            st.session_state.messages.append(user_message)

            # Display user message
            with st.chat_message("user"):

                st.markdown(user_prompt)

                if uploaded_file is not None:

                    st.caption(
                        f"📎 {uploaded_file.name}"
                    )

                    if mime_type and mime_type.startswith("image/"):
                        st.image(
                            file_bytes,
                            width=300
                        )

            # Generate AI response
            with st.chat_message("assistant"):

                try:

                    with st.spinner(
                        "🤖 EduAI is thinking..."
                    ):

                        if uploaded_file is not None:

                            response = analyze_uploaded_file(
                                file_bytes=file_bytes,
                                mime_type=mime_type,
                                question=user_prompt
                            )

                        else:

                            history = (
                                st.session_state.messages[:-1]
                            )

                            response = chatbot_response(
                                user_prompt,
                                history
                            )

                    if (
                        not isinstance(response, str)
                        or not response.strip()
                    ):
                        response = (
                            "I couldn't generate an answer. "
                            "Please try again."
                        )

                    st.markdown(response)

                except Exception as error:

                    response = (
                        "Sorry, something went wrong.\n\n"
                        f"Error: {str(error)}"
                    )

                    st.error(response)

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

            st.rerun()
