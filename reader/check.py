"""离线检查教材，并在独立 Python 进程运行仓库内的可信示例。"""
import csv
import json
import re
import subprocess
import sys
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

if __package__:
    from .map_data import build_map, markdown, review_cards
else:
    from map_data import build_map, markdown, review_cards

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = [f"chapters/{i:02}.md" for i in range(1, 23)]
PROJECTS = [f"projects/{i}.md" for i in "ABC"]
FENCE = re.compile(r"^(`{3,}|~{3,})[ \t]*(\w*)[ \t]*\n(.*?)^\1[ \t]*$", re.M | re.S)


def require(ok, message):
    if not ok:
        raise SystemExit(f"检查失败　{message}")


def links(name, text):
    count = 0
    for label, href in re.findall(r"\[([^\[\]\n]*)\]\(([^)\n]*)\)", text):
        url = urlsplit(href)
        if url.scheme in ("https", "http"):
            require(url.hostname, f"{name} 外部链接格式有误 {href}")
            continue  # 不访问外部网址。
        src = ROOT / name
        target = (src.parent / unquote(url.path)).resolve() if url.path else src
        require(href and not url.scheme and not url.netloc
                and target.is_relative_to(ROOT) and target.is_file(),
                f"{name} 本地链接失效 {href}")
        chapter_ref = re.fullmatch(r"第 (\d\d) 章", label)
        project_ref = re.fullmatch(r"(?:项目|案例) ([ABC])", label)
        if chapter_ref:
            require(target == ROOT / "chapters" / (chapter_ref[1]+".md"), f"{name} {label} 指向了 {href}")
        if project_ref:
            require(target == ROOT / "projects" / (project_ref[1]+".md"), f"{name} {label} 指向了 {href}")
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
    require(labels == ["核对判断"] + ["先看提示", "核对解答"] * 3 + ["参考回答"]
            and review.count("<details>") == 6 and interview.count("<details>") == 1,
            f"{name} 折叠解答")


def catalog(docs):
    readme = docs["README.md"]
    parts = re.split(r"^### 第(.)篇.*?·\s*(\d+) 小时$", readme, flags=re.M)
    require(parts[1::3] == list("一二三四五六七"), "README 应依次列出七篇")
    paths, totals = [], []
    titles = {"README.md": "全书目录"}
    for hours, part in zip(parts[2::3], parts[3::3]):
        rows = re.findall(r"^\| \[([^]]+)\]\(([^)]+\.md)\) \|.*\| (\d+(?:\.5)?) \|$", part, re.M)
        subtotal = 0
        for label, name, amount in rows:
            paths.append(name)
            titles[name] = label
            require(name in docs, f"目录文件缺失 {name}")
            text = docs[name]
            key, title = Path(name).stem, label.split(maxsplit=1)[-1]
            prefix = f"第 {key} 章" if name in CHAPTERS else "案例 B" if key == "B" else f"项目 {key}"
            require(label.split()[0] == key and text.startswith(f"# {prefix}　{title}\n"),
                    f"{name} 与目录题名不一致")
            require(re.findall(r"^先修.+·\s*(\d+(?:\.5)?) 小时$", text, re.M) == [amount],
                    f"{name} 与目录学时不一致")
            for group in re.findall(r"^先修.*?第 ([\d、]+) 章", text, re.M):
                for prerequisite in group.split("、"):
                    require(f"chapters/{prerequisite}.md" in paths[:-1], f"{name} 先修顺序错误")
            if name in PROJECTS:
                steps = re.findall(r"^## 第.+步.*?(\d+) 小时", text, re.M)
                require(sum(map(int, steps)) == int(amount), f"{name} 步骤学时")
            subtotal += float(amount)
        require(subtotal == int(hours), f"第 {len(totals)+1} 篇合计 {subtotal} 小时，与目录不符")
        totals.append(subtotal)
    require(paths == CHAPTERS + PROJECTS, "目录必须按顺序列齐 22 章、项目 A、案例 B 与项目 C")
    for i, path in enumerate(paths):
        # 第一页没有上一页，最后一页没有下一页，第 22 章接项目 A。
        adjacent = paths[max(0, i-1):i] + ["README.md"] + paths[i+1:i+2]
        expected = [(titles[name], "../" + name) for name in adjacent]
        footer = docs[path].rpartition("\n---\n")[2]
        actual = re.findall(r"\[([^]]+)\]\(([^)]+)\)", footer)
        require(actual == expected, f"{path} 上一页、目录或下一页不符，应为 {expected}")
    require(totals == [10, 7, 15, 8, 6, 3, 19], f"各篇学时 {totals}")
    budget = re.findall(r"^\| ([\d.]+) 小时 \| (\d+) 分 \| (\d+) 分 \| (\d+) 分 \|$", readme, re.M)
    require(len(budget) == 7 and all(float(h)*60 == sum(map(int, items)) for h,*items in budget),
            "逐章时间表与总分钟数不符")
    summary = next((s for s in readme.splitlines() if "全书预计" in s), "")
    require(re.findall(r"(\d+) 小时", summary) == ["78", "2", "49", "19", "8", "80", "2"]
            and re.search(r"^## 准备环境.*·\s*2 小时$", readme, re.M)
            and "预留的 8 小时" in readme, "README 学时应为 2 + 49 + 19 + 8 = 78")


