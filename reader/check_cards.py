"""在仓库根目录运行 python -m reader.check_cards，逐卡复算并检查覆盖范围。"""

from hashlib import sha256
import json
import re

from .card_cases import decisions, linear, models, network
from .map_data import read_topics


# 按章记录核对过的公式和算例数字，防止改了题面却仍测试旧参数。
# 修改题目时先同步 card_cases 中对应计算，复核后再更新该章记录。
REVIEWED = {
    "1": "5028cb1b62b4c8da", "2": "f795bd21e009bb50", "3": "fca4187d60636398",
    "4": "15abf47e77450533", "5": "653d80f28d50f9f3", "6": "eb082b507a1b190d",
    "7": "60993f802e7d1475", "8": "53b55ff26884934d", "9": "92101e9391224489",
    "10": "efb46d86b25a2439", "11": "01c29445c1548e7c", "12": "f7364e2501dfb511",
    "13": "af2f515cc366c459", "14": "146c26b0fb912158", "15": "24853eb4c76b7b99",
    "16": "86656eaa2025e4ba", "17": "7b901f1f45cdcead", "18": "344218414de8f50b",
    "19": "616343dc71ad5ded", "20": "9e2869adaccd0225", "21": "0b85b92dd9aaffed",
    "22": "0ebd2283e75f6256", "A": "e219a20dcab627d4", "B": "c4141980e283763d",
    "C": "effacc04fb910a37",
}


def signatures(topics):
    by_unit = {}
    for key, (_, *cards) in topics.items():
        for index, (_, tex, _, example) in enumerate(cards, 1):
            numbers = re.findall(r"[+−-]?\d+(?:\.\d+)?%?", example)
            by_unit.setdefault(key.split(".")[0], []).append((key, index, tex, numbers))
    return {unit: sha256(json.dumps(rows).encode()).hexdigest()[:16] for unit, rows in by_unit.items()}


def main():
    topics = read_topics()
    expected = {(key, i) for key, entry in topics.items() for i in range(1, len(entry))}
    seen = set()

    def check(key, i, matches):
        ref = (key, i)
        if ref not in expected or ref in seen:
            raise ValueError(f"不存在或重复的卡片编号 {ref}")
        if not matches:
            raise ValueError(f"复算不符 {ref}　{topics[key][i][3]}")
        seen.add(ref)

    for section in (linear, network, models, decisions):
        section.verify(check)
    if expected != seen:
        raise ValueError(f"缺少复算 {sorted(expected - seen)}")
    current = signatures(topics)
    changes = {u: current.get(u) for u in current.keys() | REVIEWED.keys() if current.get(u) != REVIEWED.get(u)}
    if changes:
        raise ValueError(f"公式或例题数字已变，请重新核对这些单元与复算用例 {changes}")
    print(f"复习卡算例通过　{len(current)} 个单元，{len(seen)} 张，编号无遗漏或重复")


if __name__ == "__main__":
    main()
