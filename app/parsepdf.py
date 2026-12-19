from io import BytesIO
from os import PathLike

import PyPDF2


def extract_text_from_pdf(pdf_source):
    if isinstance(pdf_source, (bytes, bytearray, memoryview)):
        with BytesIO(bytes(pdf_source)) as pdf_file:
            return _extract_text(pdf_file)

    if hasattr(pdf_source, "read"):
        if hasattr(pdf_source, "seek"):
            pdf_source.seek(0)
        return _extract_text(pdf_source)

    if isinstance(pdf_source, (str, PathLike)):
        with open(pdf_source, "rb") as pdf_file:
            return _extract_text(pdf_file)

    raise TypeError("pdf_source must be a filesystem path, binary file, or bytes")


def _extract_text(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    return "".join(page.extract_text() or "" for page in pdf_reader.pages)