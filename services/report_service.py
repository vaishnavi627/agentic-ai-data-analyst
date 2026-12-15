from pathlib import Path

def save_text_report(report: str, destination: str):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
    return str(path)
