"""以原文锚点为骨架，给在线与 GitHub 两版导图添加概念、条件和例子。"""
from html import escape, unescape
import json
from pathlib import Path
import re


SITE = "https://alan200107.github.io/operations-research-done-right_zh/"
PRACTICE = {"先做判断": "quiz", "动手实验": "lab", "课后自测": "review", "面试追问": "interview"}


def read_topics():
    def unique(pairs):
        result = dict(pairs)
        if len(pairs) != len(result):
            raise ValueError("导图中存在重复节号")
        return result

    return json.loads(Path(__file__).with_name("map_topics.json").read_text(encoding="utf-8"),
                      object_pairs_hook=unique)


def explain(node, key, topics, prefix=""):
    """每项首行是概念标题，其余是挂在该小节下的可展开要点。"""
    entry = topics.pop(key, None)
    if (not isinstance(entry, list) or not 1 <= len(entry) <= 4
            or not all(isinstance(s, str) and s.strip() == s and s and "\n" not in s for s in entry)
            or len(set(entry)) != len(entry)):
        raise ValueError(f"请核对导图标题与要点　{key}")
    title, *facts = entry
    if (node.get("children") and facts) or not (facts or prefix or node.get("children")):
        raise ValueError(f"要点必须写在具体小节或项目步骤下　{key}")
    if node["label"] != title:
        node["alias"] = node["label"]
    node["label"] = prefix + title
    if facts:
        node["children"] = [{"label": fact, "fact": True} for fact in facts]


def sections(html, num, topics):
    """保留实际标题 ID。章内的练习另成一支，项目按原步骤展开。"""
    chapter = num.isdigit()
    unit = str(int(num)) if chapter else num
    branches, practice = [], []
    for level, target, raw in re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', html, re.S):
        # 如 10.2.1，只取 MathML 中可见的 x≤Mz，去掉重复的 TeX 注释。
        raw = re.sub(r"<annotation\b[^>]*>.*?</annotation>", "", raw, flags=re.S)
        label = unescape(re.sub(r"<[^>]+>", "", raw)).split("　·", 1)[0].strip()
        node = {"target": target}
        number = re.match(r"^(\d+\.\d+(?:\.\d+)?)\s+", label)
        if number:
            node["num"] = number[1]
            label = label[number.end():]
        elif not chapter and level == "2":
            node["num"] = str(len(branches) + 1)
            label = re.sub(r"^第\S+步\s+", "", label)
        node["label"] = label
        if level == "3":
            branches[-1].setdefault("children", []).append(node)
        elif chapter and label in PRACTICE:
            practice.append(node)
        else:
            branches.append(node)
    if chapter:
        if (tuple(n["label"] for n in practice) != tuple(PRACTICE) or len(branches) != 3
                or any(len(n.get("children", [])) != 2 for n in branches)):
            raise ValueError("请核对本章的节、小节与练习标题")
    for i, section in enumerate(branches, 1):
        key = f"{unit}.{i}"
        if chapter and section.get("num") != key:
            raise ValueError(f"导图节号与正文不符　{key}")
        for j, child in enumerate(section.get("children", []), 1):
            subkey = f"{key}.{j}"
            if chapter and child.get("num") != subkey:
                raise ValueError(f"导图小节号与正文不符　{subkey}")
            explain(child, subkey, topics)
        explain(section, key, topics)
    if chapter:
        for node in practice:
            name = node["label"]
            explain(node, f"{unit}.{PRACTICE[name]}", topics, name + " · ")
        branches.append({"label": "练习与面试", "children": practice})
    return branches


def build_map(groups, pages: str) -> dict:
    """取实际的文章顺序与锚点，目录和正文不一致时停止构建。"""
    articles = re.findall(r'<article [^>]*?id="([^"]+)"[^>]*?data-name="([^"]+)">(.*?)</article>',
                          pages, re.S)
    topics = read_topics()
    parts = []
    cursor = 0
    for title, table in zip(groups[::3], groups[2::3], strict=True):
        units = []
        for num, label in re.findall(r"\| \[(\w+)　(.+?)\]\(", table):
            target, name, html = articles[cursor]
            chapter = num.isdigit()
            if target != ("ch" if chapter else "c") + num or unescape(name) != label:
                raise ValueError(f"导图与文章不匹配　{target}　{label}")
            units.append({"num": num, "label": label, "target": target,
                          "children": sections(html, num, topics)})
            cursor += 1
        parts.append({"num": f"{len(parts)+1:02}", "label": title.split("　", 1)[1],
                      "children": units})
    if cursor != len(articles) or not all(part["children"] for part in parts):
        raise ValueError("导图缺少篇章")
    if topics:
        raise ValueError(f"导图有未匹配的条目　{list(topics)}")
    return {"label": "运筹优化", "children": parts}


def markdown(tree):
    """GitHub 不运行内嵌脚本，直接用 details 和正文链接呈现相同层次。"""
    lines = [
        "# 运筹优化 · 全书思维导图", "",
        f"[打开横向交互导图]({SITE}#map) · [返回全书目录](README.md)", "",
        "点击三角或标题逐层展开，再点一次收起。展开小节可查看模型、适用条件与反例，点击「阅读本节」核对原文。", "",
    ]

    def branch(node, depth):
        num = node.get("num", "")
        target = node.get("target", "")
        label = escape(node["label"])
        if depth == 1:
            label = f"第 {num} 篇　{label}"
        elif depth == 2:
            prefix = f"第 {num} 章" if num.isdigit() else ("案例 " if num == "B" else "项目 ") + num
            label = f"{prefix}　{label}"
        elif num:
            label = (f"第 {num} 步" if num.isdigit() else num) + "　" + label
        if not node.get("children"):
            # Markdown 列表紧跟原始 HTML 标签时会被解析为纯文本。
            if lines[-1] and not lines[-1].startswith("- "):
                lines.append("")
            if node.get("fact"):
                lines.append(f"- {label}")
            else:
                lines.append(f"- [{label}]({SITE}#{target})")
            return
        if depth <= 1:
            label = f"<strong>{label}</strong>"
        if lines[-1]:
            lines.append("")
        lines.extend(["<details open>" if depth == 0 else "<details>",
                      f"<summary>{label}</summary>", ""])
        if depth == 2:
            path = ("chapters" if num.isdigit() else "projects") + f"/{num}.md"
            lines.extend([f"[在线阅读]({SITE}#{target}) · [仓库原文]({path})", ""])
        elif target:
            lines.extend([f"[阅读本节]({SITE}#{target})", ""])
        if depth in (1, 2):
            lines.append("<blockquote>")
        for child in node["children"]:
            branch(child, depth + 1)
        if depth in (1, 2):
            lines.extend(["", "</blockquote>"])
        lines.extend(["", "</details>"])

    branch(tree, 0)
    return "\n".join(lines) + "\n"
