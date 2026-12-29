from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

def load_documents():
    documents = []
    for file_path in DATA_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")
        documents.append(
            {
                "source": file_path.name,
                "content": content
            }
        )

    return documents