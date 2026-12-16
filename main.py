"""2 A.M. bank text, filed by the balance itself."""
from pathlib import Path

TEXT = "Hi, it's your balance: $12.41. That $74 emergency pickle, delivered at 2 A.M. by a man named Chad, was neither an emergency nor, legally, dinner."
assert len(TEXT) <= 179

def send():
    box = Path("/output")
    try:
        box.mkdir(parents=True, exist_ok=True)
    except OSError:
        box = Path("output"); box.mkdir(exist_ok=True)
    (box/"entry.txt").write_text(TEXT+"\n", encoding="utf-8")

if __name__ == "__main__":
    send(); print(TEXT)
