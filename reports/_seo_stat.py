# -*- coding: utf-8 -*-
"""脚轮长尾文 SEO 精确统计脚本（临时工具，统计后可删）"""
import re

PATH = r"D:/.workbuddy/2026-10-30-13-29-13/jiaolun-website/drafts/jiaolun-caster-longtail-2026-12-10.md"
with open(PATH, encoding="utf-8") as f:
    text = f.read()
lines = text.splitlines()

meta_idx = next((i for i, l in enumerate(lines) if l.startswith("Meta Title:")), len(lines))
body_lines = lines[:meta_idx]
meta_lines = lines[meta_idx:]
body = "\n".join(body_lines)
meta = "\n".join(meta_lines)

CJK = re.compile(r"[\u4e00-\u9fff]")


def cjk(s):
    return len(CJK.findall(s))


def nonspace(s):
    return len(re.sub(r"\s", "", s))


def raw(s):
    return len(s)


def cnt(s, kw):
    return s.count(kw)


print("=" * 70)
print("一、字符量三种口径")
print("=" * 70)
for name, s in [("全文(含Meta)", text), ("正文(去Meta)", body), ("Meta块", meta)]:
    print(f"{name:<16} raw={raw(s):>5}  非空白={nonspace(s):>5}  中文字符={cjk(s):>5}")

print()
print("=" * 70)
print("二、关键词出现次数（'脚轮长尾词'含'脚轮'，独立'脚轮'=总数-长尾词数）")
print("=" * 70)
for kw in ["脚轮", "脚轮长尾词", "脚轮.cn"]:
    a, b, m = cnt(text, kw), cnt(body, kw), cnt(meta, kw)
    print(f"'{kw}': 全文={a:>3}  正文={b:>3}  Meta块={m:>3}")
standalone_full = cnt(text, "脚轮") - cnt(text, "脚轮长尾词")
standalone_body = cnt(body, "脚轮") - cnt(body, "脚轮长尾词")
print(f"独立'脚轮': 全文={standalone_full}  正文={standalone_body}")

print()
print("=" * 70)
print("三、密度计算（口径A=次数/非空白字符；口径A2=次数/中文字符）")
print("=" * 70)
for scope, s, k, l in [("全文", text, cnt(text, "脚轮"), cnt(text, "脚轮长尾词")),
                       ("正文", body, cnt(body, "脚轮"), cnt(body, "脚轮长尾词"))]:
    ns, cc = nonspace(s), cjk(s)
    print(f"[{scope}] 脚轮={k}  长尾词={l}")
    print(f"  脚轮密度A(次数/非空白)={k / ns * 100:.3f}%   脚轮密度A2(次数/中文字符)={k / cc * 100:.3f}%")
    print(f"  脚轮字符占比A(次数*2/非空白)={k * 2 / ns * 100:.3f}%  脚轮字符占比A2(次数*2/中文字符)={k * 2 / cc * 100:.3f}%")
    print(f"  长尾词密度A={l / ns * 100:.3f}%")

print()
print("=" * 70)
print("四、逐章节统计（H1与引言 / H2一~八 / 总结）")
print("=" * 70)
h2_idx = [i for i, l in enumerate(body_lines) if l.startswith("## ")]
sections = []
sections.append(("H1与引言", 0, h2_idx[0]))
for j, start in enumerate(h2_idx):
    end = h2_idx[j + 1] if j + 1 < len(h2_idx) else len(body_lines)
    title = body_lines[start][3:].strip()
    sections.append((title, start, end))

print(f"{'章节':<48}{'脚轮':>5}{'长尾词':>7}{'非空白':>8}{'密度A':>9}")
print("-" * 78)
for title, s, e in sections:
    seg = "\n".join(body_lines[s:e])
    k, l, ns = cnt(seg, "脚轮"), cnt(seg, "脚轮长尾词"), nonspace(seg)
    d = k / ns * 100 if ns else 0
    disp = title[:44]
    print(f"{disp:<48}{k:>5}{l:>7}{ns:>8}{d:>8.2f}%")
    _ = e

print()
print("=" * 70)
print("五、结构性元素统计")
print("=" * 70)
print(f"H1 数量: {sum(1 for l in body_lines if l.startswith('# ') )}")
print(f"H2 数量: {sum(1 for l in body_lines if l.startswith('## '))}")
print(f"H3 数量: {sum(1 for l in body_lines if l.startswith('### '))}")
print(f"表格数(表头分隔行): {sum(1 for l in body_lines if l.strip().startswith('|') and set(l.strip()) <= set('|-: '))}")
links = re.findall('\\[([^\\]]+)\\]\\(([^)]+)\\)', body)
print(f"Markdown 链接数(正文): {len(links)}")
for a, u in links:
    print(f"   锚文本: {a}  ->  {u}")
print(f"外链(http)数: {len(re.findall('https?://', body))}")
print(f"加粗片段数(**...**): {len(re.findall('\\*\\*[^*]+\\*\\*', body))}")
print(f"FAQ 问答数(Q1~Q10): {len(re.findall('Q[1-9][0-9]?：', body))}")
print(f"H2 含'脚轮'的章节数: {sum(1 for l in body_lines if l.startswith('## ') and '脚轮' in l)}")
print(f"H2 含'长尾'的章节数: {sum(1 for l in body_lines if l.startswith('## ') and '长尾' in l)}")
for l in body_lines:
    if l.startswith('## ') and '脚轮' in l:
        print(f"   含主词H2: {l[3:].strip()}")

print()
print("=" * 70)
print("五之二、可读性 / 前100字 / 长尾词")
print("=" * 70)
first100 = body[:100]
print(f"前100字符(含标点空白)中'脚轮'次数: {cnt(first100, '脚轮')}")
cjk_seq = ''.join(CJK.findall(body))
print(f"前100汉字中'脚轮'次数: {cnt(cjk_seq[:100], '脚轮')}")
sentences = [s for s in re.split('[。！？!?\\n]', body) if cjk(s) > 0]
lens = [cjk(s) for s in sentences]
print(f"句子数={len(lens)}  平均句长(中文字符)={sum(lens)/len(lens):.1f}  最长={max(lens)}")
print(f"长句(>40汉字)数={sum(1 for x in lens if x>40)} 占比={sum(1 for x in lens if x>40)/len(lens)*100:.1f}%")
for kw in ["工业脚轮怎么选", "重型脚轮承重", "医疗脚轮静音", "PU 和尼龙", "耐高温", "冷库", "防静电", "安装方式", "异响", "多久更换", "脚轮长尾词"]:
    print(f"长尾/语义词 '{kw}': 正文出现 {cnt(body, kw)} 次")

print()
print("=" * 70)
print("六、Meta 元素字符数")
print("=" * 70)
mt = "脚轮长尾词选型指南：按承重、材质、场景精准匹配（2026版）"
md = ("脚轮长尾词选型指南：系统梳理工业、物流、医疗、家具场景的承重计算、PU/尼龙/铸铁材质对比、"
      "静音与高低温要求、安装刹车与维护更换标准。附2026行业数据与FAQ，脚轮.cn厂家直供，支持定制。")
print(f"Meta Title 字符数(raw)={raw(mt)} 非空白={nonspace(mt)} 中文={cjk(mt)}  '脚轮'={cnt(mt,'脚轮')}")
print(f"Meta Description 字符数(raw)={raw(md)} 非空白={nonspace(md)} 中文={cjk(md)}  '脚轮'={cnt(md,'脚轮')}  长尾词={cnt(md,'脚轮长尾词')}")
