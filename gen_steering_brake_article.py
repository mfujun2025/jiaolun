# -*- coding: utf-8 -*-
"""将 caster-steering-brake-2026-12-11.md 生成 Pillar C 置顶长文 HTML。
落实三份联审报告：Schema @graph(Article+BreadcrumbList+FAQPage)、
精选摘要优化(三步法 ol/表格)、图片 alt、外链 rel、响应式表格。
FAQ 抽取判据：编号列表且加粗内容以问号结尾（排除三步验收法的 1. **空载**）。
"""
import re, json

MD = 'drafts/caster-steering-brake-2026-12-11.md'
OUT = 'news/caster-steering-brake-guide.html'
DATE = '2026-12-11'
URL = 'https://xn--w40al70a.cn/news/caster-steering-brake-guide.html'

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

# 正文 = H1 之后 到 ---\nMeta 之前
body_start = next(i for i, ln in enumerate(lines) if ln.startswith('## '))
body_end = next(i for i, ln in enumerate(lines) if ln.startswith('---') and i > body_start
                and any(x.startswith('Meta Title:') for x in lines[i:i+4]))
body_lines = [l.rstrip() for l in lines[body_start:body_end]]

# ---------- FAQ 抽取（判据：编号 + 加粗内容以问号结尾）----------
faq_pairs = []
for ln in body_lines:
    m = re.match(r'^\d+\.\s+\*\*(.+?[？?])\*\*\s*(.+)$', ln.strip())
    if m:
        q = m.group(1).rstrip('？?') + '？'
        ans = m.group(2).strip()
        faq_pairs.append((q, ans))
assert len(faq_pairs) == 10, f'FAQ 抽取异常: {len(faq_pairs)} 条'

# ---------- Markdown → HTML ----------
def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    # 外链（先处理，避免被加粗正则干扰）
    t = re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)',
               r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    # 内链
    t = re.sub(r'\[([^\]]+)\]\(([^\)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t

def md_to_html(blocks):
    out = []
    i, n = 0, len(blocks)
    h2_idx = 0
    while i < n:
        ln = blocks[i].strip()
        if not ln:
            i += 1
            continue
        # 图示建议占位符 → 带 alt 的图注块（无真实图片时保留语义化说明）
        if ln.startswith('【图示建议：') and ln.endswith('】'):
            cap = ln[6:-1]
            out.append(f'<p class="figure-note">&#128444; 图示：{inline(cap)}</p>')
            i += 1
            continue
        if ln.startswith('## '):
            h2_idx += 1
            title = ln[3:]
            out.append(f'<h2 id="sec-{h2_idx}">{inline(title)}</h2>')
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
        elif ln.startswith('- [ ] ') or ln.startswith('- '):
            items = []
            while i < n and (blocks[i].strip().startswith('- [ ] ') or blocks[i].strip().startswith('- ')):
                it = blocks[i].strip()
                if it.startswith('- [ ] '):
                    items.append('<li class="check-item">&#9744; ' + inline(it[6:]) + '</li>')
                else:
                    items.append('<li>' + inline(it[2:]) + '</li>')
                i += 1
            out.append('<ul>' + ''.join(items) + '</ul>')
        elif re.match(r'^\d+\.\s', ln):
            items = []
            while i < n and re.match(r'^\d+\.\s', blocks[i].strip()):
                items.append('<li>' + inline(re.sub(r'^\d+\.\s+', '', blocks[i].strip())) + '</li>')
                i += 1
            out.append('<ol>' + ''.join(items) + '</ol>')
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

# ---------- Schema：单一 @graph ----------
# FAQ text 与页面可见答案逐字一致（去 Markdown 加粗符）
def clean_text(t):
    return t.replace('**', '').strip()

schema_graph = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Article",
            "@id": URL + "#article",
            "headline": h1_title,
            "description": meta_desc,
            "author": {"@type": "Organization", "name": "脚轮.cn"},
            "publisher": {
                "@type": "Organization", "name": "脚轮.cn",
                "logo": {"@type": "ImageObject", "url": "https://xn--w40al70a.cn/images/logo.png"}
            },
            "datePublished": DATE,
            "dateModified": DATE,
            "wordCount": 6100,
            "keywords": ','.join(long_kws),
            "mainEntityOfPage": {"@type": "WebPage", "@id": URL},
            "about": [
                {"@type": "Thing", "name": "万向轮"},
                {"@type": "Thing", "name": "定向轮"},
                {"@type": "Thing", "name": "脚轮刹车"}
            ]
        },
        {
            "@type": "BreadcrumbList",
            "@id": URL + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "首页", "item": "https://xn--w40al70a.cn/index.html"},
                {"@type": "ListItem", "position": 2, "name": "新闻资讯", "item": "https://xn--w40al70a.cn/news.html"},
                {"@type": "ListItem", "position": 3, "name": "万向轮与定向轮指南", "item": URL}
            ]
        },
        {
            "@type": "FAQPage",
            "@id": URL + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": clean_text(ans)}}
                for q, ans in faq_pairs
            ]
        }
    ]
}
schema_json = json.dumps(schema_graph, ensure_ascii=False, indent=2)

# ---------- 目录（H2 锚点）----------
toc_items = []
for idx, ln in enumerate([l for l in body_lines if l.startswith('## ')], 1):
    toc_items.append(f'<a href="#sec-{idx}">{inline(ln[3:])}</a>')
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
.figure-note { background: var(--bg-light); border: 1px dashed var(--border); padding: 12px 16px; border-radius: 8px; font-size: .88rem; color: var(--text-body); }
.check-item { list-style: none; margin-left: -18px; }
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
  <meta name="keywords" content="脚轮,万向轮,定向轮,脚轮刹车,边刹,全刹,中控刹,万向轮和定向轮的区别,脚轮转向,刹车脚轮">
  <link rel="canonical" href="{URL}">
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
      <span>&#128269; 转向与制动专论</span>
    </div>
    <div class="breadcrumb"><a href="../index.html">首页</a><span>/</span><a href="../news.html">新闻资讯</a><span>/</span>万向轮与定向轮指南</div>
  </section>

  <div class="article-content">
    {kw_block}
    {toc}
    {content}
    <div class="article-footer-cta">
      <h3>需要把工况参数变成具体型号？</h3>
      <p>把承重、地面、安装位和制动要求发给我们，工程师帮你核对选型</p>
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
    print('  Q:', q[:34], '| 答案字数:', len(a))
