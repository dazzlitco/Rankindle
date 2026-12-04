"""Build the keyword map, content briefs and editorial calendar from articles.py + the keyword CSV,
and sync titles/keywords into the MDX frontmatter.  Run from the repo root:  python3 tools/editorial/build_editorial.py
"""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from articles import ARTICLES, TOOL_KEYWORDS
from datetime import date

ROOT = os.getcwd()
KW = {r['keyword']: r for r in csv.DictReader(open(f'{ROOT}/docs/keyword-research/keywords-2026-12.csv'))}
HUB = {'local-seo': ('Local SEO', '/local-seo/'), 'ai-search': ('AI Search', '/ai-search/'), 'industries': ('SEO by Industry', '/industries/'),
       'seo': ('SEO Basics', '/seo/'), 'tools-reviews': ('SEO Tools', '/tools/reviews/'), 'seo-business': ('SEO Business', '/seo-business/')}
TOOLS = {'review-link-generator': 'Review Link Generator', 'schema-generator': 'Local Schema Generator', 'page-speed-checker': 'Page Speed Checker',
         'robots-llms-generator': 'robots.txt & llms.txt Generator', 'serp-snippet-preview': 'SERP Snippet Preview'}
TITLES = {a['slug']: a['title'] for a in ARTICLES}

def cat_of(slug):
    s = open(f'{ROOT}/src/content/posts/{slug}.mdx').read()
    return re.search(r'^category:\s*(\S+)', s, re.M).group(1)

def kwrow(k):
    r = KW.get(k)
    if not r: return f'| {k} | n/a | n/a | n/a | n/a | n/a |'
    f = lambda v, d: f"{v} / {d}" if v not in ('<10', '') else '<10'
    return f"| {k} | {f(r['vol_us'], r['kd_us'])} | {f(r['vol_uk'], r['kd_uk'])} | {f(r['vol_ca'], r['kd_ca'])} | {f(r['vol_au'], r['kd_au'])} | {r['vol_total_4']} |"

def fmt_date(s):
    d = date.fromisoformat(s); return d.strftime('%a %b %-d, %Y')

os.makedirs(f'{ROOT}/docs/briefs', exist_ok=True)
order = sorted(ARTICLES, key=lambda a: a['publish'])

# ---------- briefs ----------
for i, a in enumerate(order, 1):
    cat = cat_of(a['slug']); hub_name, hub_url = HUB[cat]
    links = '\n'.join(f"- [{TITLES.get(l.strip('/'), l)}]({l})" for l in a['links'])
    brief = f"""# Brief {i:02d}: {a['title']}

| | |
| --- | --- |
| **URL** | `/{a['slug']}/` (file: `src/content/posts/{a['slug']}.mdx`) |
| **Planned publish** | {fmt_date(a['publish'])} |
| **Type / length** | {a['type']} · {a['words']} words |
| **Category hub** | [{hub_name}]({hub_url}) |
| **Primary keyword** | **{a['primary']}** |
| **Secondary keywords** | {', '.join(a['secondary'])} |
| **Author / reviewer** | Anjam Javed |

## Keyword data (Semrush, Dec 2026, volume / KD %)

| Keyword | US | UK | Canada | Australia | Total (4) |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(kwrow(k) for k in [a['primary'], *a['secondary']])}

## Who it's for

{a['intent']}

## Our angle

{a['angle']}

## Outline (H2s)

{chr(10).join(f"{n}. {h}" for n, h in enumerate(a['outline'], 1))}

Use `<ChapterHeader>` for each H2 in pillars and playbooks; plain H2s are fine for shorter guides.

## Proof we must include (the part AI can't copy)

{a['proof']}

## FAQ (answer each in 2 to 3 sentences; these become FAQ schema)

{chr(10).join(f"- {q}" for q in a['faqs'])}

## Internal links

- Hub: [{hub_name}]({hub_url})
{links}
- Tool: [{TOOLS[a['tool']]}](/tools/{a['tool']}/) (set `relatedTool: {a['tool']}`)

## On-page checklist

- [ ] Primary keyword in the title, H1, first 100 words, URL and meta description
- [ ] `seoTitle` ≤ 60 characters, `description` ≤ 155 characters
- [ ] 3 to 5 key takeaways in frontmatter
- [ ] At least one real screenshot, data point or example (see "Proof")
- [ ] Every image has descriptive alt text
- [ ] Before you write: check the current top 10 results for the primary keyword and note what they all cover and what they miss
- [ ] Affiliate disclosure on (`affiliate: true`) if the post has affiliate links
- [ ] Reviewed by Anjam, then set `draft: false`
"""
    open(f"{ROOT}/docs/briefs/{i:02d}-{a['slug']}.md", 'w').write(brief)

