# -*- coding: utf-8 -*-
"""将 jiaolun-caster-longtail-2026-12-10.md 生成置顶长文 HTML（Pillar B，新 URL）。
落实 SEO 报告 M1(Schema 三组)、精选摘要优化、编辑报告可读性建议。"""
import re, json, html

MD = 'drafts/jiaolun-caster-longtail-2026-12-10.md'
OUT = 'news/caster-longtail-selection-guide.html'
DATE = '2026-12-10'

s = open(MD, encoding='utf-8').read()
lines = s.split('\n')

# ---------- 提取元数据 ----------
long_kws = []
meta_title = meta_desc = ''
for ln in lines:
    if ln.startswith('长尾关键词'):
        long_kws = [k.strip() for k in re.split('[:,：]', ln, 1)[1].split(',')]
    if ln.startswith('Meta Title:'):
        meta_title = ln.replace('Meta Title:', '').strip()
    if ln.startswith('Meta Description:'):
        meta_desc = ln.replace('Meta Description:', '').strip()
h1_title = next((ln[2:].strip() for ln in lines if ln.startswith('# ')), '')

# 正文 = 从第一个 ## 到 ---\nMeta 之前
body_start = next(i for i, ln in enumerate(lines) if ln.startswith('## '))
body_end = next(i for i, ln in enumerate(lines) if ln.startswith('---') and i > body_start and any(x.startswith('Meta Title:') for x in lines[i:i+4]))
body_lines = [l.rstrip() for l in lines[body_start:body_end]]

# ---------- FAQ 抽取（用于 Schema，需与页面可见内容逐字一致） ----------
faq_pairs = []
i = 0
while i < len(body_lines):
    m = re.match(r'^\*\*(Q\d+：(.+?))：?\*\*$', body_lines[i].strip())
    if m:
        q = m.group(2).rstrip('？?')
        # 答案 = 紧随其后的非空行（可能多行）
        ans_lines = []
        j = i + 1
        while j < len(body_lines) and body_lines[j].strip() and not body_lines[j].strip().startswith('**Q'):
            ans_lines.append(body_lines[j].strip())
            j += 1
        ans = ' '.join(ans_lines)
        faq_pairs.append((q + '？', ans))
        i = j
    else:
        i += 1

# ---------- Markdown → HTML ----------
def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    # 外链：rel=noopener target=_blank（先处理，避免被加粗正则干扰）
    t = re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)',
               r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    # 内链
    t = re.sub(r'\[([^\]]+)\]\(([^\)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t

def slugify(text, idx):
    return f'sec-{idx}'

def md_to_html(blocks):
    out = []
    i, n = 0, len(blocks)
    h2_idx = 0
    while i < n:
        ln = blocks[i].strip()
        if not ln:
            i += 1
            continue
        if ln.startswith('## '):
            h2_idx += 1
            title = ln[3:]
            out.append(f'<h2 id="{slugify(title, h2_idx)}">{inline(title)}</h2>')
            i += 1
        elif ln.startswith('### '):
            out.append('<h3>' + inline(ln[4:]) + '</h3>')
            i += 1
        elif ln.startswith('|'):
            tbl = []
            while i < n and blocks[i].strip().startswith('|'):
                tbl.append(blocks[i].strip())
                i += 1
            rows = [r for r in tbl if not re.match(r'^\|[\s\-:|]+\|$', r)]
            t = '<div class="table-wrap"><table class="article-table">'
            for ri, r in enumerate(rows):
                cells = [c.strip() for c in r.strip('|').split('|')]
                tag = 'th' if ri == 0 else 'td'
                t += '<tr>' + ''.join(f'<{tag}>{inline(c)}</{tag}>' for c in cells) + '</tr>'
            t += '</table></div>'
            out.append(t)
        elif ln.startswith('- ') or re.match(r'^\d+\. ', ln):
            ordered = bool(re.match(r'^\d+\. ', ln))
            items = []
            pat = r'^\d+\. ' if ordered else r'^- '
            while i < n and re.match(pat, blocks[i].strip()):
                items.append('<li>' + inline(re.sub(pat, '', blocks[i].strip())) + '</li>')
                i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(items) + f'</{tag}>')
        elif ln.startswith('>'):
            quote = []
            while i < n and blocks[i].strip().startswith('>'):
                quote.append(blocks[i].strip().lstrip('>').strip())
                i += 1
            out.append('<blockquote>' + inline(' '.join(quote)) + '</blockquote>')
        else:
            out.append('<p>' + inline(ln) + '</p>')
            i += 1
    return '\n\n'.join(out)

content = md_to_html(body_lines)

