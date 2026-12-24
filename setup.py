from setuptools import setup

setup(
    name="chat-with-pdf",
    version="0.1.0",
    description="Ask questions about a PDF using RAG and Gemini",
    py_modules=[],
    install_requires=[
        "pypdf",
        "sentence-transformers",
        "google-genai",
        "numpy",
    ],
)
