# -*- coding: utf-8 -*-
"""第三篇置顶文（转向与制动）SEO 精确统计脚本：密度双口径/逐章热图/可读性/Meta宽度/数据真实性扫描"""
import re

PATH = r"D:/.workbuddy/2026-10-30-13-29-13/jiaolun-website/drafts/caster-steering-brake-2026-12-11.md"
with open(PATH, encoding="utf-8") as f:
    text = f.read()
lines = text.splitlines()

meta_idx = next((i for i, l in enumerate(lines) if l.startswith("Meta Title:")), len(lines))
body_lines = lines[:meta_idx]
meta_lines = lines[meta_idx:]
body = "\n".join(body_lines)
meta = "\n".join(meta_lines)

CJK = re.compile(r"[\u4e00-\u9fff]")
def cjk(s): return len(CJK.findall(s))
def nonspace(s): return len(re.sub(r"\s", "", s))
def raw(s): return len(s)
def cnt(s, kw): return s.count(kw)
def width(s):  # 显示宽度：ASCII=1，其余（中文/全角标点）=2
    return sum(1 if ord(c) < 128 else 2 for c in s)

print("=" * 78)
print("一、字符量三种口径")
print("=" * 78)
for name, s in [("全文(含Meta)", text), ("正文(去Meta)", body), ("Meta块", meta)]:
    print(f"{name:<16} raw={raw(s):>6}  非空白={nonspace(s):>6}  中文字符={cjk(s):>6}")

print()
print("=" * 78)
print("二、关键词出现次数")
print("=" * 78)
for kw in ["脚轮", "脚轮.cn", "万向轮", "定向轮", "刹车"]:
    print(f"'{kw}': 全文={cnt(text,kw):>3}  正文={cnt(body,kw):>3}  Meta块={cnt(meta,kw):>3}")

print()
print("=" * 78)
print("三、密度计算（正文/汉字口径 vs 站内旧口径×2）")
print("=" * 78)
han = cjk(body); k = cnt(body, "脚轮")
print(f"正文汉字={han}  正文'脚轮'={k} 次")
print(f"正文/汉字口径 = {k}/{han} = {k/han*100:.3f}%")
print(f"站内旧口径(×2) = {k}*2/{han} = {k*2/han*100:.3f}%")
print(f"非空白口径(次/非空白) = {k}/{nonspace(body)} = {k/nonspace(body)*100:.3f}%")

print()
print("=" * 78)
print("四、逐章节热图：导语 / H2一~八 / 总结（中文字符分母）")
print("=" * 78)
h2_idx = [i for i, l in enumerate(body_lines) if l.startswith("## ")]
sections = []
# 导语 = H1 + 导语 + 关键要点，到第一个 H2 之前
sections.append(("导语(H1+导语+关键要点)", 0, h2_idx[0]))
for j, start in enumerate(h2_idx):
    end = h2_idx[j + 1] if j + 1 < len(h2_idx) else len(body_lines)
    title = body_lines[start][3:].strip()
    sections.append((title, start, end))

print(f"{'章节':<44}{'行区间':>12}{'脚轮':>5}{'汉字':>6}{'正文口径':>9}{'旧口径':>9}{'热度':>10}")
print("-" * 100)
for title, s, e in sections:
    seg = "\n".join(body_lines[s:e])
    kk, cc = cnt(seg, "脚轮"), cjk(seg)
    d1 = kk/cc*100 if cc else 0
    d2 = d1*2
    # 热度判定：旧口径>5% 偏高；正文口径<1% 偏低
    if d2 > 5: hot = "🔴旧口径>5%"
    elif d1 < 1: hot = "🔵正文<1%"
    else: hot = "🟢健康"
    disp = title[:42]
    rng = f"L{s+1}-{e}"
    print(f"{disp:<44}{rng:>12}{kk:>5}{cc:>6}{d1:>8.2f}%{d2:>8.2f}%{hot:>10}")

