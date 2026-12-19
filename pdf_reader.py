
from pypdf import PdfReader


def extract_pdf_text(uploaded_file):
    """
    Extract text from an uploaded PDF file.
    Returns extracted text from all readable pages.
    """

    try:

        pdf_reader = PdfReader(uploaded_file)

        extracted_text = ""

        for page_number, page in enumerate(
            pdf_reader.pages,
            start=1
        ):

            page_text = page.extract_text()

            if page_text and page_text.strip():

                extracted_text += (
                    f"\n\n--- Page {page_number} ---\n"
                    f"{page_text.strip()}"
                )

        if not extracted_text.strip():

            return None, (
                "No readable text was found in this PDF. "
                "It may contain scanned images instead of text."
            )

        return extracted_text.strip(), None

    except Exception as error:

        return None, (
            f"Unable to read this PDF: {error}"
        )


def get_pdf_page_count(uploaded_file):
    """Return the number of pages in a PDF."""

    try:

        uploaded_file.seek(0)

        reader = PdfReader(uploaded_file)

        page_count = len(reader.pages)

        uploaded_file.seek(0)

        return page_count

    except Exception:

        return 0
