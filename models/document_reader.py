import os
from pypdf import PdfReader


def extract_pdf_text(file_path):

    print("")
    print("=" * 50)
    print("READING PDF")
    print(file_path)
    print("=" * 50)

    text = ""

    try:

        reader = PdfReader(file_path)

        for page_number, page in enumerate(reader.pages):

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

            print(
                "Page",
                page_number + 1,
                "processed"
            )

        text = text.strip()

        print("")
        print("EXTRACTED TEXT:")
        print(text[:3000])

        return text

    except Exception as error:

        print("")
        print("PDF ERROR:")
        print(error)

        return ""


def extract_document_text(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()

    if extension == ".pdf":

        return extract_pdf_text(
            file_path
        )

    elif extension == ".txt":

        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                return file.read()

        except Exception as error:

            print(
                "TEXT FILE ERROR:",
                error
            )

            return ""

    return ""
