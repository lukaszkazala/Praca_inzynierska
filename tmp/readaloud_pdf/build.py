from pathlib import Path
import re, os, subprocess, shutil, sys
sys.stdout.reconfigure(encoding="utf-8")
root=Path(__file__).resolve().parent
src=(root/"source.md").read_text(encoding="utf-8")
def escape(s):
    trans={"\\":r"\textbackslash{}","&":r"\&","%":r"\%","$":r"\$","#":r"\#","_":r"\_","{":r"\{","}":r"\}","~":r"\textasciitilde{}","^":r"\textasciicircum{}"}
    return "".join(trans.get(c,c) for c in s)
def inline(s):
    parts=re.split(r"(\$[^$\n]+\$|\*\*[^*\n]+\*\*)",s)
    out=[]
    for p in parts:
        if p.startswith("$") and p.endswith("$"): out.append(p)
        elif p.startswith("**") and p.endswith("**"): out.append(r"\textbf{"+inline(p[2:-2])+"}")
        else: out.append(escape(p))
    return "".join(out)
preamble=r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=18mm,top=17mm,bottom=18mm]{geometry}
\usepackage{fontspec}
\setmainfont{lmroman10-regular.otf}[BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf,BoldItalicFont=lmroman10-bolditalic.otf]
\setsansfont{lmsans10-regular.otf}[BoldFont=lmsans10-bold.otf]
\usepackage[polish]{babel}
\usepackage{amsmath,amssymb,array,longtable,booktabs,xcolor,graphicx}
\definecolor{ink}{HTML}{26377A}
\definecolor{muted}{HTML}{48536A}
\setlength{\parindent}{0pt}
\setlength{\parskip}{7pt}
\linespread{1.1}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.18}
\setlength{\emergencystretch}{3em}
\setlength{\abovedisplayskip}{8pt}
\setlength{\belowdisplayskip}{8pt}
\newsavebox{\formulaBox}
\newcommand{\formula}[1]{\par\begingroup\sbox{\formulaBox}{$\displaystyle #1$}\noindent\makebox[\linewidth][c]{\ifdim\wd\formulaBox>\linewidth\resizebox{\linewidth}{!}{\usebox{\formulaBox}}\else\usebox{\formulaBox}\fi}\par\endgroup}
\begin{document}
"""
out=[preamble]
lines=src.splitlines()
i=0
while i<len(lines):
    line=lines[i]
    if not line.strip(): i+=1;continue
    if line=="$$":
        block=[];i+=1
        while i<len(lines) and lines[i]!="$$": block.append(lines[i]);i+=1
        out.append("\\formula{\n"+"\n".join(block)+"\n}\n")
    elif line.startswith("|"):
        table=[]
        while i<len(lines) and lines[i].startswith("|"):
            cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?",c) for c in cells): table.append(cells)
            i+=1
        out.append(r"\begingroup\small\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.7cm}>{\raggedright\arraybackslash}p{13cm}@{}}"+"\n"+r"\toprule"+"\n")
        for j,row in enumerate(table):
            out.append(" & ".join(inline(x) for x in row)+r"\\"+"\n")
            if j==0:out.append(r"\midrule\endfirsthead"+"\n"+" & ".join(inline(x) for x in row)+r"\\\midrule\endhead"+"\n")
        out.append(r"\bottomrule\end{longtable}\endgroup"+"\n")
        continue
    elif line.startswith("# "):
        out.append(r"{\sffamily\color{ink}\LARGE\bfseries "+inline(line[2:])+r"\par}"+"\n"+r"\vspace{3mm}"+"\n")
    elif line.startswith("## "):
        if line.startswith("## Oznaczenia,"):out.append(r"\filbreak"+"\n")
        out.append(r"\section*{\sffamily\color{ink}"+inline(line[3:])+"}\n")
    elif re.match(r"\*\*Slajd \d+\.",line):
        out.append(r"\filbreak"+"\n"+r"{\sffamily\color{ink}\Large "+inline(line)+r"\par}"+"\n"+r"\vspace{2mm}"+"\n")
    elif line.startswith("**Odpowiedzi na trzy pytania"):
        out.append(r"\filbreak"+"\n"+r"{\sffamily\color{ink}\Large "+inline(line)+r"\par}"+"\n")
    elif line.startswith("> "):
        out.append(r"\begin{quote}\color{ink}"+inline(line[2:])+r"\end{quote}"+"\n")
    elif line.startswith("- "):
        out.append(r"\noindent\textbullet\quad "+inline(line[2:])+r"\par"+"\n")
    else:
        out.append(inline(line)+"\n\n")
    i+=1
out.append(r"\end{document}")
tex=root/"skrypt_do_czytania_nasdaq100.tex"
tex.write_text("".join(out),encoding="utf-8")
env=dict(os.environ)
env["TECTONIC_CACHE_DIR"]=str(root.parent/"tex-cache")
with (root/"compile.log").open("w",encoding="utf-8") as log:
    r=subprocess.run([env.get("CODEX_TECTONIC_PATH","tectonic"),"--keep-logs","-o",str(root),str(tex)],env=env,stdout=log,stderr=subprocess.STDOUT)
log=(root/"compile.log").read_text(encoding="utf-8")
print(log[-6000:])
if r.returncode:raise SystemExit(r.returncode)
dest=root.parent.parent/"skrypt_do_czytania_nasdaq100.pdf"
shutil.copy2(root/"skrypt_do_czytania_nasdaq100.pdf",dest)
print("PDF:",dest)

