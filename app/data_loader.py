from pathlib import Path


def load_documents(file_path: str = "data/space_docs.txt") -> list[str]:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Could not find data file: {file_path}")

    text = path.read_text(encoding="utf-8").strip()

    if not text:
        raise ValueError("The data file is empty.")

    # Split the text into chunks using double newlines.
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    if not chunks:
        raise ValueError("No valid chunks were created from the data file.")

    return chunks