from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

def load_email_template():

    template_path = (
        BASE_DIR /"Bus_tickets_arrangement"/"template" / "email_verification.html"
    )

    return template_path.read_text(encoding="utf-8")

def load_code_template():

    template_path = (
        BASE_DIR /"Bus_tickets_arrangement"/"template" / "code_email_template.html"
    )

    return template_path.read_text(encoding="utf-8")