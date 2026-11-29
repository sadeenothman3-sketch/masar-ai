from pypdf import PdfReader


def read_cv(pdf_file) -> str:
    """بتقرأ ملف PDF وبترجع النص اللي فيه"""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"
    return text.strip()


if __name__ == "__main__":
    text = read_cv("private/my_cv.pdf")
    print(text[:1000])  # بنطبع أول 1000 حرف بس للتجربة