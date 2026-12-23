#!/usr/bin/env python3
"""Verificações do Números da Fonte SEO: páginas, sitemap, links, repetição, calculadora."""
import json, re, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
FORBIDDEN = ["junta forças","fala da fase","casamento","imagem inteira","ângulos",
             "junta fuerzas","habla de la fase","casamiento","imagen entera","ángulos"]

def main():
    errors = []
    htmls = sorted(DIST.rglob("*.html"))
    pages = [p for p in htmls if p.name == "index.html"]
    print(f"HTML total: {len(htmls)} | páginas index.html: {len(pages)}")
    pt = [p for p in pages if "/es/" not in str(p.relative_to(DIST)) and not str(p.relative_to(DIST)).startswith("es/")]
    print(f"PT: {len(pt)} | ES: {len(pages)-len(pt)}")

    # Sitemap bate com arquivos
    sm = (DIST/"sitemap.xml").read_text(encoding="utf-8")
    parts = re.findall(r"<loc>https?://[^/]+/(sitemap-\d+\.xml)</loc>", sm)
    locs = []
    for part in parts:
        locs += re.findall(r"<loc>https?://[^/]+([^<]*)</loc>", (DIST/part).read_text(encoding="utf-8"))
    if not parts:
        locs = re.findall(r"<loc>https?://[^/]+([^<]*)</loc>", sm)
    print(f"Sitemap URLs: {len(locs)}")
    missing = []
    for u in locs:
        f = DIST/"index.html" if u=="/" else DIST/u.strip("/")/"index.html"
        if not f.exists(): missing.append(u)
    if missing: errors.append(f"sitemap sem arquivo: {missing[:5]}")
    if len(locs) != len(pages): errors.append(f"sitemap {len(locs)} != páginas {len(pages)}")

    # Links internos + frases proibidas + títulos únicos + duplicação de frases
    broken = Counter(); forbidden_hits = Counter(); titles = Counter(); sentences = Counter()
    for p in htmls:
        text = p.read_text(encoding="utf-8")
        for href in re.findall(r'href="(/[^"#]*)"', text):
            if href.startswith("//"): continue
            href_path = href.split("?")[0]
            target = DIST/"index.html" if href_path=="/" else DIST/href_path.strip("/")
            ok = target.exists() or (target/"index.html").exists()
            if not ok: broken[href]+=1
        low = text.lower()
        for f in FORBIDDEN:
            if f in low: forbidden_hits[f]+=text.lower().count(f)
        m = re.search(r"<title>([^<]+)</title>", text)
        if m: titles[m.group(1)]+=1
        art = re.search(r"<article>(.*?)</article>", text, re.S)
        if art:
            plain = re.sub(r"<[^>]+>"," ",art.group(1))
            plain = re.sub(r"\s+"," ",plain).strip()
            for s in re.split(r"(?<=[.!?])\s+", plain):
                s=s.strip(" “”")
                if len(s)>25: sentences[s]+=1
    print(f"Links internos quebrados: {sum(broken.values())} {dict(list(broken.items())[:5])}")
    if broken: errors.append("links quebrados")
    print(f"Frases proibidas: {dict(forbidden_hits) or 'nenhuma'}")
    if forbidden_hits: errors.append("frases proibidas presentes")
    dup_titles = {t:c for t,c in titles.items() if c>1}
    print(f"Títulos duplicados: {len(dup_titles)} {list(dup_titles)[:3]}")
    if dup_titles: errors.append("títulos duplicados")
    dup_sent = {s:c for s,c in sentences.items() if c>1}
    print(f"Frases únicas nas leituras: {len(sentences)} | frases repetidas entre páginas: {len(dup_sent)}")
    for s,c in list(dup_sent.items())[:10]: print(f"  x{c}: {s[:110]}")
    if dup_sent: errors.append("frases repetidas entre páginas")

    # Calculadora via node (mesmo JS do site)
    js = """
const {calculateName}=require(process.argv[1]);
const tests=[['Gustavo','pt',478,1],['Jesús','es',139,4],['Jesus','pt',85,4],['Lara','pt',232,7],['Maria Silva','pt',null,null],['Niño','es',null,null],['Conceição','pt',null,null]];
for(const [n,l,total,root] of tests){const r=calculateName(n,l);
  console.log(n,l,'=',r.total,'raiz',r.root, r.items.map(x=>x.src+':'+x.heb+x.value).join(' '));
  if(total!==null&&(r.total!==total||r.root!==root)){console.error('FALHA',n);process.exit(1);}}
"""
    r = subprocess.run(["node","-e",js,str(DIST/"assets"/"app.js")],capture_output=True,text=True)
    print(r.stdout.strip())
    if r.returncode!=0:
        errors.append("calculadora falhou"); print(r.stderr.strip())

    total_bytes = sum(p.stat().st_size for p in DIST.rglob("*") if p.is_file())
    print(f"Peso total dist: {total_bytes/1024/1024:.1f} MB")
    if errors:
        print("ERROS:", "; ".join(errors)); sys.exit(1)
    print("TODAS AS VERIFICAÇÕES PASSARAM")

if __name__=="__main__":
    main()
