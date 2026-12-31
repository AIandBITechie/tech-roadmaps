"""Rebuild the offline reader from the Markdown files. Python 3.9+."""
import json
import re
import sys
sys.dont_write_bytecode = True
from draw import publish
from pathlib import Path

root = Path(__file__).resolve().parents[1]

def read(path):
    return (root / path).read_text(encoding="utf-8")

def grab(s, pattern):
    found = re.search(pattern, s, re.M)
    if not found:
        raise ValueError(pattern + " missing in " + s[:100])
    return found[1].strip()

def links(s):
    return re.findall(r"\[([^\]]+)\]\((https://[^)]+)\)",s)

def parse_flow(text, slug):
    groups = []
    for i, level in enumerate(['Beginner','Intermediate','Advanced','Expert']):
        section = text.split(f'### {i+1} · {level}\n\n',1)[1].split('**Checkpoint** ',1)
        modules = re.findall(r"^- \*\*(.+?)\*\* — (.*)$",section[0],re.M)
        parts = [[title, skills.split(' · ')] for title,skills in modules]
        check = section[1].split('\n')[0]
        assert len(parts)==3 and all(3<=len(s)<=4 for _,s in parts), slug
        assert check.endswith('?') and f'../docs/charts/{slug}.svg' in text and f'../docs/print/{slug}.pdf' in text, slug
        groups.append([parts,check])
    return groups

def make():
    lessons, tests = [], []
    for f in (root / "paths").glob("*.md"):
        md = read(f)
        blocks = md.split("\n\n")
        name = grab(md,r"^# (.+)$")
        parts = [blocks[blocks.index(f"### {i} · {level}")+1] for i,level in
                 enumerate(("Beginner","Intermediate","Advanced","Expert"),1)]
        nxt = grab(md,r"\*\*Continue with\*\* \[.*?\]\((.+?)\.md\)")
        lessons.append(dict(id=f.stem, name=name, group=blocks[0].split(" · ")[-1],
          project=grab(md,r"^## (.+)$"), seed=blocks[3].split("\n",1)[1], setup=blocks[4],
          parts=parts, show=blocks[blocks.index("## What to show")+1],
          question=blocks[blocks.index("## Check your understanding")+1],
          answer=blocks[blocks.index("</details>")-1], sources=links(md.split("## Read further")[-1]),
          flow=parse_flow(md,f.stem), next=nxt, lab="Try the sales lab" in md))
    lessons.sort(key=lambda x:x["name"].casefold())
    for section in ("practice","questions"):
        for f in sorted((root / section).glob("*.md")):
            md = read(f)
            chunks = md.split("\n## Reading and credits")[0].split("\n## ")
            items = []
            for s in chunks[1:]:
                q = s.split("\n")[0].split(" · ",1)[1]
                options = re.findall(r"^[AB]\. (.*)$",s,re.M)
                a = s.split("</summary>\n\n")[1].split("\n\n</details>")[0]
                ix = -1
                if options:
                    ix = "AB".index(a[2])
                    a = a.split(" — ",1)[1]
                items.append(dict(q=q,options=options,a=a,ix=ix))
            tests.append(dict(id=section+"/"+f.stem,title=grab(md,r"^# (.+)$"),
                intro=chunks[0].split("\n\n")[2],items=items,sources=links(md)))
    assert len({x["id"] for x in lessons})==100
    assert len({x["seed"] for x in lessons})==100
    assert all(x["next"] in {y["id"] for y in lessons} for x in lessons)
    assert all(len(x["sources"])>=2 and len(x["parts"])==4 for x in lessons)
    assert sum(len(t["items"]) for t in tests)==40
    assert sum(i["ix"]>=0 for t in tests for i in t["items"])==15
    assert len({q for p in lessons for _,q in p['flow']}) == 400
    publish(root,lessons)
    for f in root.rglob("*.md"):
        text=read(f)
        assert "Mohith Reddy" in text, f
        for url in re.findall(r"\]\(([^)]+)\)",text):
            if not url.startswith(("https://","#")):
                assert (f.parent/url).exists() or url=="docs/index.html", (f,url)
    return json.dumps([lessons,tests],ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")

if __name__=="__main__":
    out=root/"docs/index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(read("tools/reader.html").replace("/*CATALOG*/",make()),encoding="utf-8")
    print("Built 100 paths, 15 practice decisions and 25 questions. Local links and signatures checked.")
