# -*- coding: utf-8 -*-
"""第五篇置顶文（规格书逐栏解读 / Pillar E）SEO 独立复核脚本。
口径对齐 _seo_stat4.py 与 Brief 1.4：去 Meta 后全部正文（含 H1/H2/表格/要点块/FAQ），
按中文字符 [\u4e00-\u9fff] 计分母；"脚轮"按 str.count 计次；站内旧口径 = 次数*2/汉字数。
"""
import re

PATH = r"D:/.workbuddy/2026-10-30-13-29-13/jiaolun-website/drafts/caster-spec-sheet-guide-2026-12-19.md"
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
def width(s): return sum(1 if ord(c) < 128 else 2 for c in s)
SEP = "=" * 78

print(SEP); print("一、字符量三种口径"); print(SEP)
for name, s in [("全文(含Meta)", text), ("正文(去Meta)", body), ("Meta块", meta)]:
    print(f"{name:<16} raw={raw(s):>6}  非空白={nonspace(s):>6}  中文字符={cjk(s):>6}")

print(); print(SEP); print("二、关键词出现次数"); print(SEP)
for kw in ["脚轮", "脚轮.cn", "规格书", "参数", "偏心距", "回转半径", "转动半径",
           "型号代号", "额定载荷", "邵氏", "动载", "静载", "安装高度", "万向轮"]:
    print(f"'{kw}': 全文={cnt(text, kw):>3}  正文={cnt(body, kw):>3}  Meta块={cnt(meta, kw):>3}")

print(); print(SEP); print("三、密度计算（正文/汉字口径 vs 站内旧口径×2）"); print(SEP)
han, k = cjk(body), cnt(body, "脚轮")
print(f"正文汉字={han}  正文'脚轮'={k} 次")
print(f"正文/汉字口径 = {k}/{han} = {k/han*100:.3f}%   [目标 2.0%-2.4%]")
print(f"站内旧口径(×2) = {k}*2/{han} = {k*2/han*100:.3f}%   [目标 4.0%-4.8%]")
print(f"非空白口径 = {k}/{nonspace(body)} = {k/nonspace(body)*100:.3f}%")
print()
print("[差异核验] 主理人基线 : 6431字 / 135次 / 2.099% / 旧4.198%")
print(f"[差异核验] 脚本权威值 : {han}字 / {k}次 / {k/han*100:.3f}% / 旧{k*2/han*100:.3f}%")
print(f"[差异核验] 与主理人差 : 汉字 {han-6431:+d}, 次数 {k-135:+d}")

print(); print(SEP); print("四、逐章节热图：导语 / H2一~九 / 总结"); print(SEP)
h2_idx = [i for i, l in enumerate(body_lines) if l.startswith("## ")]
sections = [("导语(H1+导语+关键要点)", 0, h2_idx[0])]
for j, start in enumerate(h2_idx):
    end = h2_idx[j+1] if j+1 < len(h2_idx) else len(body_lines)
    sections.append((body_lines[start][3:].strip(), start, end))
print(f"{'章节':<44}{'行区间':>12}{'脚轮':>5}{'汉字':>6}{'正文口径':>9}{'旧口径':>9}{'热度':>11}")
print("-" * 108)
tot_k = tot_c = 0
for title, s, e in sections:
    seg = "\n".join(body_lines[s:e])
    kk, cc = cnt(seg, "脚轮"), cjk(seg)
    tot_k += kk; tot_c += cc
    d1 = kk/cc*100 if cc else 0; d2 = d1*2
    if d2 > 5: hot = "🔴旧>5%"
    elif d1 < 1: hot = "🔵正文<1%"
    else: hot = "🟢健康"
    rng = f"L{s+1}-{e}"
    print(f"{title[:42]:<44}{rng:>12}{kk:>5}{cc:>6}{d1:>8.2f}%{d2:>8.2f}%{hot:>11}")
print(f"逐章合计: 脚轮={tot_k}  汉字={tot_c}  (应等于全文正文 {k}/{han})")

print(); print(SEP); print("五、结构性元素统计"); print(SEP)
print(f"H1数量: {sum(1 for l in body_lines if l.startswith('# '))}")
print(f"H2数量: {sum(1 for l in body_lines if l.startswith('## '))}")
print(f"H3数量: {sum(1 for l in body_lines if l.startswith('### '))}")
print(f"表格数(表头分隔行): {sum(1 for l in body_lines if l.strip().startswith('|') and set(l.strip()) <= set('|-: '))}")
links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
external = [(a, u) for a, u in links if u.startswith("http")]
print(f"Markdown链接数(正文): {len(links)}  外链={len(external)}  内链={len(links)-len(external)}")
for a, u in external: print(f"   [外链] {a} -> {u}")
print(f"加粗片段数: {len(re.findall(r'\*\*[^*]+\*\*', body))}")
faq = re.findall(r'^([0-9]+)\. \*\*(.+?？)\*\*', body, re.M)
print(f"FAQ编号+加粗问句以？结尾 条数: {len(faq)}")
for num, q in faq: print(f"   Q{num}: {q}")
print(f"checkbox清单项: {len(re.findall(r'^- \[ \]', body, re.M))}")
print(f"图示建议占位符: {sum(1 for l in body_lines if '图示建议' in l)}")
h2k = [l[3:].strip() for l in body_lines if l.startswith('## ') and '脚轮' in l]
print(f"H2含'脚轮'的章节数: {len(h2k)} / {sum(1 for l in body_lines if l.startswith('## '))}")
for t in h2k: print(f"   含主词H2: {t}")

