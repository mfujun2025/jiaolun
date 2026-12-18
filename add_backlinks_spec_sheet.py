# -*- coding: utf-8 -*-
"""为 A/B/C/D 四篇 Pillar 增加指向 Pillar E（脚轮规格书逐栏解读）的反向链接，
形成五 Pillar 入链闭环。锚文本统一"脚轮规格书逐栏解读"，语气"配合更完整"。
另修正 C/D 的姊妹篇计数表述（加入 E 后过时）。带命中校验。"""
import sys

EDITS = {
 'news/caster-comprehensive-guide.html': [
   ('<p>本文侧重品类广度。想深入脚轮怎么转、怎样才算停得住——万向轮与定向轮的搭配、刹车类型与制动原理——参见<a href="caster-steering-brake-guide.html">脚轮转向与制动专论</a>，两篇配合更完整。</p>',
    '<p>本文侧重品类广度。想深入脚轮怎么转、怎样才算停得住——万向轮与定向轮的搭配、刹车类型与制动原理——参见<a href="caster-steering-brake-guide.html">脚轮转向与制动专论</a>，两篇配合更完整。</p>\n\n<p>规格书上的型号代号、轮径与安装高度、偏心距与回转半径、额定载荷这些字段各是什么意思、怎么量，参见<a href="caster-spec-sheet-guide.html">脚轮规格书逐栏解读</a>，与本篇配合更完整。</p>', 1, 'A 反向链接'),
 ],
 'news/caster-longtail-selection-guide.html': [
   ('<p>标称承重是否真实、检测报告依据哪个标准、到货怎么验，参见<a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南</a>，与本篇配合更完整。</p>',
    '<p>标称承重是否真实、检测报告依据哪个标准、到货怎么验，参见<a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南</a>，与本篇配合更完整。</p>\n\n<p>选型用到的那些参数本身怎么读——型号代号怎么拆、偏心距与回转半径怎么区分、额定载荷与邵氏硬度标注是什么意思，参见<a href="caster-spec-sheet-guide.html">脚轮规格书逐栏解读</a>，与本篇配合更完整。</p>', 1, 'B 反向链接'),
 ],
 'news/caster-steering-brake-guide.html': [
   ('<h3>1.4 本文与两篇"姊妹篇"的分工</h3>',
    '<h3>1.4 本文与其他 Pillar 的分工</h3>', 1, 'C 标题计数'),
   ('<p>脚轮.cn 已有多篇长文。<strong>本篇专论脚轮转向与制动机制</strong>——主角是万向轮、定向轮和刹车机构本身。想要品类广度扫盲见<a href="caster-comprehensive-guide.html">脚轮完全指南（品类基础总览）</a>；想按承重地面反查见<a href="caster-longtail-selection-guide.html">脚轮长尾词选型指南（按需求反查）</a>；想核对检测报告与到货验收见<a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南</a>。</p>',
    '<p>脚轮.cn 已有多篇长文。<strong>本篇专论脚轮转向与制动机制</strong>——主角是万向轮、定向轮和刹车机构本身。想要品类广度扫盲见<a href="caster-comprehensive-guide.html">脚轮完全指南（品类基础总览）</a>；想按承重地面反查见<a href="caster-longtail-selection-guide.html">脚轮长尾词选型指南（按需求反查）</a>；想核对检测报告与到货验收见<a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南</a>；规格书上偏心距、回转半径、刹车代号这些字段怎么读、怎么量、怎么标进图纸，见<a href="caster-spec-sheet-guide.html">脚轮规格书逐栏解读</a>。</p>', 1, 'C 反向链接'),
 ],
 'news/caster-quality-purchase-guide.html': [
   ('<h3>1.5 本文与三篇姊妹篇的分工</h3>',
    '<h3>1.5 本文与其他 Pillar 的分工</h3>', 1, 'D 标题计数'),
   ('<p>边界先说清：<strong>本篇专论脚轮质量鉴别与采购避坑</strong>，主角是判断方法、验收流程与采购条款。品类广度见<a href="caster-comprehensive-guide.html">脚轮完全指南（品类基础总览）</a>；按承重地面场景反查见<a href="caster-longtail-selection-guide.html">脚轮长尾词选型指南（按需求反查）</a>；转向制动原理见<a href="caster-steering-brake-guide.html">脚轮转向与制动专论</a>；一般选购见<a href="caster-selection-guide.html">脚轮选型系统方法（从需求到落地）</a>。</p>',
    '<p>边界先说清：<strong>本篇专论脚轮质量鉴别与采购避坑</strong>，主角是判断方法、验收流程与采购条款。品类广度见<a href="caster-comprehensive-guide.html">脚轮完全指南（品类基础总览）</a>；按承重地面场景反查见<a href="caster-longtail-selection-guide.html">脚轮长尾词选型指南（按需求反查）</a>；转向制动原理见<a href="caster-steering-brake-guide.html">脚轮转向与制动专论</a>；一般选购见<a href="caster-selection-guide.html">脚轮选型系统方法（从需求到落地）</a>；规格书末尾的执行标准、额定载荷与邵氏硬度这些字段怎么读、适用范围怎么看，见<a href="caster-spec-sheet-guide.html">脚轮规格书逐栏解读</a>，与本篇配合更完整。</p>', 1, 'D 反向链接'),
 ],
}

fail = False
for path, revs in EDITS.items():
    s = open(path, encoding='utf-8').read()
    for old, new, exp, label in revs:
        n = s.count(old)
        if n != exp:
            print(f'!! {path} [{label}] exp={exp} got={n}'); fail = True
        else:
            s = s.replace(old, new)
    if not fail:
        open(path, 'w', encoding='utf-8').write(s)
        print(f'已更新: {path}')

if fail:
    print('存在命中异常，请检查（部分文件可能已写盘）'); sys.exit(1)
print('四篇反向互链落地完成。')
