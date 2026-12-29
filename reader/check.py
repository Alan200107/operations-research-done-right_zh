"""离线检查教材，并在独立 Python 进程运行仓库内的可信示例。"""
import csv
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = [f"chapters/{i:02}.md" for i in range(1, 21)]
PROJECTS = [f"projects/{i}.md" for i in "ABC"]
FENCE = re.compile(r"^(`{3,}|~{3,})[ \t]*(\w*)[ \t]*\n(.*?)^\1[ \t]*$", re.M | re.S)


def require(ok, message):
    if not ok:
        raise SystemExit(f"检查失败　{message}")


def links(name, text):
    count = 0
    for href in re.findall(r"\[[^\]\n]*\]\(([^)\n]*)\)", text):
        url = urlsplit(href)
        if url.scheme in ("https", "http"):
            require(url.hostname, f"{name} 外部链接格式有误 {href}")
            continue  # 不访问外部网址。
        src = ROOT / name
        target = (src.parent / unquote(url.path)).resolve() if url.path else src
        require(href and not url.scheme and not url.netloc
                and target.is_relative_to(ROOT) and target.is_file(),
                f"{name} 本地链接失效 {href}")
        if url.fragment and target.suffix == ".md":
            other = target.read_text(encoding="utf-8")
            anchors = re.findall(r'<a id="([^"]+)"', other)
            for title in re.findall(r"^#{1,6} (.+)$", other, re.M):
                anchors.append(re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-"))
            require(unquote(url.fragment) in anchors, f"{name} 找不到锚点 {href}")
        count += 1
    return count


def chapter(name, text):
    n = int(Path(name).stem)
    expected = ["# 第", "## 先做判断"]
    for j in range(1, 4):
        expected += [f"## {n}.{j}", f"### {n}.{j}.1", f"### {n}.{j}.2"]
    expected += ["## 动手实验", "## 课后自测", "## 面试追问"]
    headings = re.findall(r"^#{1,6} \S+", text, re.M)
    require(headings == expected, f"{name} 标题层级或编号有误 {headings}")

    quiz = text.split("## 先做判断")[1].split("## ")[0]
    questions, _, answers = quiz.partition("<details>")
    numbers = ["1", "2", "3"]
    require(re.findall(r"^(\d+)\. .+", questions, re.M) == numbers, f"{name} 判断题")
    marks = re.findall(r"^(\d+)\. ([对错])。.+", answers, re.M)
    require([i for i, _ in marks] == numbers and len({v for _, v in marks}) == 2,
            f"{name} 判断答案")
    review, interview = text.split("## 课后自测")[1].split("## 面试追问")
    require(re.findall(r"^\*\*(\d+)\s.+?\*\*.+", review, re.M) == numbers,
            f"{name} 自测题")
    require(interview.partition("<details>")[0].strip(), f"{name} 面试追问题面")
    labels = re.findall(r"<details>\s*<summary>(.+?)</summary>\s*(?!</details>)\S", text)
    require(labels == ["核对判断"] + ["提示与解答"] * 3 + ["参考回答"]
            and review.count("<details>") == 3 and interview.count("<details>") == 1,
            f"{name} 折叠解答")


def catalog(docs):
    readme = docs["README.md"]
    parts = re.split(r"^### 第(.)篇.*?·\s*(\d+) 小时$", readme, flags=re.M)
    require(parts[1::3] == list("一二三四五六七"), "README 应依次列出七篇")
    paths, totals = [], []
    for hours, part in zip(parts[2::3], parts[3::3]):
        rows = re.findall(r"^\| \[([^]]+)\]\(([^)]+\.md)\) \|.*\| (\d+) \|$", part, re.M)
        subtotal = 0
        for label, name, amount in rows:
            paths.append(name)
            require(name in docs, f"目录文件缺失 {name}")
            text = docs[name]
            key, title = Path(name).stem, label.split(maxsplit=1)[-1]
            prefix = f"第 {key} 章" if name in CHAPTERS else f"项目 {key}"
            require(label.split()[0] == key and text.startswith(f"# {prefix}　{title}\n"),
                    f"{name} 与目录题名不一致")
            require(re.findall(r"^先修.+·\s*(\d+) 小时$", text, re.M) == [amount],
                    f"{name} 与目录学时不一致")
            if name in PROJECTS:
                steps = re.findall(r"^## 第.+步.*?(\d+) 小时", text, re.M)
                require(sum(map(int, steps)) == int(amount), f"{name} 步骤学时")
            subtotal += int(amount)
        require(subtotal == int(hours), f"第 {len(totals)+1} 篇合计 {subtotal} 小时，与目录不符")
        totals.append(subtotal)
    require(paths == CHAPTERS + PROJECTS, "目录必须按顺序列齐 20 章和项目 A、B、C")
    require(sum(totals[:6]) == 52 and totals[6] == 16, f"各篇学时 {totals}")
    summary = next((s for s in readme.splitlines() if "全书预计" in s), "")
    require(re.findall(r"(\d+) 小时", summary) == ["78", "2", "52", "16", "8"]
            and re.search(r"^## 准备环境.*·\s*2 小时$", readme, re.M)
            and "预留的 8 小时" in readme, "README 学时应为 2 + 52 + 16 + 8 = 78")


def run(label, *args, code=None):
    try:
        proc = subprocess.run([sys.executable, "-E", "-B", "-X", "utf8", *args],
                              input=code, cwd=ROOT, capture_output=True,
                              encoding="utf-8", timeout=60)
    except subprocess.TimeoutExpired:
        raise SystemExit(f"{label} 运行超过 60 秒") from None
    require(proc.returncode == 0, f"{label} 运行失败\n{proc.stdout}{proc.stderr}")
    return " ".join(proc.stdout.split())


def examples(directory):
    scripts = sorted((ROOT / "examples").glob("*.py"))
    outputs = {}
    for path in scripts:
        args = [directory] if path.name == "replay.py" else []
        outputs[path.name] = run(path.name, path, *args)
    expected = {
        "08.py": ["LP 成本 5 整数成本 8 绝对差 3"],
        "linear.py": ["容量 10，最低成本 30", "M = 100，松弛下界 32.4，整数成本 54"],
        "workshop.py": ["正常 加权拖期减少 1 格", "仅插单 加权拖期减少 8 格"],
        "schedule.py": ["穷举最优值 3 最早交期 11", "CP-SAT 3 "],
        "replay.py": ["治具 冲突", "M2 冲突 停机", "rush_edd.csv，复核加权拖期 11"],
    }
    for scenario, a, b in [("normal", 3, 2), ("outage", 6, 6), ("rush", 11, 3), ("both", 19, 19)]:
        expected["replay.py"].append(f"{scenario} EDD {a} CP-SAT {b} 减少 {a-b}")
        for strategy in ("edd", "cp_sat"):
            path = directory / f"{scenario}_{strategy}.csv"
            require(path.is_file(), f"缺少排程 {path.name}")
            with path.open(encoding="utf-8", newline="") as f:
                rows = list(csv.reader(f))
            require(rows and rows[0] == ["job", "operation", "machine", "start", "end"]
                    and len(rows) == (6 if scenario in ("rush", "both") else 4),
                    f"{path.name} 表头或行数")
    for name, values in expected.items():
        for value in values:
            require(value in outputs.get(name, ""), f"{name} 输出缺少 {value}")
    return len(scripts)


def main():
    files = [ROOT / "README.md", *sorted(ROOT.glob("chapters/*.md")),
             *sorted(ROOT.glob("projects/*.md"))]
    docs, blocks = {}, []
    local = 0
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        raw = path.read_text(encoding="utf-8")
        for block in FENCE.finditer(raw):
            if block[2].lower() in ("py", "python", "python3"):
                line = raw.count("\n", 0, block.start()) + 1
                blocks.append((name, line, block[3]))
        text = docs[name] = FENCE.sub("", raw)
        require(not re.search(r"^(`{3,}|~{3,})", text, re.M), f"{name} 未闭合代码块")
        require(text.count("<details>") == text.count("</details>"), f"{name} 折叠标签不匹配")
        local += links(name, text)
        if name in CHAPTERS:
            chapter(name, text)
    require(list(docs) == ["README.md", *CHAPTERS, *PROJECTS], "章节或项目文件不齐")
    catalog(docs)
    print(f"通过　{local} 个本地链接，20 章，60 判断题、60 自测题、20 面试追问，3 个项目，78 小时")
    results = {}
    for name, line, code in blocks:
        require(code.strip(), f"{name}:{line} 空代码块")
        results.setdefault(name, []).append(run(f"{name}:{line}", "-", code=code))
    for name in [*CHAPTERS, *PROJECTS]:
        if name not in ("chapters/08.md", "projects/A.md"):
            require(name in results, f"{name} 缺少 Python 实验")
    for name, value in [("chapters/11.md", "4 2 1.5 2.0"),
                        ("projects/B.md", "0.5 50 100 接 拒 10"),
                        ("projects/C.md", "1.6 3 0.6 0.5")]:
        require(any(value in out for out in results[name]), f"{name} 实验输出缺少 {value}")
    with TemporaryDirectory() as directory:
        count = examples(Path(directory))
    print(f"通过　{len(blocks)} 个独立 Python 代码块，{count} 个示例脚本，8 份排程与两次冲突测试")


if __name__ == "__main__":
    main()
