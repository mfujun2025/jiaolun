# -*- coding: utf-8 -*-
"""密度回补：整合降密后正文口径 1.924% < 2% 下限。
在高权重位置（关键要点/标题/引导句）自然补回主词约 9 次；删 L304 contact 重复到 3 处。
"""
import re
MD = 'drafts/caster-quality-purchase-2026-12-12.md'
s = open(MD, encoding='utf-8').read()
applied, skipped = [], []

def rep(old, new, label):
    global s
    n = s.count(old)
    if n == 1:
        s = s.replace(old, new); applied.append(label)
    else:
        skipped.append((label, n))

# 删 8.4 节末 contact（保留 1.5/8.5/总结 3 处）
rep('也接受技术协议与抽检条款，验收不合格按约定处理。有需要可走[脚轮定制与技术咨询](../contact.html)。',
    '也接受技术协议与抽检条款，验收不合格按约定处理。', '删8.4 contact重复')

# 高权重位置补主词（9 处）
rep('> - 标称承重不宜直接当选型依据：', '> - 脚轮标称承重不宜直接当选型依据：', '补1 要点块')
rep('### 3.1 报告三看', '### 3.1 脚轮检测报告三看', '补2 H3')
rep('营业执照、质量体系认证属初筛项，说明供应商具备基本管理条件，但不等于每批脚轮都稳定。',
    '脚轮厂家的营业执照、质量体系认证属初筛项，说明供应商具备基本管理条件，但不等于每批脚轮都稳定。', '补3 5.1引导句')
rep('到厂可看冲压注塑设备、模具精度、热处理记录，以及硬度计、负荷试验机等质检工位。',
    '到厂可看脚轮冲压注塑设备、模具精度、热处理记录，以及硬度计、负荷试验机等质检工位。', '补4 5.2引导句')
rep('写清失效判定标准、响应时限、备件供应承诺与追溯期限。',
    '写清脚轮失效判定标准、响应时限、备件供应承诺与追溯期限。', '补5 6.3引导句')
rep('封样照片、技术要求、验收细则全部书面化，由双方确认版本。',
    '脚轮封样照片、技术要求、验收细则全部书面化，由双方确认版本。', '补6 6.4引导句')
rep('抽样数量、判定标准、测试方法应在下单前约定，不要到货后再商量。',
    '脚轮抽样数量、判定标准、测试方法应在下单前约定，不要到货后再商量。', '补7 7.2引导句')
rep('外观结构只做初筛。脚轮看着扎实，不代表标称承重经过验证；',
    '外观结构只做初筛。脚轮看着扎实，不代表脚轮标称承重经过验证；', '补8 1.6句')
rep('采购避坑是一条闭环。前半段靠判断：',
    '脚轮采购避坑是一条闭环。前半段靠判断：', '补9 总结句')

open(MD, 'w', encoding='utf-8').write(s)

body = re.split(r'---\s*\n\s*Meta Title:', s)[0]
han = len(re.findall(r'[\u4e00-\u9fff]', body)); cnt = body.count('脚轮')
print(f'=== 密度回补完成 ===')
print(f'应用 {len(applied)} 项，跳过 {len(skipped)} 项')
for lab, n in skipped: print(f'  ⚠ 未命中: {lab} (count={n})')
print(f'正文汉字 {han} / 脚轮 {cnt} 次 / {cnt/han*100:.3f}% / 旧口径x2 {cnt*2/han*100:.3f}%')
print(f'达标判定(2-5%): {"✓" if 2 <= cnt/han*100 <= 5 else "✗"}')
print(f'contact链接: {body.count("../contact.html")} 处 | products: {body.count("../products.html")} 处')
