"""Genera index.html a partir de recetas.txt (fuente editable) y template.html."""
import json, pathlib
root = pathlib.Path(__file__).parent
txt = (root / "recetas.txt").read_text(encoding="utf-8")
recetas = []
for b in txt.split("\n=== ")[1:]:
    lines = b.strip("\n").split("\n")
    r = {"titulo": lines[0].strip(), "seccion": None, "fotos": [], "tags": [], "link": None, "bloques": []}
    for l in lines[1:]:
        if l.startswith("@ "): r["seccion"] = l[2:].strip()
        elif l.startswith("tags:"): r["tags"] = [x.strip() for x in l[5:].split(",") if x.strip()]
        elif l.startswith("link:"): r["link"] = l[5:].strip()
        elif l.startswith("fotos:"): r["fotos"] = [int(x) if x.strip().isdigit() else x.strip() for x in l[6:].split(",") if x.strip()]
        elif l.startswith("# "): r["bloques"].append({"t": "h", "v": l[2:].strip()})
        elif l.startswith("- "): r["bloques"].append({"t": "li", "v": l[2:].strip()})
        elif l.strip() == "---": r["bloques"].append({"t": "hr"})
        elif l.strip(): r["bloques"].append({"t": "p", "v": l.strip()})
    recetas.append(r)
data = json.dumps(recetas, ensure_ascii=False).replace("</", "<\\/")
html = (root / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", data)
(root / "index.html").write_text(html, encoding="utf-8")
print(f"{len(recetas)} recetas -> index.html")
