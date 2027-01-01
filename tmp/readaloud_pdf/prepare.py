from pathlib import Path
import sys
sys.stdout.reconfigure(encoding="utf-8")
root=Path(__file__).resolve().parent
s=(root.parent/"script_pdf"/"build.py").read_text(encoding="utf-8")
s=s.replace("skrypt_prezentacji_nasdaq100","skrypt_do_czytania_nasdaq100")
s=s.replace(r"\documentclass[10pt,a4paper]",r"\documentclass[11pt,a4paper]")
s=s.replace(r"\setlength{\parskip}{5pt}",r"\setlength{\parskip}{7pt}"+"\n"+r"\linespread{1.1}")
s=s.replace(r"\clearpage",r"\filbreak")
(root/"build.py").write_text(s,encoding="utf-8")
print("Przygotowano kompilację PDF.")

