import os
import sys
from pypdf import PdfReader

script_dir = os.path.dirname(__file__)
workspace_root = os.path.abspath(os.path.join(script_dir, ".."))

def find_pdf(root):
    candidates = []
    for r, dirs, files in os.walk(root):
        for f in files:
            if f.lower().endswith('.pdf'):
                candidates.append(os.path.join(r, f))
    if not candidates:
        return None
    for c in candidates:
        name = os.path.basename(c).lower()
        if 'compte' in name or 'final' in name:
            return c
    return candidates[0]

pdf_path = find_pdf(workspace_root)
if not pdf_path:
    print(f"Erreur: aucun fichier PDF trouvé sous {workspace_root}.")
    print("Placez 'compte rendu final.pdf' au niveau racine du workspace et réessayez.")
    sys.exit(1)

out_path = os.path.join(script_dir, "compte_rendu_final.txt")

try:
    reader = PdfReader(pdf_path)
except FileNotFoundError:
    print(f"Erreur: le fichier PDF spécifié est introuvable: {pdf_path}")
    sys.exit(1)

texts = []
for page in reader.pages:
    text = page.extract_text()
    if text:
        texts.append(text)

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n\n".join(texts))

print(f"Extraction terminée, fichier enregistré -> {out_path}")
