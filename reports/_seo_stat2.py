# -*- coding: utf-8 -*-
"""补充统计：章节中文口径密度 + Meta 显示宽度 + 备选字符数"""
import re

PATH = r"D:/.workbuddy/2026-10-30-13-29-13/jiaolun-website/drafts/jiaolun-caster-longtail-2026-12-10.md"
with open(PATH, encoding="utf-8") as f:
    text = f.read()
lines = text.splitlines()
meta_idx = next(i for i, l in enumerate(lines) if l.startswith("Meta Title:"))
body_lines = lines[:meta_idx]
body = "\n".join(body_lines)
CJK = re.compile(r"[\u4e00-\u9fff]")


def cjk(s):
    return len(CJK.findall(s))


def nonspace(s):
    return len(re.sub(r"\s", "", s))


def width(s):
    return sum(1 if ord(c) < 128 else 2 for c in s)


h2 = [i for i, l in enumerate(body_lines) if l.startswith("## ")]
secs = [("H1与引言", 0, h2[0])]
for j, s in enumerate(h2):
    e = h2[j + 1] if j + 1 < len(h2) else len(body_lines)
    secs.append((body_lines[s][3:].strip(), s, e))

print("=" * 110)
print("逐章节三口径密度（旧口径=次数×2÷中文字符，>5% 为高风险阈值）")
print("=" * 110)
print(f"{'章节':<34}{'脚轮':>5}{'长尾词':>7}{'非空白':>8}{'中文':>7}{'次/非空白':>11}{'次/中文':>10}{'×2/中文':>10}")
for t, s, e in secs:
    seg = "\n".join(body_lines[s:e])
    k, l, ns, cc = seg.count("脚轮"), seg.count("脚轮长尾词"), nonspace(seg), cjk(seg)
    print(f"{t[:32]:<34}{k:>5}{l:>7}{ns:>8}{cc:>7}{k/ns*100:>10.2f}%{k/cc*100:>9.2f}%{k*2/cc*100:>9.2f}%")

print()
print("=" * 110)
print("Meta 现稿与备选：字符数(raw) / 显示宽度(全角2+半角1) / 中文字符 / 脚轮次数")
print("=" * 110)
items = {
    "Title-现稿": "脚轮长尾词选型指南：按承重、材质、场景精准匹配（2026版）",
    "Title-备选1": "脚轮怎么选？按承重、材质、场景精准匹配 | 脚轮.cn",
    "Title-备选2": "脚轮长尾词选型指南：8大场景决策法+2026数据 | 脚轮.cn",
    "Title-备选3": "脚轮长尾词选型：承重/材质/场景/温度/安装五步决策（2026）",
    "Desc-现稿": "脚轮长尾词选型指南：系统梳理工业、物流、医疗、家具场景的承重计算、PU/尼龙/铸铁材质对比、静音与高低温要求、安装刹车与维护更换标准。附2026行业数据与FAQ，脚轮.cn厂家直供，支持定制。",
    "Desc-备选1": "工业、物流、医疗、家具脚轮怎么选？按承重公式、地面材质、静音分贝、高低温上限与安装孔距逐项反查，附材质对照表、异响速查表与10问FAQ。2026行业数据支撑，脚轮.cn厂家直供，支持免费样品测试。",
    "Desc-备选2": "脚轮长尾词指采购者的具体选型提问。本文按承重、地面、场景、温度、安装、维护六类需求反查，给出公式、对照表与FAQ，覆盖工业、物流、医疗、家具工况。2026数据，脚轮.cn支持非标定制与样品测试。",
    "Desc-备选3": "按承重、地面、场景、温度、安装五步选定脚轮：含安全系数公式、6张对照表、静音≤30dB标准与10个高频FAQ。工业/物流/医疗/家具全覆盖，2026行业数据，脚轮.cn厂家直供，支持定制。",
}
for name, s in items.items():
    print(f"{name:<14} raw={len(s):>3}  宽度={width(s):>3}  中文={cjk(s):>3}  脚轮={s.count('脚轮'):>2}  长尾词={s.count('脚轮长尾词')}")
