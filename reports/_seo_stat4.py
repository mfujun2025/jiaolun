# -*- coding: utf-8 -*-
"""第四篇置顶文（质量鉴别与采购避坑 / Pillar D）SEO 精确统计脚本。
口径对齐 Brief 1.5 与站内 boost_density*.py：去 Meta 后全部正文（含 H1/H2/表格/要点块/FAQ），
按中文字符 [\u4e00-\u9fff] 计分母；"脚轮"按 str.count 计次；站内旧口径 = 次数*2/汉字数。
"""
import re

PATH = r"D:/.workbuddy/2026-10-30-13-29-13/jiaolun-website/drafts/caster-quality-purchase-2026-12-12.md"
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
for kw in ["脚轮", "脚轮.cn", "万向轮", "虚标", "质量鉴别", "采购避坑", "检测报告", "验厂", "技术协议", "动载", "静载"]:
    print(f"'{kw}': 全文={cnt(text, kw):>3}  正文={cnt(body, kw):>3}  Meta块={cnt(meta, kw):>3}")

print(); print(SEP); print("三、密度计算（正文/汉字口径 vs 站内旧口径×2）"); print(SEP)
han, k = cjk(body), cnt(body, "脚轮")
print(f"正文汉字={han}  正文'脚轮'={k} 次")
print(f"正文/汉字口径 = {k}/{han} = {k/han*100:.3f}%")
print(f"站内旧口径(×2) = {k}*2/{han} = {k*2/han*100:.3f}%")
print(f"非空白口径 = {k}/{nonspace(body)} = {k/nonspace(body)*100:.3f}%")
print()
print("[差异核验] 撰稿人自报 : 6628字 / 154次 / 2.32% / 旧4.64%")
print("[差异核验] 主理人核算 : 6808字 / 167次 / 2.453% / 旧4.906%")
print(f"[差异核验] 脚本权威值 : {han}字 / {k}次 / {k/han*100:.3f}% / 旧{k*2/han*100:.3f}%")
print(f"[差异核验] 与撰稿人差 : 汉字 {han-6628:+d}, 次数 {k-154:+d}")
print(f"[差异核验] 与主理人差 : 汉字 {han-6808:+d}, 次数 {k-167:+d}")
print(f"[分隔符] Meta前3行: {[l[:40] for l in lines[meta_idx-3:meta_idx+1]]}")

print(); print(SEP); print("四、逐章节热图：导语 / H2一~八 / 总结"); print(SEP)
h2_idx = [i for i, l in enumerate(body_lines) if l.startswith("## ")]
sections = [("导语(H1+导语+关键要点)", 0, h2_idx[0])]
for j, start in enumerate(h2_idx):
    end = h2_idx[j+1] if j+1 < len(h2_idx) else len(body_lines)
    sections.append((body_lines[start][3:].strip(), start, end))
print(f"{'章节':<46}{'行区间':>12}{'脚轮':>5}{'汉字':>6}{'正文口径':>9}{'旧口径':>9}{'热度':>10}")
print("-" * 106)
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
    print(f"{title[:44]:<46}{rng:>12}{kk:>5}{cc:>6}{d1:>8.2f}%{d2:>8.2f}%{hot:>10}")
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
print(f"FAQ编号问答数: {len(re.findall(r'^[0-9]+\\. \\*\\*', body, re.M))}")
print(f"checkbox清单项: {len(re.findall(r'^- \\[ \\]', body, re.M))}")
print(f"图示建议占位符: {sum(1 for l in body_lines if '图示建议' in l)}")
h2k = [l[3:].strip() for l in body_lines if l.startswith('## ') and '脚轮' in l]
print(f"H2含'脚轮'的章节数: {len(h2k)} / {sum(1 for l in body_lines if l.startswith('## '))}")
for t in h2k: print(f"   含主词H2: {t}")

