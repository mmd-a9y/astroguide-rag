import os

from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
from google import genai

from app.rag_pipeline import RAGPipeline
from app.prompts import build_prompt

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set. Please check your .env file.")


client = genai.Client(api_key=GEMINI_API_KEY)

# Creates the FastAPI application.
app = FastAPI(
    title="AstroGuide AI",
    description="A simple RAG-based astronomy assistant using FAISS and Gemini.",
    version="0.4.0"
)

# Build the retrieval pipeline once at startup.
rag = RAGPipeline(top_k=3)


@app.get("/")
def root():

    return {"message": "AstroGuide AI with Gemini is running."}


@app.get("/ask")
def ask(question: str):

    try:
        if not question.strip():
            raise ValueError("Question cannot be empty.")

        # Retrieve the most relevant chunks from FAISS.
        retrieved = rag.retrieve(question)

        # Combine them into one context block for the prompt.
        context = "\n".join(item["text"] for item in retrieved)

        # Build the prompt.
        prompt = build_prompt(context=context, question=question)

        # Call Gemini.
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        # Return structured output.
        return {
            "question": question,
            "retrieved_chunks": retrieved,
            "answer": response.text
        }

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Internal error: {str(exc)}")