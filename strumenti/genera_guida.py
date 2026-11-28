"""Rigenera guida/index.html da README.md (pip install markdown)."""
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
md = (ROOT / "README.md").read_text(encoding="utf-8")
md = re.sub(r"^> Guida in versione telefono:.*\n", "", md, flags=re.M)
body = markdown.markdown(md, extensions=["tables", "sane_lists"])
body = body.replace('href="download/', 'href="../download/')
body = re.sub(r"<h1>Remote Fishing</h1>", "", body, count=1)
TEMPLATE = (ROOT / "strumenti" / "guida_template.html").read_text(encoding="utf-8")
(ROOT / "guida" / "index.html").write_text(TEMPLATE.replace("{{BODY}}", body), encoding="utf-8")
print("guida/index.html aggiornata")
