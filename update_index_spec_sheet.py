# -*- coding: utf-8 -*-
"""更新列表页：news.html 与 news/news-index.html 各加 Pillar E 置顶卡片，
文章计数 14→15；sitemap.xml 新增 URL。带命中校验。"""
import sys

fail = False
def apply(path, revs):
    global fail
    s = open(path, encoding='utf-8').read()
    for old, new, exp, label in revs:
        n = s.count(old)
        if n != exp:
            print(f'!! {path} [{label}] exp={exp} got={n}'); fail = True
        else:
            s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
    print(f'已更新: {path}')

# ---------- news.html ----------
apply('news.html', [
 ('<p>14篇专业脚轮SEO文章，覆盖选型、维护、材质、转向与制动、应用全维度',
  '<p>15篇专业脚轮SEO文章，覆盖选型、维护、材质、转向与制动、规格参数、应用全维度', 1, '计数'),
 ('''        <div class="news-grid">
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-12</div>
            <h3><a href="news/caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南：从判断好坏到验厂签协议的采购方手册</a></h3>''',
  '''        <div class="news-grid">
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-19</div>
            <h3><a href="news/caster-spec-sheet-guide.html">脚轮规格书怎么看？型号代号、承重、偏心距与安装尺寸逐栏解读</a></h3>
            <p>置顶长文：工程视角逐栏读懂一张脚轮参数表——型号代号、安装尺寸、偏心距与回转半径、额定载荷、硬度、结构字段与测试标准，附换件五栏自查清单。</p>
            <a href="news/caster-spec-sheet-guide.html" class="news-more">阅读全文 &rarr;</a>
          </div>
        </div>
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-12</div>
            <h3><a href="news/caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南：从判断好坏到验厂签协议的采购方手册</a></h3>''', 1, '置顶卡片'),
])

# ---------- news/news-index.html ----------
apply('news/news-index.html', [
 ('脚轮.cn知识库汇集14篇专业脚轮SEO文章', '脚轮.cn知识库汇集15篇专业脚轮SEO文章', 1, 'meta计数'),
 ('<p>14篇专业脚轮文章，覆盖选型、维护、材质、转向与制动、应用全维度</p>',
  '<p>15篇专业脚轮文章，覆盖选型、维护、材质、转向与制动、规格参数、应用全维度</p>', 1, '计数'),
 ('''    <div class="container">
      <div class="news-grid">
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-12</div>
            <h3><a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南：从判断好坏到验厂签协议的采购方手册</a></h3>''',
  '''    <div class="container">
      <div class="news-grid">
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-19</div>
            <h3><a href="caster-spec-sheet-guide.html">脚轮规格书怎么看？型号代号、承重、偏心距与安装尺寸逐栏解读</a></h3>
            <p>置顶长文：工程视角逐栏读懂一张脚轮参数表——型号代号、安装尺寸、偏心距与回转半径、额定载荷、硬度、结构字段与测试标准，附换件五栏自查清单。</p>
            <a href="caster-spec-sheet-guide.html" class="news-more">阅读全文 &rarr;</a>
          </div>
        </div>
        <div class="news-card">
          <div class="news-img">&#128204;</div>
          <div class="news-body">
            <div class="news-date">2026-12-12</div>
            <h3><a href="caster-quality-purchase-guide.html">脚轮质量鉴别与采购避坑指南：从判断好坏到验厂签协议的采购方手册</a></h3>''', 1, '置顶卡片'),
])

# ---------- sitemap.xml ----------
apply('sitemap.xml', [
 ('''  <url>
    <loc>https://xn--w40al70a.cn/news/caster-quality-purchase-guide.html</loc>
    <lastmod>2026-12-12</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
</urlset>''',
  '''  <url>
    <loc>https://xn--w40al70a.cn/news/caster-quality-purchase-guide.html</loc>
    <lastmod>2026-12-12</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://xn--w40al70a.cn/news/caster-spec-sheet-guide.html</loc>
    <lastmod>2026-12-19</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
</urlset>''', 1, 'sitemap URL'),
])

if fail:
    print('存在命中异常，请检查'); sys.exit(1)
print('列表页与 sitemap 更新完成。')
