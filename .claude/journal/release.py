#!/usr/bin/env python3
"""Release one journal entry.

    python3 .claude/journal/release.py                 # first `ready` work that has a draft
    python3 .claude/journal/release.py <slug>          # that work
    python3 .claude/journal/release.py <slug> 2027-01-04

Moves .claude/journal/drafts/<slug>.html to journal/<slug>.html with its date
filled in, lists it at the top of journal/index.html, links the previous
newest entry forward to it, adds it to sitemap.xml and llms.txt, and marks it
published in works.json. Run from the repository root. Prints NOTHING-READY
and changes nothing when no work is both `ready` and drafted.
"""
import datetime, html, json, os, re, sys

J = '.claude/journal/'
args = sys.argv[1:]
works = json.load(open(J + 'works.json'))
by = {w['slug']: w for w in works}

if args:
    slug = args[0]
    if slug not in by: sys.exit('no such work: ' + slug)
else:
    slug = next((w['slug'] for w in works if w['status'] == 'ready'
                 and os.path.exists(f"{J}drafts/{w['slug']}.html")), None)
    if not slug:
        print('NOTHING-READY'); sys.exit(0)
w = by[slug]
if w['status'] == 'published': sys.exit(slug + ' is already published')
if not w.get('note'): sys.exit(slug + ' has no note from the artist; nothing is released without one')
draft = f'{J}drafts/{slug}.html'
if not os.path.exists(draft): sys.exit('no draft at ' + draft)

date = args[1] if len(args) > 1 else datetime.date.today().isoformat()
d = datetime.date.fromisoformat(date)
human = f"{d.strftime('%B')} {d.day}, {d.year}"

page = open(draft).read()
grab = lambda pat: re.search(pat, page, re.S).group(1)
title = html.unescape(grab(r'<h1>(.*?)</h1>'))
deck = grab(r'<p class="deck">(.*?)</p>')
src, wd, ht, alt = re.search(r'<figure class="plate.*?<img src="/(.*?)" width="(\d+)" height="(\d+)".*?alt="(.*?)"', page, re.S).groups()
desc = grab(r'<meta name="description" content="(.*?)">')

prev = max((x for x in works if x['status'] == 'published'), key=lambda x: x.get('seq', 0), default=None)
pager = f'<a class="prev" href="/journal/{prev["slug"]}.html">← {html.escape(prev["title"])}</a>' if prev else ''
page = page.replace('{{DATE}}', date).replace('{{DATE_HUMAN}}', human).replace('{{PAGER_PREV}}', pager)
if '{{' in page: sys.exit('unfilled {{…}} left in the draft')
open(f'journal/{slug}.html', 'w').write(page)
os.remove(draft)

if prev:  # the entry that was newest now points forward to this one
    p = f'journal/{prev["slug"]}.html'; s = open(p).read()
    s = s.replace('<a class="next" href="/journal/">All entries →</a>',
                  f'<a class="next" href="/journal/{slug}.html">{html.escape(title)} →</a>')
    open(p, 'w').write(s)

s = open('journal/index.html').read()
li = f'''      <li><a href="/journal/{slug}.html">
        <div class="thumb"><img src="/{src}" width="{wd}" height="{ht}" loading="lazy" decoding="async" alt="{alt}"></div>
        <h2>{html.escape(title)}</h2>
        <p class="deck">{deck}</p>
        <time datetime="{date}">{human}</time>
      </a></li>
'''
s = s.replace('<ul class="entries" id="entries">\n', '<ul class="entries" id="entries">\n' + li, 1)
s = re.sub(r'\n\s*<p class="empty" id="empty">.*?</p>', '', s)
s = re.sub(r'\n\s*<!-- FIRST RELEASE:.*?-->\n\s*<meta name="robots" content="noindex">', '', s, flags=re.S)
open('journal/index.html', 'w').write(s)

s = open('sitemap.xml').read()
entry = lambda loc, pri: f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{date}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>\n'
if 'https://jfeelgood.com/journal/</loc>' in s:
    s = re.sub(r'(<loc>https://jfeelgood.com/journal/</loc>\s*<lastmod>)[^<]*', r'\g<1>' + date, s)
else:
    s = s.replace('</urlset>', entry('https://jfeelgood.com/journal/', '0.8') + '</urlset>')
s = s.replace('</urlset>', entry(f'https://jfeelgood.com/journal/{slug}.html', '0.7') + '</urlset>')
open('sitemap.xml', 'w').write(s)

s = open('llms.txt').read()
line = f'- [{title}](https://jfeelgood.com/journal/{slug}.html): {html.unescape(desc)}\n'
head = '## Journal\n\nOne essay per painting, written by JFeelgood in the first person: what is on the canvas, what he was carrying when he made it, and the questions it leaves open. Index: [jfeelgood.com/journal/](https://jfeelgood.com/journal/). Newest first.\n\n'
if '## Journal\n' in s:
    a, b = s.split(head.split('\n\n')[0] + '\n\n', 1); para, rest = b.split('\n\n', 1)
    s = a + '## Journal\n\n' + para + '\n\n' + line + rest
else:
    s = s.replace('## About the Artist', head + line + '\n## About the Artist', 1)
open('llms.txt', 'w').write(s)

w['status'] = 'published'; w['published'] = date; w['seq'] = (prev.get('seq', 0) if prev else 0) + 1
open(J + 'works.json', 'w').write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in works) + '\n]\n')
left = sum(1 for x in works if x['status'] == 'ready')
print(f'RELEASED {slug} ({title}) dated {date}; {left} more ready')
