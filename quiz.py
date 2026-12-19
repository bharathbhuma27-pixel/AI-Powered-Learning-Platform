
import streamlit as st
import json
import re

from ai_service import generate_ai_response


def create_quiz(topic, difficulty, number):

    prompt = f"""
Create {number} multiple-choice questions about {topic}.

Difficulty: {difficulty}

Return ONLY valid JSON in this exact format:

{{
    "questions": [
        {{
            "question": "Question text",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option A",
            "explanation": "Explanation of the correct answer"
        }}
    ]
}}

Requirements:
- Exactly {number} questions.
- Four options per question.
- The answer must exactly match one option.
- Provide accurate explanations.
- Return valid JSON only.
"""

    result = generate_ai_response(
        prompt,
        system_prompt=(
            "You are an expert educational quiz generator. "
            "Return only valid JSON without Markdown formatting."
        ),
        max_tokens=4000
    )

    try:

        # Remove possible Markdown code fences.
        result = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            result.strip(),
            flags=re.IGNORECASE
        )

        quiz_data = json.loads(result)

        questions = quiz_data.get("questions", [])

        if len(questions) != number:
            return None

        for question in questions:

            if not all(
                key in question
                for key in [
                    "question",
                    "options",
                    "answer",
                    "explanation"
                ]
            ):
                return None

            if len(question["options"]) != 4:
                return None

            if question["answer"] not in question["options"]:
                return None

        return questions

    except (json.JSONDecodeError, AttributeError, TypeError):
        return None


def quiz_page():

    st.title("🎯 AI Quiz Challenge")

    st.write(
        "Test your knowledge with personalised "
        "AI-generated quizzes."
    )

    st.divider()

    # =====================================
    # QUIZ SETTINGS
    # =====================================

    if "active_quiz" not in st.session_state:
        st.session_state.active_quiz = []

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    st.subheader("⚙️ Create Your Quiz")

    topic = st.text_input(
        "Enter your quiz topic",
        placeholder="Example: Python Programming"
    )

    col1, col2 = st.columns(2)

    with col1:

        difficulty = st.selectbox(
            "Select difficulty",
            ["Easy", "Medium", "Hard"]
        )

    with col2:

        number = st.selectbox(
            "Number of questions",
            [5, 10, 15, 20]
        )

    # =====================================
    # GENERATE QUIZ
    # =====================================

    if st.button(
        "✨ Generate Quiz",
        use_container_width=True
    ):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            with st.spinner(
                "EduAI is creating your quiz..."
            ):

                questions = create_quiz(
                    topic,
                    difficulty,
                    number
                )

            if questions:

                st.session_state.active_quiz = questions
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False

                st.session_state.quiz_topic = topic

                st.success("Your quiz is ready!")

            else:

                st.error(
                    "Could not create a valid quiz. "
                    "Please try again."
                )

    # =====================================
    # DISPLAY QUIZ
    # =====================================

    questions = st.session_state.active_quiz

    if questions:

        st.divider()

        st.subheader(
            f"📚 Quiz: {st.session_state.quiz_topic}"
        )

        for index, question in enumerate(questions):

            st.markdown(
                f"**Question {index + 1}. {question['question']}**"
            )

            selected = st.radio(
                "Choose your answer",
                question["options"],
                index=None,
                key=f"quiz_answer_{index}",
                disabled=st.session_state.quiz_submitted
            )

            if selected:
                st.session_state.quiz_answers[index] = selected

            st.write("")

        # =====================================
        # SUBMIT QUIZ
        # =====================================

        if not st.session_state.quiz_submitted:

            if st.button(
                "Submit My Answers",
                use_container_width=True
            ):

                if len(st.session_state.quiz_answers) != len(questions):

                    st.warning(
                        "Please answer all questions before submitting."
                    )

                else:

                    st.session_state.quiz_submitted = True
                    st.rerun()

        # =====================================
        # RESULTS
        # =====================================

        if st.session_state.quiz_submitted:

            score = 0

            for index, question in enumerate(questions):

                selected = st.session_state.quiz_answers.get(index)

                if selected == question["answer"]:
                    score += 1

            percentage = (score / len(questions)) * 100

            st.divider()

            st.subheader("🏆 Your Quiz Results")

            col1, col2, col3 = st.columns(3)

            col1.metric("Correct Answers", score)

            col2.metric(
                "Wrong Answers",
                len(questions) - score
            )

            col3.metric(
                "Your Score",
                f"{percentage:.1f}%"
            )

            st.progress(percentage / 100)

            if percentage >= 80:
                st.success("Excellent work! You did amazing! 🎉")

            elif percentage >= 50:
                st.info("Good effort! Keep practising.")

            else:
                st.warning("Keep learning. You can improve!")

            st.divider()

            st.subheader("📝 Answer Review")

            for index, question in enumerate(questions):

                selected = st.session_state.quiz_answers[index]

                st.markdown(
                    f"**Question {index + 1}: "
                    f"{question['question']}**"
                )

                if selected == question["answer"]:
                    st.success(f"Your answer: {selected} — Correct!")

                else:
                    st.error(f"Your answer: {selected} — Incorrect")

                    st.info(
                        f"Correct answer: {question['answer']}"
                    )

                st.caption(
                    f"Explanation: {question['explanation']}"
                )

                st.write("")

            # =====================================
            # DOWNLOAD RESULTS
            # =====================================

            result_text = (
                f"EduAI Quiz Results\n"
                f"Topic: {st.session_state.quiz_topic}\n"
                f"Score: {score}/{len(questions)}\n"
                f"Percentage: {percentage:.1f}%\n"
            )

            st.download_button(
                "⬇️ Download Quiz Results",
                data=result_text,
                file_name="EduAI_Quiz_Results.txt",
                mime="text/plain",
                use_container_width=True
            )

            if st.button(
                "🔄 Start a New Quiz",
                use_container_width=True
            ):

                st.session_state.active_quiz = []
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False

                st.rerun()