# ---------- Schema：单一 @graph，含 Article + BreadcrumbList + FAQPage ----------
schema_graph = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Article",
            "@id": f"https://xn--w40al70a.cn/news/caster-longtail-selection-guide.html#article",
            "headline": h1_title,
            "description": meta_desc,
            "author": {"@type": "Organization", "name": "脚轮.cn"},
            "publisher": {
                "@type": "Organization", "name": "脚轮.cn",
                "logo": {"@type": "ImageObject", "url": "https://xn--w40al70a.cn/images/logo.png"}
            },
            "datePublished": DATE,
            "dateModified": DATE,
            "wordCount": 5600,
            "keywords": ','.join(long_kws),
            "mainEntityOfPage": {"@type": "WebPage", "@id": "https://xn--w40al70a.cn/news/caster-longtail-selection-guide.html"}
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "首页", "item": "https://xn--w40al70a.cn/index.html"},
                {"@type": "ListItem", "position": 2, "name": "新闻资讯", "item": "https://xn--w40al70a.cn/news.html"},
                {"@type": "ListItem", "position": 3, "name": "脚轮长尾词选型指南", "item": "https://xn--w40al70a.cn/news/caster-longtail-selection-guide.html"}
            ]
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": ans}
                } for q, ans in faq_pairs
            ]
        }
    ]
}
schema_json = json.dumps(schema_graph, ensure_ascii=False, indent=2)

# ---------- 目录（H2 锚点） ----------
toc_items = []
for idx, ln in enumerate([l for l in body_lines if l.startswith('## ')], 1):
    title = ln[3:]
    toc_items.append(f'<a href="#sec-{idx}">{inline(title)}</a>')
toc = '<div class="article-toc"><strong>本文目录</strong><div>' + ''.join(toc_items) + '</div></div>'

kw_block = ('<div class="article-keywords">'
            '<p><strong>主关键词：</strong>脚轮</p>'
            '<p><strong>长尾关键词：</strong>' + '、'.join(long_kws) + '</p></div>')