print(); print(SEP); print("六、可读性 / 前100字"); print(SEP)
print(f"前100字符中'脚轮'次数: {cnt(body[:100], '脚轮')}")
cjk_seq = ''.join(CJK.findall(body))
print(f"前100汉字中'脚轮'次数: {cnt(cjk_seq[:100], '脚轮')}")
sentences = [s for s in re.split(r'[。！？!?\n]', body) if cjk(s) > 0]
lens = [cjk(s) for s in sentences]
print(f"句子数={len(lens)}  平均句长(中文字符)={sum(lens)/len(lens):.1f}  最长={max(lens)}")
print(f"长句(>40汉字)数={sum(1 for x in lens if x>40)}  占比={sum(1 for x in lens if x>40)/len(lens)*100:.1f}%")

print(); print(SEP); print("七、Meta 元素字符数与显示宽度（含备选）"); print(SEP)
mt = next((l[len("Meta Title:"):].strip() for l in meta_lines if l.startswith("Meta Title:")), "")
md = next((l[len("Meta Description:"):].strip() for l in meta_lines if l.startswith("Meta Description:")), "")
slug = next((l[len("URL Slug:"):].strip() for l in meta_lines if l.startswith("URL Slug:")), "")
for name, s in [("Meta Title(现稿)", mt), ("Meta Description(现稿)", md), ("URL Slug", slug)]:
    print(f"{name}: raw={raw(s)}  非空白={nonspace(s)}  中文={cjk(s)}  显示宽度={width(s)}  '脚轮'={cnt(s,'脚轮')}")
    print(f"   内容: {s}")
TITLES = [
 ("T-A 手册式", "脚轮质量鉴别与采购避坑：从判断好坏到验厂签协议的采购方手册"),
 ("T-B 问答式", "怎么判断脚轮质量好坏？脚轮采购避坑、验厂与到货验收全解析"),
 ("T-C 并列式", "脚轮质量怎么判断？承重核实、检测报告辨伪与采购避坑指南"),
 ("T-0 现稿", "脚轮质量鉴别与采购避坑指南：从判断好坏到验厂签协议"),
]
print("\n-- Title 备选宽度 --")
for name, s in TITLES:
    print(f"{name:<14} raw={raw(s):>3} 中文={cjk(s):>3} 显示宽度={width(s):>3} '脚轮'={cnt(s,'脚轮')} 含'指南'={'指南' in s} | {s}")
DESCS = [
 ("D-1", "怎么判断脚轮质量好坏？采购方视角讲清脚轮质量鉴别、承重虚实核对、检测报告辨伪、标准适用边界、供应商验厂、技术协议与到货抽检，附自查清单。脚轮.cn公开标注口径，接受核验。"),
 ("D-2", "脚轮采购避坑一次讲清：五维质量判断、动载静载核实、GB/T 14687标准对照、检测报告辨伪、供应商验厂清单、技术协议与到货六查。脚轮.cn公开检测流程，欢迎核验。"),
 ("D-3", "脚轮质量鉴别与采购避坑：判断好坏、核对标称承重、辨别检测报告、验厂与签技术协议、到货六查，采购方闭环方法附自查清单。脚轮.cn厂家公开标注口径，接受核验。"),
]
print("\n-- Description 备选宽度 --")
for name, s in DESCS:
    print(f"{name} raw={raw(s):>3} 中文={cjk(s):>3} 显示宽度={width(s):>3} '脚轮'={cnt(s,'脚轮')} | {s}")