def execute(label, *args, code=None):
    try:
        return subprocess.run([sys.executable, "-E", "-B", "-X", "utf8", *args],
                              input=code, cwd=ROOT, capture_output=True,
                              encoding="utf-8", timeout=60)
    except subprocess.TimeoutExpired:
        raise SystemExit(f"{label} 运行超过 60 秒") from None


def run(label, *args, code=None):
    proc = execute(label, *args, code=code)
    require(proc.returncode == 0, f"{label} 运行失败\n{proc.stdout}{proc.stderr}")
    return " ".join(proc.stdout.split())


def check_task():
    path = ROOT / "examples/portfolio_task.py"
    result = execute(path.name, path)
    if result.returncode == 2:
        require("练习未通过" in result.stderr and not result.stdout, "空模板须明确提示未通过")
        print("第 05 章 gap 尚未填写，练习未通过。已核对空模板退出码 2。")
    else:
        require(result.returncode == 0 and result.stdout.strip() == "方向检验通过 8 例",
                f"gap 未通过 8 例\n{result.stdout}{result.stderr}")
        print("第 05 章 gap 已通过 8 例")
    bad = execute("错误实现", "-O", "-c",
                  "from examples.portfolio_task import test_gap; test_gap(lambda b,g,r: 0)")
    require(bad.returncode != 0 and "AssertionError" in bad.stderr, "未拒绝恒为零的 gap")