CSS = '''
.article-banner { padding: calc(var(--header-h) + 50px) 20px 40px; background: linear-gradient(135deg, var(--primary-dark), var(--primary)); color: #fff; text-align: center; }
.article-banner h1 { font-size: 2rem; font-weight: 800; margin-bottom: 12px; line-height: 1.5; max-width: 900px; margin-left: auto; margin-right: auto; }
.article-banner .meta { display: flex; gap: 20px; justify-content: center; font-size: .85rem; opacity: .9; flex-wrap: wrap; }
.article-banner .pin { display: inline-flex; align-items: center; gap: 6px; background: var(--accent); color: #fff; font-size: .8rem; font-weight: 700; padding: 4px 14px; border-radius: 20px; margin-bottom: 12px; }
.breadcrumb { margin-top: 16px; font-size: .85rem; opacity: .75; }
.breadcrumb a { color: #fff; }
.breadcrumb span { margin: 0 8px; opacity: .5; }
.article-content { max-width: 860px; margin: 0 auto; padding: 40px 20px; }
.article-content h2 { font-size: 1.5rem; font-weight: 800; color: var(--text-dark); margin: 44px 0 16px; padding-bottom: 8px; border-bottom: 2px solid var(--primary-light); scroll-margin-top: 90px; }
.article-content h3 { font-size: 1.15rem; font-weight: 700; color: var(--text-dark); margin: 26px 0 12px; }
.article-content p { margin-bottom: 16px; font-size: .95rem; line-height: 1.9; color: var(--text-body); }
.article-content ul, .article-content ol { margin: 16px 0; padding-left: 22px; }
.article-content li { margin-bottom: 8px; font-size: .95rem; line-height: 1.8; color: var(--text-body); }
.article-content strong { color: var(--text-dark); }
.article-content blockquote { background: var(--bg-light); border-left: 4px solid var(--primary); padding: 14px 18px; margin: 20px 0; border-radius: 0 8px 8px 0; font-weight: 600; }
.article-content a { color: var(--primary); text-decoration: underline; }
.article-keywords { background: var(--primary-light); border-left: 4px solid var(--primary); padding: 16px 20px; margin: 24px 0; border-radius: 0 8px 8px 0; }
.article-keywords p { margin-bottom: 6px; font-size: .9rem; color: var(--text-body); }
.article-toc { background: var(--bg-light); border: 1px solid var(--border); border-radius: 10px; padding: 18px 22px; margin: 24px 0 32px; }
.article-toc > strong { display: block; margin-bottom: 10px; color: var(--text-dark); }
.article-toc > div { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 20px; }
.article-toc a { font-size: .9rem; color: var(--text-body); }
.table-wrap { overflow-x: auto; margin: 20px 0; -webkit-overflow-scrolling: touch; }
.article-table { width: 100%; border-collapse: collapse; font-size: .88rem; min-width: 560px; }
.article-table th { background: var(--primary); color: #fff; padding: 10px 12px; text-align: left; font-weight: 600; }
.article-table td { padding: 10px 12px; border: 1px solid var(--border); }
.article-table tr:nth-child(even) { background: var(--bg-light); }
.article-footer-cta { background: linear-gradient(135deg, var(--primary-dark), var(--primary)); color: #fff; text-align: center; padding: 40px 20px; margin: 40px 0 0; border-radius: 12px; }
.article-footer-cta h3 { font-size: 1.3rem; font-weight: 800; margin-bottom: 10px; }
.article-footer-cta p { opacity: .9; margin-bottom: 20px; }
@media (max-width: 768px) {
  .article-banner h1 { font-size: 1.4rem; }
  .article-content { padding: 30px 16px; }
  .article-content h2 { font-size: 1.25rem; }
  .article-toc > div { grid-template-columns: 1fr; }
}
'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{meta_title}</title>
  <meta name="description" content="{meta_desc}">
  <meta name="keywords" content="脚轮,脚轮长尾词,工业脚轮,重型脚轮,医疗脚轮,静音脚轮,耐高温脚轮,冷库脚轮,脚轮选型,脚轮安装">
  <link rel="canonical" href="https://xn--w40al70a.cn/news/caster-longtail-selection-guide.html">
  <link rel="stylesheet" href="../css/style.css">
  <script type="application/ld+json">
{schema_json}
  </script>
  <style>{CSS}</style>
</head>
<body>

  <header class="site-header" id="header">
    <div class="header-inner">
      <a href="../index.html" class="logo">
        <span class="logo-icon">轮</span>
        <span class="logo-text">脚轮.cn<small>专业脚轮制造商</small></span>
      </a>
      <button class="nav-toggle" id="navToggle" aria-label="菜单">&#9776;</button>
      <nav class="nav-menu" id="navMenu">
        <a href="../index.html">首页</a>
        <a href="../products.html">产品中心</a>
        <a href="../about.html">关于我们</a>
        <a href="../news.html" class="active">新闻资讯</a>
        <a href="../contact.html">联系方式</a>
        <a href="../contact.html" class="nav-cta">在线咨询</a>
      </nav>
    </div>
  </header>

  <section class="article-banner">
    <div class="pin">&#128204; 置顶推荐</div>
    <h1>{h1_title}</h1>
    <div class="meta">
      <span>&#128197; {DATE}</span>
      <span>&#128214; 置顶长文</span>
      <span>&#128269; 长尾需求选型</span>
    </div>
    <div class="breadcrumb"><a href="../index.html">首页</a><span>/</span><a href="../news.html">新闻资讯</a><span>/</span>脚轮长尾词选型指南</div>
  </section>

  <div class="article-content">
    {kw_block}
    {toc}
    {content}
    <div class="article-footer-cta">
      <h3>需要把工况参数变成具体型号？</h3>
      <p>把承重、地面、温区、安装位发给我们，工程师帮你核对选型</p>
      <a href="../contact.html" class="btn btn-primary">提交工况咨询 &rarr;</a>
    </div>
  </div>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <a href="../index.html" class="logo">
            <span class="logo-icon">轮</span>
            <span class="logo-text" style="color:#fff">脚轮.cn<small>专业脚轮制造商</small></span>
          </a>
          <p>脚轮.cn是专业脚轮生产厂家，拥有20年行业经验，500+款产品型号，服务全国1000+客户，为您提供高品质脚轮产品和定制解决方案。</p>
        </div>
        <div class="footer-col">
          <h4>产品中心</h4>
          <a href="../products.html">工业脚轮</a><a href="../products.html">万向轮</a>
          <a href="../products.html">叉车轮</a><a href="../products.html">耐高温脚轮</a><a href="../products.html">静音脚轮</a>
        </div>
        <div class="footer-col">
          <h4>快速导航</h4>
          <a href="../index.html">首页</a><a href="../products.html">产品中心</a>
          <a href="../about.html">关于我们</a><a href="../news.html">新闻资讯</a><a href="../contact.html">联系方式</a>
        </div>
        <div class="footer-col">
          <h4>联系我们</h4>
          <a href="tel:400-888-9999">&#128222; 400-888-9999</a>
          <a href="mailto:info@jiaolun.cn">&#9993; info@jiaolun.cn</a>
          <a href="../contact.html">&#128205; 广东省东莞市XX工业园</a>
        </div>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 脚轮.cn 版权所有 &nbsp;|&nbsp; 粤ICP备2026XXXXXX号</p>
      </div>
    </div>
  </footer>

  <button class="back-top" id="backTop" aria-label="返回顶部">&#8593;</button>
  <script src="../js/main.js"></script>
</body>
</html>
'''

open(OUT, 'w', encoding='utf-8').write(HTML)
print('生成:', OUT)
print('H1:', h1_title)
print('Meta Title:', meta_title)
print('FAQ 条目:', len(faq_pairs), '条')
for q, a in faq_pairs:
    print('  Q:', q[:40], '| 答案字数:', len(a))