# ---------- keyword map ----------
km = ["# Keyword Map: 20 Launch Articles", "",
      "Source: Semrush Keyword Overview (bulk), US, UK, Canada and Australia databases, pulled 2026-12-03. Full data: [keywords-2026-12.csv](keywords-2026-12.csv). KD = keyword difficulty (0 to 100).", "",
      "| # | Article | Primary keyword | US vol / KD | UK vol / KD | Total vol (4 countries) | Secondary |", "| --- | --- | --- | --- | --- | --- | --- |"]
for i, a in enumerate(order, 1):
    r = KW.get(a['primary'], {})
    km.append(f"| {i} | [{a['title']}](../briefs/{i:02d}-{a['slug']}.md) | **{a['primary']}** | {r.get('vol_us','n/a')} / {r.get('kd_us','n/a')} | {r.get('vol_uk','n/a')} / {r.get('kd_uk','n/a')} | {r.get('vol_total_4','n/a')} | {', '.join(a['secondary'])} |")
km += ["", "## Keywords assigned to tool pages", "", "| Keyword | Page |", "| --- | --- |"]
for k, url, name in TOOL_KEYWORDS:
    km.append(f"| {k} | [{name}]({url}) |")
km += ["", "## Keywords we're not targeting directly yet", "",
       "- **local seo** (US KD 94) and **ai seo** (US KD 72): too hard for a new site. We target the small-business versions first and add these as secondary keywords on the pillars.",
       "- **google ai overviews** (US KD 87) and **citation sites** (US KD 78): kept as secondary keywords only.", ""]
open(f'{ROOT}/docs/keyword-research/KEYWORD_MAP.md', 'w').write('\n'.join(km))

# ---------- calendar ----------
cal = ["# Editorial Calendar: Launch (Dec 2026 to Feb 2027)", "",
       "Cadence: Monday, Wednesday and Friday, lighter over the holidays. Workflow per article: brief → draft → add proof (screenshots, data) → Anjam review (about 30 min) → publish (`draft: false`) → share (LinkedIn, newsletter).", "",
       "| # | Publish | Article | Primary keyword | Type | Brief | Status |", "| --- | --- | --- | --- | --- | --- | --- |"]
rows = []
for i, a in enumerate(order, 1):
    status = 'Draft on site (needs proof + review)' if a['slug'] == 'get-recommended-by-chatgpt' else 'Brief ready'
    cal.append(f"| {i} | {fmt_date(a['publish'])} | {a['title']} | {a['primary']} | {a['type']} | [brief](briefs/{i:02d}-{a['slug']}.md) | {status} |")
    rows.append([i, a['publish'], a['title'], f"/{a['slug']}/", a['primary'], a['type'], a['words'], 'Writer: TBD', 'Reviewer: Anjam Javed', status])
cal += ["", "Status values: Brief ready → Drafting → Needs proof → In review → Published.", ""]
open(f'{ROOT}/docs/EDITORIAL_CALENDAR.md', 'w').write('\n'.join(cal))
with open(f'{ROOT}/docs/editorial-calendar.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'publish', 'title', 'url', 'primary_keyword', 'type', 'words', 'writer', 'reviewer', 'status']); w.writerows(rows)

# ---------- sync MDX frontmatter ----------
for a in ARTICLES:
    p = f"{ROOT}/src/content/posts/{a['slug']}.mdx"
    s = open(p).read()
    fm_end = s.index('\n---', 3)
    fm, body = s[:fm_end], s[fm_end:]
    esc = a['title'].replace('"', '\\"')
    fm = re.sub(r'^title: .*$', f'title: "{esc}"', fm, count=1, flags=re.M)
    seo = a.get('seoTitle') or (a['title'] if len(a['title']) <= 60 else re.split(r':', a['title'])[0])
    fm = re.sub(r'^seoTitle: .*$', f'seoTitle: "{seo}"', fm, count=1, flags=re.M)
    fm = re.sub(r'^(primaryKeyword|secondaryKeywords): .*\n?', '', fm, flags=re.M)
    fm = fm.rstrip('\n') + f'\nprimaryKeyword: "{a["primary"]}"\nsecondaryKeywords: [{", ".join(chr(34)+k+chr(34) for k in a["secondary"])}]'
    fm = re.sub(r'^relatedTool: .*$', f'relatedTool: {a["tool"]}', fm, count=1, flags=re.M)
    open(p, 'w').write(fm + body)
print('briefs:', len(order))
