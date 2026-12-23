# Chat with PDF

Ask questions about a PDF and get answers with page numbers.
Built in Google Colab using Retrieval-Augmented Generation (RAG).

## How it works
1. Extract text from the PDF using pypdf
2. Split the text into 800-character chunks with 150 characters overlap
3. Convert chunks into embeddings using all-MiniLM-L6-v2
4. Find the 4 chunks most similar to the question
5. Gemini answers using only those chunks

## Tech stack
Python, Google Colab, pypdf, sentence-transformers, NumPy, Gemini API

## How to run
1. Open `chat_with_pdf.ipynb` in Google Colab
2. Create a Gemini API key in Google AI Studio
3. Add it in Colab Secrets as `GEMINI_API_KEY` and enable notebook access
4. Run the cells in order and upload a PDF when asked
5. Ask questions with `print(ask("your question"))`

## Tests
| Question | Result |
|---|---|
| What can we do to protect the planet? | Answered with page numbers |
| Who won the 2011 cricket world cup? (not in the PDF) | Said it doesn't know |

## Challenges
The Gemini API often returned 503 and 504 errors, so I added a
fallback that tries another model when one fails.

## Limitations
- Scanned PDFs are not supported (no OCR)
- Broad questions such as summaries only use 4 chunks, not the whole document
- No memory of earlier questions