print(); print(SEP); print("六、可读性 / 前100字"); print(SEP)
print(f"前100字符中'脚轮'次数: {cnt(body[:100], '脚轮')}")
cjk_seq = ''.join(CJK.findall(body))
print(f"前100汉字中'脚轮'次数: {cnt(cjk_seq[:100], '脚轮')}")
print(f"  前100汉字: {cjk_seq[:100]}")
sentences = [s for s in re.split(r'[。！？!?\n]', body) if cjk(s) > 0]
lens = [cjk(s) for s in sentences]
print(f"句子数={len(lens)}  平均句长(中文字符)={sum(lens)/len(lens):.1f}  最长={max(lens)}")
print(f"长句(>40汉字)数={sum(1 for x in lens if x>40)}  占比={sum(1 for x in lens if x>40)/len(lens)*100:.1f}%")

print(); print(SEP); print("七、Meta 元素字符数与显示宽度"); print(SEP)
mt = next((l[len("Meta Title:"):].strip() for l in meta_lines if l.startswith("Meta Title:")), "")
md = next((l[len("Meta Description:"):].strip() for l in meta_lines if l.startswith("Meta Description:")), "")
slug = next((l[len("URL Slug:"):].strip() for l in meta_lines if l.startswith("URL Slug:")), "")
for name, s in [("Meta Title(现稿)", mt), ("Meta Description(现稿)", md), ("URL Slug", slug)]:
    print(f"{name}: raw={raw(s)}  非空白={nonspace(s)}  中文={cjk(s)}  显示宽度={width(s)}  '脚轮'={cnt(s,'脚轮')}")
    print(f"   内容: {s}")

print(); print(SEP); print("八、数据真实性扫描（Brief 第9.2 禁止清单）"); print(SEP)
banned = {
 "静载=动载5~6倍/互斥口径": ["5 至 6 倍", "5~6倍", "5-6倍", "动载 5", "5 倍", "5倍", "1/3", "静载 ≥", "冲击载荷 ≥", "静载≥", "冲击载荷≥"],
 "转动半径=轮径×0.7~1.0": ["0.7~1.0", "0.7-1.0", "0.7 至 1.0", "轮径 × 0.7"],
 "旋转半径=偏心距+轮半径": ["偏心距+轮半径", "偏心距 + 轮半径", "40+50", "40 + 50", "=90"],
 "具体型号参数(48mm/124mm)": ["48mm", "124mm", "48 mm", "124 mm"],
 "电阻/游隙/黄金带伪精确": ["108 Ω", "10⁷", "10⁵", "10⁶", "0.1Ω", "0.15mm", "65–75A", "65-75A", "黄金", "25kg", "30–60kg", "60–120kg", "≥100kg"],
 "发尘量/洁净等级": ["ISO Class", "cm²", "0.5/2/10"],
 "检测伪精确参数": ["10 万次", "10万次", "50 万次", "50万次", "磨损≤1mm", "磨损 ≤1mm", "15%–30%", "15%-30%", "80℃", "168h", "5 Shore A", "跌落 5kg", "50mm 跌落"],
 "安装高度差3-8mm": ["3–8mm", "3-8mm", "3 至 8mm"],
 "存疑标准号 ISO22988/ANSI B56.1": ["22988", "B56.1", "B56", "ANSI", "DIN ", "MIL-STD", "IEC 61340"],
 "英制英寸数值": ["5-5/8", "7-1/2", "英寸", " inch", " mph", "3mph"],
 "市场规模数字": ["412.7", "亿美元", "同比 6.2", "1850 亿", "6.2%", "42%", "23.7%"],
 "绝对化用语": ["最好", "第一", "唯一", "绝对", "100%准确", "100% 准确", "权威定义", "业界公认", "顶级", "最权威", "零风险"],
 "指控性表述": ["虚标", "夸大", "坑人", "黑幕", "乱象", "欺骗", "坑蒙", "公开的秘密", "用错定义"],
}
hit_total = 0
for label, kws in banned.items():
    hits = []
    for kw in kws:
        for i, l in enumerate(lines):
            if kw in l: hits.append((i+1, kw, l.strip()[:110]))
    if hits:
        hit_total += len(hits)
        for ln, kw, frag in hits: print(f"  ⚠ [{label}] '{kw}' L{ln}: {frag}")
    else:
        print(f"  ✓ [{label}] 全部关键词未命中")
print(f"\n  >>> 禁止清单命中共 {hit_total} 条")

print(); print(SEP); print("九、标准号/品牌名/白名单核查"); print(SEP)
print(" -- 出现的标准号 --")
for kw in ["GB/T 14687-2011", "GB/T 14688", "ISO 22877", "ISO 22878", "ISO 22879",
           "ISO 22882", "ISO 22883", "GB/T 531.1", "GB/T 10125", "GB/T 2828.1"]:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    print(f"  '{kw}': {hits if hits else 0}")
print(" -- 竞品品牌名（Brief 4.3 不点名） --")
brands = ["Hamilton", "RWM", "CasterHQ", "飞步", "环球", "凡一", "SizeMarker", "HAMMER",
          "Colson", "Blickle", "凯信", "鹏跃", "泽锋", "明威", "奥得宝", "科顺"]
bh = 0
for kw in brands:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    if hits: bh += 1; print(f"  ⚠ 品牌'{kw}' L{hits}")
print(f"  竞品品牌命中品牌数: {bh} (0=合规)")

print(); print(SEP); print("十、全文数字片段一览（人工复核用）"); print(SEP)
nums = sorted(set(re.findall(r'[0-9]+(?:\.[0-9]+)?\s*(?:%|N|mm|dB|倍|次|万|亿|°|kg|km|h|m/s|HA|英寸|章|定|条|项|问)?', body)))
print("  " + " | ".join(nums))