print(); print(SEP); print("八、数据真实性扫描（Brief 10.2 的 14 条禁止清单）"); print(SEP)
banned = {
 "1 伪精确事故数": ["17 起", "17起", "工业脚轮断裂"],
 "2 ISO22881当动载": ["1/3", "动载为静载"],
 "3 ISO2288伪精确": ["ISO 2288（", "8 吨", "12 吨", "ISO2288"],
 "4 GB/T232张冠": ["GB/T 232", "600℃", "GB/T232"],
 "5 GB/T22764存疑": ["GB/T 22764", "22764"],
 "6 GB/T14688当现行": ["GB/T 14688"],
 "7 EN12532/ISO22877耐磨": ["EN 12532", "12532"],
 "8 非脚轮标准": ["DIN 15155", "ANSI/DF", "MIL-STD-810G", "IEC 61340", "DIN ", "ANSI"],
 "9 YY/T1057": ["YY/T 1057", "YY/T1057"],
 "10 厂商营销数据": ["85%", "100%真实", "100% 真实", "故障率低于"],
 "11 伪精确材料对比": ["30%", "50%", "2–3 倍", "2-3 倍", "90A", "80A", "高约 10%"],
 "12 具体检测参数": ["500km", "5 万次", "4Nm", "≤5°", "72h", "10km", "2mm", "1.5 倍", "变形≤3%"],
 "13 行业黑幕表述": ["公开的秘密", "第二大陷阱", "三无产品", "黑幕", "坑蒙拐骗"],
 "14 市场规模数字": ["412.7", "1850 亿", "1850亿", "6.2%", "42%", "23.7%", "亿美元"],
}
for label, kws in banned.items():
    hits = []
    for kw in kws:
        for i, l in enumerate(lines):
            if kw in l: hits.append((i+1, kw, l.strip()[:100]))
    if hits:
        for ln, kw, frag in hits: print(f"  ⚠ [{label}] '{kw}' L{ln}: {frag}")
    else:
        print(f"  ✓ [{label}] 全部关键词未命中")

print(); print("  -- 白名单标准在正文的出现（核对表述正确性）--")
standards = ["GB/T 14687-2011", "GB/T 14688-1993", "ISO 22883:2004", "ISO 22877", "ISO 22878",
             "ISO 22879", "ISO 22880", "ISO 22881", "ISO 22882", "ISO 22884", "EN 12531",
             "EN 12528", "QB/T 4765-2014", "QB/T 5224-2018", "GB/T 2828.1", "GB/T 531.1",
             "GB/T 10125", "CMA", "CNAS"]
for kw in standards:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    if hits:
        print(f"  '{kw}': 正文 {len(hits)} 次 @ L{hits[:6]}")
        for ln in hits[:2]: print(f"       L{ln}: {body_lines[ln-1].strip()[:115]}")
    else:
        print(f"  '{kw}': 正文 0 次")

print(); print(SEP); print("九、中立性边界扫描（Brief 第5节）"); print(SEP)
brands = ["凯信", "凯信达", "鹏跃", "泽锋", "飞步", "明威", "奥得宝", "科顺", "环球脚轮", "爱采购"]
for kw in brands:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    if hits: print(f"  ⚠ 竞品品牌'{kw}' L{hits}")
print("  (以上无输出=竞品品牌零命中)")
for kw in ["最好", "第一", "唯一", "绝对", "100%真实", "零风险", "行业第一", "质量最好", "最权威", "顶级", "最"]:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    for ln in hits: print(f"  ⚠ 绝对化候选'{kw}' L{ln}: {body_lines[ln-1].strip()[:100]}")
for kw in ["虚标", "乱象", "黑幕", "坑蒙", "欺骗消费者", "坑人", "公开的秘密"]:
    hb = [i+1 for i, l in enumerate(body_lines) if kw in l]
    hm = [i+1 for i, l in enumerate(meta_lines) if kw in l]
    print(f"  '{kw}': 正文={hb if hb else '0'}  Meta块={hm if hm else '0'}")
print("  厂家自证措辞抽检:")
for kw in ["脚轮.cn 作为生产厂家", "公开承重标注口径", "接受采购方核验", "接受", "核验"]:
    hits = [i+1 for i, l in enumerate(body_lines) if kw in l]
    print(f"    '{kw}': {hits if hits else '0'}")

print(); print(SEP); print("十、全文数字片段一览（人工复核用）"); print(SEP)
nums = sorted(set(re.findall(r'[0-9]+(?:\.[0-9]+)?\s*(?:%|N|mm|dB|倍|次|万|亿|°|kg|km|h|m/s|个|章|定|条|项|问)?', body)))
print("  " + " | ".join(nums))
