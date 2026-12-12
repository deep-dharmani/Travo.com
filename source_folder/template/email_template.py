from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

def load_email_template():

    template_path = (
        BASE_DIR / "source_folder"
        / "template" / "email_verification.html"
    )

    return template_path.read_text(encoding="utf-8")