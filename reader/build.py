"""用 Pandoc 将仓库内的教材生成一个支持离线阅读的 HTML 文件。"""
from base64 import b64encode
from csv import reader
from html import escape
from io import BytesIO
from pathlib import Path
import json
import re
import subprocess
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from map_data import build_map, review_cards, markdown

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
TITLE = README.splitlines()[0][2:]
FILES = sorted((ROOT / "examples").glob("*.py")) + sorted((ROOT / "examples").glob("*.csv")) + [
    ROOT / "requirements.txt"]
PAGES = [ROOT / name for name in re.findall(r'\]\(((?:chapters|projects)/\w+\.md)\)', README.split('## 全书目录')[1])]
assert len(PAGES) == len(set(PAGES)) == 25


def anchor(key):
    # 旧版的 c05 等短链接仍指向原主题。项目字母编号不变。
    return ("ch" if key.isdigit() else "c") + key


def encode(data):
    return b64encode(data).decode("ascii")


def bundle():
    out = BytesIO()
    with ZipFile(out, "w") as z:
        for file in FILES:
            z.writestr(ZipInfo(file.relative_to(ROOT).as_posix()), file.read_bytes(), ZIP_DEFLATED)
    return "data:application/zip;base64," + encode(out.getvalue())


def resolve(match):
    link = match.group(1)
    name = Path(link)
    if link.startswith("https://"):
        return f'href="{link}" target="_blank" rel="noopener noreferrer"'
    if name.suffix == ".md":
        assert name.stem in IDS
        return f'href="#{anchor(name.stem)}"'
    file = next(f for f in FILES if f.name == name.name)
    return f'download="{file.name}" href="data:application/octet-stream;base64,{encode(file.read_bytes())}"'


MATH_NS = "http://www.w3.org/1998/Math/MathML"
ET.register_namespace("", MATH_NS)


def math_box(match):
    """由 HTML 容器滚动，保留浏览器原生 MathML 排版与 TeX 注释。"""
    raw = match.group()
    if 'accent="true"' in raw or 'mathvariant="' in raw:
        math = ET.fromstring(raw)
        for node in math.iter():
            # Pandoc 已将特殊字形编码成数学 Unicode 字符。
            if node.get("mathvariant") in ("double-struck", "script", "bold"):
                del node.attrib["mathvariant"]
            if node.tag in (f"{{{MATH_NS}}}mover", f"{{{MATH_NS}}}munder"):
                if node[-1].attrib.pop("accent", None) == "true":
                    node.set("accent" if node.tag.endswith("mover") else "accentunder", "true")
        raw = ET.tostring(math, encoding="unicode", short_empty_elements=False)
    style = "eq block" if 'display="block"' in raw else "eq"
    return f'<span class="{style}">{raw}</span>'


