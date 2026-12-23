"""Read only the public five-post list. Never execute downloaded content."""
import json
import re
from pathlib import Path
from urllib.request import urlopen
from datetime import date


def refresh(data, root=Path(".")):
    rows = json.loads(data)
    if len(rows)!=5 or len({r["id"] for r in rows})!=5:
        raise ValueError("Expected five distinct posts")
    lines = []
    for r in rows:
        key, title = r["id"], r["title"]
        day = date.fromisoformat(r["date"])
        if not re.fullmatch(r"\d{8,16}",key) or re.search(r"[\r\n\[\]<>@\\]|https?://",title):
            raise ValueError("Invalid post metadata")
        lines.append(f"- {day} · [{title}](https://blog.naver.com/study_611/{key})")
    p = root/"README.md"
    text = p.read_text(encoding="utf8")
    start, end = "<!-- latest -->", "<!-- /latest -->"
    if text.count(start)!=1 or text.count(end)!=1:
        raise ValueError("README markers missing")
    p.write_text(text.split(start)[0]+start+"\n"+"\n".join(lines)+"\n"+end+text.split(end)[1],encoding="utf8",newline="\n")


if __name__ == "__main__":
    with urlopen("https://raw.githubusercontent.com/yeongjinjoo/data-analysis-studio/main/learning/ai-blog/latest.json", timeout=20) as response:
        refresh(response.read(20000))