print()
print("=" * 78)
print("五、结构性元素统计")
print("=" * 78)
print(f"H1 数量: {sum(1 for l in body_lines if l.startswith('# '))}")
print(f"H2 数量: {sum(1 for l in body_lines if l.startswith('## '))}")
print(f"H3 数量: {sum(1 for l in body_lines if l.startswith('### '))}")
print(f"表格数(表头分隔行): {sum(1 for l in body_lines if l.strip().startswith('|') and set(l.strip()) <= set('|-: '))}")
links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', body)
print(f"Markdown 链接数(正文): {len(links)}")
external = 0
for a, u in links:
    tag = "外链" if u.startswith("http") else "内链"
    if u.startswith("http"): external += 1
    print(f"   [{tag}] {a} -> {u}")
print(f"外链(http)数: {external}  内链数: {len(links)-external}")
print(f"加粗片段数(**...**): {len(re.findall(r'\*\*[^*]+\*\*', body))}")
print(f"FAQ 编号问答数: {len(re.findall(r'^[0-9]+\\. \\*\\*', body, re.M))}")
print(f"H2 含'脚轮'的章节数: {sum(1 for l in body_lines if l.startswith('## ') and '脚轮' in l)}")
for l in body_lines:
    if l.startswith('## ') and '脚轮' in l:
        print(f"   含主词H2: {l[3:].strip()}")

print()
print("=" * 78)
print("六、可读性 / 前100字")
print("=" * 78)
print(f"前100字符(含标点空白)中'脚轮'次数: {cnt(body[:100], '脚轮')}")
cjk_seq = ''.join(CJK.findall(body))
print(f"前100汉字中'脚轮'次数: {cnt(cjk_seq[:100], '脚轮')}")
sentences = [s for s in re.split(r'[。！？!?\n]', body) if cjk(s) > 0]
lens = [cjk(s) for s in sentences]
print(f"句子数={len(lens)}  平均句长(中文字符)={sum(lens)/len(lens):.1f}  最长={max(lens)}")
print(f"长句(>40汉字)数={sum(1 for x in lens if x>40)} 占比={sum(1 for x in lens if x>40)/len(lens)*100:.1f}%")

print()
print("=" * 78)
print("七、Meta 元素字符数与显示宽度")
print("=" * 78)
mt = next((l[len("Meta Title:"):].strip() for l in meta_lines if l.startswith("Meta Title:")), "")
md = next((l[len("Meta Description:"):].strip() for l in meta_lines if l.startswith("Meta Description:")), "")
for name, s in [("Meta Title", mt), ("Meta Description", md)]:
    print(f"{name}: raw={raw(s)}  非空白={nonspace(s)}  中文={cjk(s)}  显示宽度={width(s)}  '脚轮'={cnt(s,'脚轮')}")
    print(f"   内容: {s}")

print()
print("=" * 78)
print("八、数据真实性扫描（Brief 第10节禁止清单）")
print("=" * 78)
banned = ["412.7", "1850", "6.2%", "42%", "23.7%", "ISO 22883", "CMAA", "DIN",
          "重型脚轮行业白皮书", "280N", "±0.5", "15N", "30%", "40%", "3万次",
          "25dB", "30dB", "45dB", "2mm", "3mm", "最", "第一", "唯一", "绝对安全"]
for kw in banned:
    hits = [i+1 for i, l in enumerate(lines) if kw in l]
    if hits:
        for ln in hits:
            print(f"  ⚠ '{kw}' 命中 L{ln}: {lines[ln-1][:90]}")
    else:
        print(f"  ✓ '{kw}': 未出现")
# 扫描所有数字（含百分号/N/mm/dB/倍/度）
print()
print("  --- 全文数字片段一览（人工复核用）---")
nums = sorted(set(re.findall(r'[0-9]+(?:\.[0-9]+)?\s*(?:%|N|mm|dB|倍|次|万|亿|°|kg|个|章|定|万)?', body)))
print("  " + " | ".join(nums))
