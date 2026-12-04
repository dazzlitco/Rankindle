# Rankindle article prompt

Paste the prompt below to research and draft any Rankindle article (with Claude or another AI). Replace the values in [brackets].

```text
You are writing a Rankindle article: an SEO + AI-search blog for small businesses, freelancers and small agencies, inspired by backlinko.com. Author: Anjam Javed (founder of Dazzlit). Global English audience (US, UK, Canada, Australia), US spelling.

ARTICLE
- Title: [title]
- Slug: [slug]
- Primary keyword: [primary keyword]
- Type: [playbook | how-to | pillar | comparison | review | data | explainer]
- Planned publish date: [YYYY-MM-DD]
- Related free tool: [tool slug]
- Internal links to include: [list of Rankindle URLs]

STEP 1 – KEYWORD RESEARCH (Semrush, read-only; never change account settings)
1. Keyword Magic Tool (US database) for the primary keyword. Record total keywords, total volume, average KD. Pick the primary keyword plus 5–8 secondary keywords. Launch phase (Anjam, Dec 2026): primary keyword KD 25 or lower (check it in Keyword Overview, not in a competitor ranking report); secondary keywords preferably KD 25 or lower too. Prefer informational or commercial intent. Skip agency-intent terms ("[x] seo agency/company/services").
2. Keyword Magic with the Questions filter. Record the top 10–20 questions with volume and KD. These become H2/H3 sections and FAQs.
3. Bulk Keyword Overview for 20–25 CUSTOMER searches in the niche: "[service] near me", "[service]", "[service] cost", urgent and question searches. Record US volume, KD and CPC. This becomes the data table in the article.
4. Optional: the same primary keyword in the UK, CA and AU databases.

STEP 2 – CURRENT TOP 10 (web search)
Search the primary keyword and its main variant (e.g. "law firm seo" and "seo for lawyers"). List the top 10 ranking pages. Note which are guides and which are agency sales pages. Record the topics most of them cover; that's the minimum topic list.

STEP 3 – COMPETITOR PAGES (Semrush Organic Research, URL mode, US)
1. For at least 2 (ideally 3) top-ranking guides: record every keyword the page ranks for, with position, volume and KD.
2. Find keywords that 2 or more competitors rank for that we don't target (e.g. "seo tools for contractors", "dentist keywords"). Add a section or heading for each that fits.
3. If a page has no data (too new), use the next established guide.

STEP 4 – COMPETITOR LENGTH AND OUTLINE (fetch each page)
For at least 2–3 top guides, record the measured body word count (excluding nav, footer, CTAs and expert-quote padding) and the full H2/H3 outline. Then make a gap list: every topic they cover that we don't.
Word-count target: at or above the longest practical competitor guide. Typically 3,500–5,000 words for playbooks and 3,000–4,000 for how-tos.

STEP 5 – ANGLE
Pick 1–2 things the top 10 skip and make them a full section. Examples used so far:
- emergency-search focus (plumbers);
- project pages as the ranking engine (contractors);
- healthcare review and privacy rules by country (dentists);
- legal advertising rules: ABA Rule 7.1/7.2 and SRA Transparency Rules (lawyers);
- AI crawler access: OAI-SearchBot and Cloudflare (ChatGPT).

STEP 6 – STRUCTURE (playbook template; adapt for other types)
- Intro (4–6 short paragraphs): a real search with its volume, the stakes, what the reader will learn, "Let's dive in" tone. One hero-style Figure.
- Chapter 1: What is [topic]? Where you can show up (LSAs / map pack / organic / directories). Why it's worth it, using CPC data.
- Chapter 2: What customers search for. Semrush data table (search | US volume | KD | CPC) plus a source line, 3 numbered insights, "find the searches in your area" steps, competitor research, related words (semantics), keyword-to-page mapping table.
- Chapter 3: Google Business Profile: categories, service areas, every field (no keyword-stuffed names), services, photos, posts/Q&A, LSAs.
- Chapter 4: Pages that rank: one page per service/treatment/practice area, what goes on each page (numbered list), supporting pages, town/location pages done properly, internal linking, technical basics and a quarterly audit, helpful content.
- Chapter 5: Reviews and trust, plus any industry rules (privacy, advertising).
- Chapter 6: Directories (country table: US / UK / Canada / Australia) and local links (real relationships, link reclamation, guest articles, link log, what to avoid).
- Chapter 7: Show up in AI search (ChatGPT, Gemini, AI Overviews), and check robots.txt.
- Chapter 8: Your first 30 days (Week 1–4 checklists, then monthly and quarterly routine).
- How to measure [topic] (5–6 KPIs ending in booked jobs/revenue by source) + Figure.
- Common [topic] mistakes (6–8 bullets).
- Chapter 9: DIY or hire an agency: when each fits, cost factors, questions to ask.
- The bottom line: a 5–7 point numbered recap, then [PLACEHOLDER: CTA].

STEP 7 – ON-PAGE OPTIMIZATION
- Frontmatter: title; seoTitle (≤ 65 characters, may add the year); description (≤ 160 characters, includes the primary keyword); promise; category; type; stage; author: anjam-javed; published; heroAlt; 6 takeaways; 6 FAQs (from the Semrush questions); affiliate; leadMagnet; relatedTool; featured; draft: true; primaryKeyword; secondaryKeywords.
- Primary keyword in the title, the H1, the first 100 words, at least one H2, and the URL slug.
- Secondary keywords and question keywords as H2/H3 headings where they read naturally.
- Semantics: use the words customers use (symptoms, treatments, parts, brands, case types) instead of repeating one keyword. Never keyword-stuff.
- Write for AI extraction: question-style headings, a 1–2 sentence direct answer first, short paragraphs, lists and tables, specific numbers, full names instead of "we" and "here".
- Internal links: 4–6 "Further reading" callouts to related Rankindle guides, plus links to free tools in context (page speed checker, SERP snippet preview, schema generator, review link generator, robots/llms generator).
- Affiliate: one "tooltip" callout with a Semrush link (/go/semrush/, rel="sponsored nofollow") where a tool genuinely helps.
- One LeadMagnet block (template or checklist) in the middle of the article.

STEP 8 – IMAGES (placeholders only; Anjam supplies the real images)
Use 5–9 <Figure /> placeholders, roughly one per chapter, each with:
  placeholder = exactly what the screenshot or photo should show
  file        = descriptive-kebab-case.webp (e.g. plumber-gbp-categories.webp)
  alt         = a plain description that includes a relevant keyword
  keywords    = 2–3 image search/SEO keywords, comma separated
  caption     = a one-line takeaway
Typical set: Google results for the main search (labeled), GBP categories, Business Profile search terms, a page wireframe, real job/before-after photos, a review request or reply example, an AI answer, a monthly report.

STEP 9 – ACCURACY AND COMPLIANCE
- Never invent stats, results, testimonials or quotes. Semrush numbers are labeled "Source: Semrush, US database, [month year]".
- Real client results go in <Callout variant="example">[PLACEHOLDER: …]</Callout>.
- Any fact taken from a secondary source, or any rule that varies by country, gets <Callout variant="note">[VERIFY before publishing: …]</Callout> naming the original source to link.
- Legal, health and financial topics: add "This isn't legal advice" style notes, and recommend a professional review before publishing.
- Quote competitors sparingly (under 15 words); paraphrase everything else.
- Check that every platform feature you recommend still exists (e.g. Google Business Profile chat and call history ended July 31, 2024; GBP Q&A was replaced by the AI "Ask" feature in Maps in 2025). Prefer official sources such as Google's help center and its GBP Best Practices Playbook.

STEP 10 – STYLE (docs/BRAND_VOICE.md)
Backlinko-style: short sentences and paragraphs, second person, bold key numbers, plain English, no jargon without a definition, no filler, no hype. Use the MDX components: ChapterHeader, Callout (protip / note / example / further / tooltip), Figure, LeadMagnet, plus markdown tables, lists and blockquotes for templates.

STEP 11 – DELIVER
- Save research to docs/research/NN-slug.md: keywords table, questions, customer searches, top 10, competitor keywords, measured competitor lengths, gaps, fact sources, [VERIFY] list.
- Update tools/editorial/articles.py (secondary keywords, word target).
- Keep draft: true. Build, run QA (0 broken links, 0 accessibility issues), republish the preview, update STATUS.md and the Record Register, and push to GitHub.
- Report to Anjam: measured word counts against competitors, keyword choices, angle, the image list (file names), placeholders and [VERIFY] items.
- Publish (draft: false) ONLY after Anjam approves.
```