def examples(directory):
    scripts = sorted(p for p in (ROOT / "examples").glob("*.py") if p.name != "portfolio_task.py")
    outputs = {}
    for path in scripts:
        args = [directory] if path.name == "replay.py" else []
        outputs[path.name] = run(path.name, path, *args)
    expected = {
        "fixtures.py": ["LP 成本 5 整数成本 8 绝对差 3"],
        "portfolio.py": ["4.0 0.50 0.50 4.00 1.118 0.3750",
                         "等价最优 B=0.50 原目标 0.500 后窗均值 3.50",
                         "等价最优 B=0.75 原目标 0.500 后窗均值 4.25",
                         "等价最优 B=1.00 原目标 0.500 后窗均值 5.00",
                         "共线 B=0.50 原目标 1.125", "加罚 B=0.50 原目标 0.500 含罚目标 0.550"],
        "formulations.py": ["loose 18.0 48.0", "tight 42.0 48.0", "cover 47.571429 48.0"],
        "benchmark.py": ["8 个小例通过", "60 条实验记录"],
        "serving.py": ["通过 3 组负载、4 种策略及队列守恒检查，12 份日志均已审计派工"],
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
    # -O 下去掉普通 assert，验解仍须拒绝坏表。子进程超时可发现排程死循环。
    run("验解边界", "-O", "-c", "import sys; from reader.check import regressions; "
        "regressions(sys.argv[1])", directory)
    return len(scripts)


def regressions(directory):
    from examples import fixtures as fixture, formulations, linear, portfolio, replay, schedule, workshop

    def reject(error, fn, *args):
        try:
            fn(*args)
        except error:
            return
        require(False, f"{fn.__name__} 未拒绝错误输入")

    for rate in (-1, -1e-8):
        reject(ValueError, linear.variable_cost, 10, rate)
    for capacity, rate in [(12+5e-9, 1e7), (12+5e-8, 5), (10, 2)]:
        require(linear.variable_cost(capacity, rate) == 24, "工时费用受容量容差影响")
    reject(ValueError, portfolio.solve, 7)
    reject(ValueError, portfolio.check, 4, (0.8, 0.2), 0.4)
    reject(ValueError, formulations.verify, [8, 4, 0], [1e-7, 1, 0], 30)
    require(formulations.verify([8, 4, 0], [1, 1, 0], 48) == 48, "错误拒绝最优方案")
    require(formulations.verify([8, 4, 0], [1, 1, 0], 48, 0) == 48, "零容差应能通过精确解")
    reject(ValueError, formulations.verify, [0]*3, [0]*3, 0, float("inf"))
    reject(ValueError, formulations.verify, [8, 4, 0], [2, 1, 0], 66, 1)
    for tol in (-1, float("nan"), 0.5, False):
        reject(ValueError, formulations.verify, [8, 4, 0], [1, 1, 0], 48, tol)
    require(fixture.violations([[1, 0, 0], [0, 1]], 2), "漏查不等长矩阵")
    reject(ValueError, fixture.lp_optimum, -1)
    directory = Path(directory)
    raw = workshop.SOURCE.read_text(encoding="utf-8").splitlines()
    bad = directory / "input.bad"
    for lines in [raw + [raw[-1]], raw[:-1], [raw[0] + ",job", *raw[1:]]]:
        bad.write_text("\n".join(lines), encoding="utf-8")
        reject(ValueError, workshop.source_rows, bad)

    # C2 最迟可从 4 开工，无需绑定 CP-SAT 选中的某一份最优解。
    rows = replay.read_csv(directory / "normal_cp_sat.csv")
    other = [dict(r, start=4, end=6) if r["job"] == "C" else r for r in reversed(rows)]
    require(replay.verify(other, False, False) == 2, "行序或并列解影响计分")
    for invalid in [rows[:-1], rows + rows[:1], [dict(rows[0], start=2.5), *rows[1:]],
                    [dict(rows[0], machine="M1"), *rows[1:]]]:
        reject(ValueError, replay.verify, invalid, False, False)
    tasks = workshop.read_tasks(False)
    conflict = [("A2", 2, 4), ("B2", 3, 6), ("C2", 2, 4)]
    reject(AssertionError, schedule.check, conflict, tasks, False)
    reject(ValueError, workshop.edd, {**tasks, "A2": dict(tasks["A2"], duration=0)}, False)
    reject(ValueError, schedule.solve, {**tasks, "A2": dict(tasks["A2"], due=10**25)}, False)
    tasks["B2"]["release"] = 10**8
    for planner in (workshop.edd, schedule.solve):
        require(planner(tasks, False)["B2"][0] == 10**8, "极晚释放的工序排程有误")


def main():
    files = [ROOT / "README.md", *sorted(ROOT.glob("chapters/*.md")),
             *sorted(ROOT.glob("projects/*.md"))]
    docs, blocks = {}, []
    local = 0
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        raw = path.read_text(encoding="utf-8")
        for answer in re.findall(r"<details>([\s\S]*?)</details>", raw):
            require("```math" not in answer and "$$" not in answer,
                    f"{name} GitHub 折叠区内请使用行内公式")
        require(not re.search(r"[，。、]\$(?=[^\s$])", raw), f"{name} 行内公式前需要空格")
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
    outline = (ROOT / "MINDMAP.md").read_text(encoding="utf-8")
    # GitHub 的 Markdown 公式渲染器拒绝此宏，即使 Pandoc 可以在阅读器中显示。
    for name, text in [*docs.items(), ("MINDMAP.md", outline)]:
        require(r"\operatorname" not in text,
                f"{name} 中的算子名请用 GitHub 支持的 " + r"\mathrm 排版")
    local += links("MINDMAP.md", outline)
    require(outline.count("<details") == outline.count("</details>") > 0, "仓库导图折叠区不完整")
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    toc = docs["README.md"].split("## 全书目录")[1].split("## 实验与复核")[0]
    groups = re.split(r'### (第.篇　.+?)　·　(\d+) 小时\n', toc)[1:]
    tree = build_map(groups, page)
    embedded = re.search(r'<script id="map-data" type="application/json">(.*?)</script>', page, re.S)
    require(embedded and json.loads(embedded[1]) == tree and markdown(tree) == outline,
            "导图与源数据不同步，请重新运行 reader/build.py")
    cards = list(review_cards(tree))
    bank = re.search(r'<script id="map-math" type="application/json">(.*?)</script>', page, re.S)
    equations = json.loads(bank[1]) if bank else {}
    require(len(cards) == 346 and {card["tex"] for card in cards} == set(equations),
            "复习卡缺失或公式索引与卡片不符")
    for tex, mathml in equations.items():
        annotation = re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>', mathml, re.S)
        require(annotation and unescape(annotation[1]).strip() == tex and "<merror" not in mathml,
                f"复习卡公式转换错误　{tex}")
    print(f"通过　{len(cards)} 张复习卡及 {len(equations)} 个不同公式的在线与仓库版本核对")
    anchors = re.findall(r'<article class="page lesson" id="([^"]+)"|<h[23] id="((?:ch\d+|c[ABC])-s\d+)"', page)
    targets = re.findall(r"operations-research-done-right_zh/#((?:ch\d+|c[ABC])(?:-s\d+)?)\)", outline)
    require(sorted(targets) == sorted(a or b for a,b in anchors) and len(targets) > 300,
            "导图入口与单文件正文不一致")
    print(f"通过　{local} 个本地链接，25 页导航，22 章，66 判断题、66 自测题、22 面试追问，两项实战与一个案例，78 小时")
    results = {}
    for name, line, code in blocks:
        require(code.strip(), f"{name}:{line} 空代码块")
        results.setdefault(name, []).append(run(f"{name}:{line}", "-", code=code))
        if "def best(cost)" in code or "def schedule(graph, machines)" in code:
            calls = (["best([])", "best([[1],[2,3]])", "best([[float('nan')]])"]
                     if "def best(cost)" in code else ["schedule({'甲':{'A'},'乙':{'A'}},'AA')"])
            for call in calls:
                run("指派输入校验", "-O", "-", code=code+f"""
try:
    {call}
except ValueError:
    pass
else:
    raise RuntimeError("错误接受输入")
""")
        if name == "chapters/03.md" and "def verify(" in code:
            # 直接运行正文检查器。外包比 2 少一个浮点间距时不可行，多一个时严格次优。
            probes = """
from math import nextafter
print(verify((10, nextafter(2., 0.)), (5, 3)))
print(verify((10, nextafter(2., 3.)), (5, 3)) == "已证最优")
print(verify((9, 3), (6.5, 4.5)))
"""
            require(run("精确证书", "-O", "-", code=code+probes).endswith(
                "工时不可行 False 价格不可行"), "舍入或漏列导致假证书")
        if name == "chapters/13.md" and "def violations(" in code:
            probes = """
import csv
if violations(cross, 1, iter(reversed(cross))) != ([], 8):
    raise ValueError("错误消耗资格表迭代器")
for rows, k, edges, expected in [
    (cross, 1, allowed, ([], 8)),
    (diag, 2, limited, ([], 2)),
    (diag, 1, allowed, (["治具超用"], None)),
    (cross, 1, limited, (["禁配"], None)),
    (list(zip(jobs, "AA")), 2, allowed, (["机台超用"], None)),
    (diag, float("nan"), allowed, (["治具容量无效"], None)),
]:
    for source in (rows, iter(rows), csv.reader([",".join(row) for row in rows])):
        if violations(source, k, edges) != expected:
            raise ValueError((rows, k, edges, expected))
for rows in (cross[:1], cross + cross[:1]):
    errors, cost = violations(iter(rows), 1, allowed)
    if not errors or cost is not None:
        raise ValueError(rows)
"""
            run("导出行验解与计价", "-O", "-", code=code+probes)
        if name == "chapters/17.md" and "def evaluate(" in code:
            probes = """
for route in ([0,1,2,3,4,0], [0,1,2,3,4,5], [0,1,2,3,4,4,0],
              [False,True,2,3,4,5,0], [0,1,2,3,4.0,5,0]):
    try:
        evaluate(route)
    except ValueError:
        continue
    raise ValueError(("错误接受路线", route))
print(evaluate([0,1,2,3,4,5,0]), evaluate([0,2,3,1,4,5,0]))
"""
            require(run("路线验收", "-O", "-", code=code+probes).endswith(
                "(10, 4, True) (14, 8, False)"), "里程或到达时刻错误")
        if name == "chapters/21.md" and "def replay(" in code:
            probes = """
for log, duration, expected in [
    ([], 2, (2, "开工")),
    ([(1, 6, 3)], 2, (2, "拒绝开工")),
    ([(1, 6, 2)], 2, (6, "暂缓发令")),
    ([(4, 6, 2)], 2, (2, "开工")),
    ([(4, 6, 2)], 3, (6, "暂缓发令")),
]:
    for events in (log, iter(log)):
        result = replay(events, duration=duration)
        if result != expected:
            raise ValueError((log, type(events).__name__, duration, result, expected))
"""
            run("现场故障与消息延迟", "-O", "-", code=code+probes)
    for name in [*CHAPTERS, *PROJECTS]:
        if name != "chapters/09.md":
            require(name in results, f"{name} 缺少 Python 实验")
    for name, value in [("chapters/03.md", "已证最优 工时不可行 价格不可行 (24, 30)"),
                        ("chapters/05.md", "4.0 4.00 1.118 0.3750"),
                        ("chapters/05.md", "方向检验通过 8 例"),
                        ("chapters/12.md", "4 2 1.5 2.0"),
                        ("chapters/14.md", "cover 47.5714 48.0"),
                        ("projects/A.md", "9007199254740995 9007199254740996"),
                        ("projects/B.md", "0.5 50 100 接 拒 10"),
                        ("projects/C.md", "SJF 在 0 ms 错选 0，请求 1 更优先 FCFS 在 0 ms 应选队首 0，实际选了 1"),
                        ("projects/C.md", "0 6 None 166.6667 166.6667 1000 6 None 166.6667 0.994 108"),
                        ("projects/C.md", "80 727 4.0 False 120 421 4.0 True 192 239 5.0 False"),
                        ("projects/C.md", "1.6 3 0.6 0.5")]:
        require(any(value in out for out in results[name]), f"{name} 实验输出缺少 {value}")
    check_task()
    with TemporaryDirectory() as directory:
        count = examples(Path(directory))
    print(f"教材示例通过　{len(blocks)} 个 Python 代码块，{count} 个示例脚本，8 份排程、两次冲突测试与验解回归测试")
    print(run("复习卡算例", "-O", "-m", "reader.check_cards"))
    print(run("组合验解", "-O", "-m", "reader.check_portfolio"))
    print(run("排程验解", "-O", "-m", "reader.check_workshop"))
    print(run("整数下界", "-O", "-m", "reader.check_bounds"))
    print(run("推理调度与独立实作", "-O", "-m", "reader.check_serving"))
    print(run("派工策略故障注入", "-O", "-m", "reader.check_policy"))


if __name__ == "__main__":
    main()
