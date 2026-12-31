"""Stop the daily blog drafts from all looking the same (owner 2026-12-30, after the 6th AdSense rejection).

    py -X utf8 pattern_check.py <draft.md>

Compares the draft with the 14 drafts numbered before it. Prints one line per problem and exits 1, or prints PASS.
"""
import re
import sys
from pathlib import Path

BANNED_TITLE = [
    (r"我[^，。：；?？!！]{0,6}(翻了?|數了?|查了?|挖了?|算了?)(一?[翻數查算])?(自己|我們)", "標題又是「我翻了／數了自己…」"),
    (r"[?？].{0,40}[：:]", "標題又是「問句?…：答案」"),
]
STOCK = ["誠實的限制", "一句話", "原文說了什麼", "來源說了什麼", "在吵什麼", "n=1"]


def number(p):
    m = re.match(r"(\d+)-", p.name)
    return int(m.group(1)) if m else -1


def parse(p):
    s = p.read_text(encoding="utf-8").replace("\r", "")
    _, front, body = s.split("---\n", 2)
    title = re.search(r"^title:\s*(.+)$", front, re.M).group(1).strip()
    return re.sub(r"^【[^】]*】", "", title), re.findall(r"^## +(.+)$", body, re.M), body


def main():
    draft = Path(sys.argv[1]).resolve()
    title, heads, body = parse(draft)
    prev = sorted((p for p in draft.parent.glob("*.md") if 0 <= number(p) < number(draft)), key=number)[-14:]
    bad = [msg for rx, msg in BANNED_TITLE if re.search(rx, title)]
    bad += [f"固定小標「{w}」：{h}" for h in heads for w in STOCK if w in h]
    used = {h.strip(): p.name for p in prev for h in parse(p)[1]}
    bad += [f"小標跟 {used[h.strip()]} 一樣：{h}" for h in heads if h.strip() in used]
    recent = prev[-3:]
    for phrase in ("真的嗎", "有錯請指正", "n=1", "Hacker News"):
        if phrase in body and len(recent) == 3 and all(phrase in parse(p)[2] for p in recent):
            bad.append(f"前三篇都用了「{phrase}」，這篇不要再用")
    print("\n".join("FAIL " + b for b in bad) if bad else "PASS")
    sys.exit(1 if bad else 0)


main()
