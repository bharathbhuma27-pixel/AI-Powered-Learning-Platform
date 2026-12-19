
import time

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


def get_client():
    """Create the Gemini API client."""

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. Check your .env file."
        )

    return genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(timeout=120000)
    )


def generate_ai_response(
    prompt,
    system_instruction=None,
    system_prompt=None,
    max_tokens=2500,
    temperature=0.5,
    **kwargs
):
    """Generate a text response using Gemini."""

    instruction = system_prompt or system_instruction
    max_tokens = kwargs.get("max_output_tokens", max_tokens)

    try:
        client = get_client()

        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            instruction
                            or "You are EduAI, a friendly AI tutor. "
                               "Explain concepts simply with examples."
                        ),
                        temperature=temperature,
                        max_output_tokens=max_tokens
                    )
                )

                if response.text:
                    return response.text

                return "Gemini returned an empty response."

            except Exception:
                if attempt == 0:
                    time.sleep(2)
                    continue
                raise

    except Exception as error:
        return (
            f"Gemini API Error: {type(error).__name__}: {error}"
        )


def analyze_uploaded_file(
    file_bytes,
    mime_type,
    question="Explain this uploaded file."
):
    """Analyze an uploaded image or PDF using Gemini."""

    try:
        client = get_client()

        file_part = types.Part.from_bytes(
            data=file_bytes,
            mime_type=mime_type
        )

        prompt = f"""
        You are EduAI, a helpful AI learning assistant.

        Analyze the uploaded file carefully.

        Student's question:
        {question}

        Instructions:
        - Read the question or content in the file.
        - Explain the answer in simple language.
        - For maths, show the solution step by step.
        - For science, explain the important concepts.
        - For diagrams, describe the important parts.
        - For handwritten content, read it as accurately as possible.
        - If something is unclear, tell the student.
        - Do not invent missing information.

        Help the student understand, not just copy the answer.
        """

        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=[prompt, file_part],
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "You are EduAI, an expert AI tutor "
                            "who can understand images and PDF documents."
                        ),
                        temperature=0.4,
                        max_output_tokens=3000
                    )
                )

                if response.text:
                    return response.text

                return "I couldn't understand the uploaded file."

            except Exception:
                if attempt == 0:
                    time.sleep(2)
                    continue
                raise

    except Exception as error:
        return (
            f"File Analysis Error: {type(error).__name__}: {error}"
        )


def chatbot_response(prompt, history=None):

    conversation = []

    if history:
        for message in history:
            role = message.get("role")
            content = message.get("content", "")

            if role == "user":
                conversation.append(f"Student: {content}")

            elif role == "assistant":
                conversation.append(f"EduAI: {content}")

    conversation.append(f"Student: {prompt}")

    return generate_ai_response(
        "\n".join(conversation),
        system_instruction=(
            "You are EduAI, a helpful personal learning companion. "
            "Explain everything in simple words with examples."
        )
    )


def summarize_text(text, summary_type="Medium"):

    instructions = {
        "Short": "Write a brief summary with the main ideas.",
        "Medium": "Write a clear summary with all important points.",
        "Detailed": (
            "Write a comprehensive summary covering all major details."
        )
    }

    selected_instruction = instructions.get(
        summary_type,
        instructions["Medium"]
    )

    prompt = f"""
    Summarize the following PDF document.

    Summary type: {summary_type}

    Instructions:
    {selected_instruction}

    Use simple language.
    Do not invent information.

    DOCUMENT:
    {text}
    """

    return generate_ai_response(
        prompt,
        system_instruction="You are an expert PDF document summarizer."
    )


def generate_notes(topic):

    return generate_ai_response(
        f"Create organized study notes about {topic}, including "
        "definitions, explanations, examples and important points."
    )


def generate_flashcards(topic):

    return generate_ai_response(
        f"Create 10 question-and-answer flashcards about {topic}. "
        "Make the answers clear and easy to understand."
    )


def generate_quiz(topic):

    return generate_ai_response(
        f"Create a practice quiz about {topic} with 10 multiple-choice "
        "questions, four options, correct answers and explanations."
    )


def generate_questions(topic):

    return generate_ai_response(
        f"Generate 10 educational questions about {topic}, including "
        "short-answer, multiple-choice and long-answer questions."
    )