def render(source, page_id):
    # GitHub 用反引号保护易被 Markdown 误读的符号。交给 Pandoc 前恢复为 TeX。
    source = re.sub(r'^```math\n([\s\S]*?)\n```$', r'$$\n\1\n$$', source, flags=re.M)
    source = re.sub(r'\$`([^`\n]+)`\$', r'$\1$', source)
    result = subprocess.run([
        "pandoc", "-f", "gfm+tex_math_dollars", "-t", "html5", "--mathml",
        "--syntax-highlighting=none", "--wrap=none", "--fail-if-warnings"
    ], input=source, text=True, capture_output=True, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(page_id + " " + result.stderr)
    html = re.sub('href="([^"]+)"', resolve, result.stdout)
    expected = len(re.findall(r'\$\$[\s\S]*?\$\$|\$[^\n$]+\$', source))
    if html.count("<math ") != expected:
        raise ValueError(f"{page_id} 有公式未渲染")
    html = re.sub(r'<math\b.*?</math>', math_box, html, flags=re.S)
    numbers = iter(range(1, 200))
    html = re.sub(r'(<h[123]) id="[^"]*"', lambda m: f'{m[1]} id="{page_id}-s{next(numbers)}"', html)
    html = html.replace("<table", '<div class="tablewrap"><table').replace("</table>", "</table></div>")
    return html


def article(file, idx):
    part = "案例" if file.stem == "B" else "项目" if file.stem.isalpha() else "第"
    ident = anchor(file.stem)
    content = file.read_text(encoding="utf-8").split("\n---\n\n")[0]
    title, name = content.splitlines()[0][2:].split("　", 1)
    hours = re.search(r"·　(\d+(?:\.5)?) 小时", content).group(1)
    body = render(content, ident)
    sub = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', body)
    toc = ''.join(f'<a href="#{ref}">{heading.split("　·")[0]}</a>' for ref, heading in sub)
    head, rest = body.split('<h2 ', 1)
    head = head.replace(f'{title}　{name}</h1>', f'<span>{title}</span>{name}</h1>')
    head = head.replace('<p>先修', '<p class="meta">先修', 1)
    head = re.sub(r'第 ([\d、]+) 章', lambda m: '第 ' + '、'.join(
        f'<a href="#{anchor(i)}">{i}</a>' for i in m.group(1).split('、')) + ' 章'
        if m.group(1) != file.stem else m.group(0), head)
    body = head + f'<nav class="sub">{toc}</nav><h2 ' + rest
    if part == "第":
        assert len(sub) == 7, file.name
        body = re.sub(r'(先做判断</h2>\s*)<ol[^>]*>', r'\1<ol class="quiz">', body, count=1)
        assert '<ol class="quiz">' in body
        if file.stem in {"04", "05", "09", "14", "18", "19", "20"}:
            body = body.replace('>动手实验</h2>', '>动手实验</h2><div class="lab" hidden></div>')
    elif file.stem == "A":
        body = body.replace('<summary>核对四组成本和治具时间线</summary>',
                            '<summary>核对四组成本和治具时间线</summary><div class="gantt" hidden></div>')
    prev = f'<a href="#{anchor(PAGES[idx-1].stem)}">← {NAMES[idx-1]}</a>' if idx else '<a href="#setup">← 准备环境</a>'
    after = f'<a href="#{anchor(PAGES[idx+1].stem)}">{NAMES[idx+1]} →</a>' if idx + 1 < len(PAGES) else '<a class="js" href="#record">查看学习记录 →</a>'
    return f"""<article class="page lesson" id="{ident}" data-hours="{hours}" data-name="{escape(name)}">
    {body}
    <section class="journal js">
      <label for="memo{ident}">复盘笔记</label>
      <textarea id="memo{ident}" placeholder="哪一步改变了你的判断？下次准备怎样检查？"></textarea>
      <div class="line"><label><input type="checkbox"> 已学完本{part if part != '第' else '章'}</label>
      <label>实际用时 <input type="number" aria-label="实际用时（分钟）" min="0" step="1" max="99999"> 分钟</label></div>
    </section>
    <footer>{prev}<a href="#home">全书目录</a>{after}</footer>
    </article>"""


IDS = [p.stem for p in PAGES]
NAMES = [p.read_text(encoding="utf-8").splitlines()[0].split("　", 1)[1] for p in PAGES]
toc = README.split("## 全书目录")[1].split("## 实验与复核")[0]
groups = re.split(r'### (第.篇　.+?)　·　(\d+) 小时\n', toc)[1:]
side, cards = [], []
for title, hours, table in zip(groups[::3], groups[1::3], groups[2::3]):
    rows = re.findall(r'\| \[(\w+)　(.+?)\]\(.+?\) \| (.+?) \| (\d+(?:\.5)?) \|', table)
    side.append(f'<section><h3>{title}</h3>')
    cards.append(f'<section class="part"><h2>{title}<small>{hours} 小时</small></h2>')
    for num, name, focus, h in rows:
        side.append(f'<a href="#{anchor(num)}"><i>{num}</i><span>{name}</span></a>')
        cards.append(f'<a href="#{anchor(num)}"><i>{num}</i><div><strong>{name}</strong><span>{focus}</span></div><small>{h} h</small></a>')
    side.append('</section>')
    cards.append('</section>')
prep = "## 准备环境" + README.split("## 准备环境")[1].split("## 全书目录")[0]
refs = "## 实验与复核" + README.split("## 实验与复核")[1].split("## 维护阅读版")[0]
# 阅读版只取导读前两段。仓库的在线与离线入口说明不需要重复显示。
guide = README.split("## 怎样使用这本书", 1)[1].split("\n## ", 1)[0].strip()
intro = "\n\n".join(guide.split("\n\n")[:2]) + "\n\n" + toc.split("### 第一篇")[0].strip()
pages = ''.join(article(file, i) for i, file in enumerate(PAGES))
mindmap = build_map(groups, pages)
# 一次转换所有不同的公式。翻卡时只插入当前的 MathML，离线也无需加载排版库。
expressions = list(dict.fromkeys(card["tex"] for card in review_cards(mindmap)))
math_html = render("\n\n".join(f"$$\n{tex}\n$$" for tex in expressions), "导图复习卡")
equations = dict(zip(expressions, re.findall(r"<math\b.*?</math>", math_html, re.S), strict=True))
(ROOT / "MINDMAP.md").write_text(markdown(mindmap), encoding="utf-8")
template = (HERE / "shell.html").read_text(encoding="utf-8")
for part in ("fast", "challenge", "map"):
    template = template.replace("@@" + part.upper() + "@@", (HERE / (part + ".html")).read_text(encoding="utf-8"))
queue = (ROOT / "examples/queue.csv").read_bytes()
queue_rows = list(reader(queue.decode("utf-8").splitlines()))[1:]
data = dict(TITLE=TITLE, CSS=(HERE / "style.css").read_text(encoding="utf-8"),
            MAP_CSS=(HERE / "map.css").read_text(encoding="utf-8"),
            MAP_JS=(HERE / "map.js").read_text(encoding="utf-8"),
            MAP_DATA=json.dumps(mindmap, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c"),
            MAP_MATH=json.dumps(equations, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c"),
            QUEUE="data:text/csv;base64,"+encode(queue),
            QUEUE_ROWS="".join("<tr>"+"".join(f"<td>{escape(v)}</td>" for v in row)+"</tr>" for row in queue_rows),
            JS=(HERE / "reader.js").read_text(encoding="utf-8"), SIDE=''.join(side),
            CARDS=''.join(cards), INTRO=render(intro,'intro'), PAGES=pages,
            SETUP=render(prep, 'prep'), REFS=render(refs, 'refs'), ZIP=bundle())
output = re.sub(r'@@([A-Z_]+)@@', lambda m: data[m.group(1)], template)
(ROOT / "index.html").write_text(output, encoding="utf-8")
print("生成 index.html，含", len(PAGES), "个学习单元、", output.count("<math "), "个正文公式及",
      sum(1 for _ in review_cards(mindmap)), "张导图复习卡。")
