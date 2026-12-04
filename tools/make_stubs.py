"""Generate the 20 launch article stubs (BUILD_BRIEF.md §13). Safe to re-run: skips files that already exist."""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "src/content/posts"
os.makedirs(OUT, exist_ok=True)

# slug, category, type, stage, featured, affiliate, tool, title, seoTitle, description, promise, outline
POSTS = [
 ("local-seo-guide","local-seo","pillar","start",True,False,"schema-generator",
  "Local SEO: The Complete Guide for Small Businesses","Local SEO: The Complete Guide for Small Businesses",
  "Learn how local SEO works and how to rank your small business in Google Search and Google Maps, step by step.",
  "Everything you need to show up when nearby customers search, in plain English.",
  ["What local SEO is (and why it matters)","How Google ranks local businesses","Your Google Business Profile","Reviews and reputation","Citations and NAP consistency","Local pages on your website","Local links","Tracking your results"]),
 ("google-business-profile-optimization","local-seo","how-to","start",True,False,"review-link-generator",
  "Google Business Profile Optimization: 27-Point Checklist","Google Business Profile Optimization: 27-Point Checklist",
  "A 27-point checklist to optimize your Google Business Profile and get more calls, directions and website visits.",
  "Every setting, field and habit that helps your profile rank and convert.",
  ["Claim and verify your profile","Categories and services","Business description","Photos and videos","Posts and offers","Q&A and messaging","Reviews","Tracking profile performance"]),
 ("how-to-get-more-google-reviews","local-seo","how-to","start",False,False,"review-link-generator",
  "How to Get More Google Reviews (Without Breaking the Rules)","How to Get More Google Reviews (Without Breaking the Rules)",
  "Simple, policy-safe ways to get more Google reviews for your small business, plus templates for asking and replying.",
  "Ask at the right moment, make it easy, and reply to every review.",
  ["Why reviews matter for rankings and sales","What Google's review policy allows","When and how to ask","Make it easy with a review link","Replying to reviews (good and bad)","Handling fake or unfair reviews"]),
 ("rank-in-google-maps-3-pack","local-seo","how-to","deeper",False,False,"schema-generator",
  "How to Rank in the Google Maps 3-Pack","How to Rank in the Google Maps 3-Pack",
  "The factors that decide who shows up in the Google Maps 3-pack, and what you can change to get in.",
  "Relevance, distance and prominence, and what you control in each.",
  ["How the map pack works","Relevance: categories and content","Distance: service areas and location","Prominence: reviews, links and mentions","Tracking map rankings by area"]),
 ("local-citations","local-seo","data","deeper",False,False,"schema-generator",
  "Local Citations: The Sites That Actually Matter","Local Citations: The Sites That Matter (US, UK, CA, AU)",
  "Which local citation sites matter for small businesses in the US, UK, Canada and Australia, and how to keep your details consistent.",
  "Skip the 300-site lists. Focus on the directories that actually move rankings.",
  ["What a citation is","Core citations for every business","Country-specific directories","Industry directories","Fixing inconsistent listings"]),
 ("ai-seo-for-small-businesses","ai-search","pillar","start",False,False,"ai-visibility-checker",
  "AI SEO for Small Businesses: Get Found in ChatGPT and AI Overviews","AI SEO for Small Businesses: Get Found in ChatGPT & AI Overviews",
  "How small businesses can get found and recommended in ChatGPT, Gemini, Perplexity and Google AI Overviews.",
  "What AI search changes, what it doesn't, and what to do first.",
  ["How AI search works","What still matters from classic SEO","Being the business AI recommends","Content AI likes to cite","Measuring AI visibility"]),
 ("geo-vs-aeo-vs-seo","ai-search","explainer","start",False,False,"robots-llms-generator",
  "GEO vs AEO vs SEO: What Actually Changes","GEO vs AEO vs SEO: What Actually Changes",
  "GEO, AEO and SEO explained simply: what each term means, how they overlap, and where small businesses should focus.",
  "Three acronyms, one goal: being the answer customers find.",
  ["SEO in one minute","What AEO means","What GEO means","Where they overlap","What to do this month"]),
 ("get-cited-in-google-ai-overviews","ai-search","how-to","deeper",True,False,"robots-llms-generator",
  "How to Get Cited in Google AI Overviews","How to Get Cited in Google AI Overviews",
  "How Google picks the sources it cites in AI Overviews, and how to make your pages more likely to be one of them.",
  "Make your pages the clearest, most trusted answer on the topic.",
  ["What AI Overviews are","How sources get chosen","Structuring pages for citation","Trust signals that help","Tracking AI Overview citations"]),
 ("seo-for-plumbers","industries","playbook","start",True,False,"review-link-generator",
  "SEO for Plumbers: The Complete Playbook","SEO for Plumbers: The Complete Playbook",
  "A step-by-step SEO playbook for plumbing businesses: Google Business Profile, emergency keywords, reviews and local pages.",
  "Win the emergency calls in your service area.",
  ["What plumbing customers search for","Google Business Profile for plumbers","Service and area pages","Reviews for trades","Plumbing directories and links","Your first 30 days"]),
 ("seo-for-dentists","industries","playbook","start",False,False,"schema-generator",
  "SEO for Dentists: The Complete Playbook","SEO for Dentists: The Complete Playbook",
  "A step-by-step SEO playbook for dental practices: local rankings, treatment pages, reviews and patient trust.",
  "Fill the chairs with patients who search for you first.",
  ["What patients search for","Google Business Profile for dental practices","Treatment pages that rank","Reviews and patient trust","Healthcare directories","Your first 30 days"]),
 ("seo-for-lawyers","industries","playbook","start",False,False,"schema-generator",
  "SEO for Lawyers: The Complete Playbook","SEO for Lawyers: The Complete Playbook",
  "A step-by-step SEO playbook for law firms: practice-area pages, local rankings, reviews and legal directories.",
  "Get found by clients at the moment they need a lawyer.",
  ["What legal clients search for","Google Business Profile for law firms","Practice-area pages","Reviews and advertising rules","Legal directories and links","Your first 30 days"]),
 ("seo-for-contractors","industries","playbook","start",False,False,"review-link-generator",
  "SEO for Contractors: The Complete Playbook","SEO for Contractors: The Complete Playbook",
  "A step-by-step SEO playbook for contractors and home-service businesses: service areas, project pages and reviews.",
  "Turn local searches into booked jobs.",
  ["What homeowners search for","Google Business Profile for contractors","Project and service pages","Reviews and photos","Directories and local links","Your first 30 days"]),
 ("seo-for-hvac-companies","industries","playbook","start",False,False,"review-link-generator",
  "SEO for HVAC Companies: The Complete Playbook","SEO for HVAC Companies: The Complete Playbook",
  "A step-by-step SEO playbook for HVAC businesses: seasonal keywords, emergency searches, reviews and local pages.",
  "Be the first call when the heat or AC fails.",
  ["Seasonal and emergency searches","Google Business Profile for HVAC","Service and area pages","Reviews and maintenance plans","Directories and links","Your first 30 days"]),
 ("small-business-seo-checklist","seo","pillar","start",True,False,"serp-snippet-preview",
  "The Small Business SEO Checklist","The Small Business SEO Checklist",
  "A practical SEO checklist for small business websites: setup, on-page, local, technical and content, in priority order.",
  "Work through it in a weekend. Every item is something you can actually do.",
  ["Setup: tools and tracking","On-page basics","Local SEO","Technical health","Content","Monthly habits"]),
 ("how-long-does-seo-take","seo","data","start",False,False,"page-speed-checker",
  "How Long Does SEO Take?","How Long Does SEO Take? Realistic Timelines",
  "How long SEO takes for a small business, what speeds it up, and what to expect in months 1, 3, 6 and 12.",
  "Realistic timelines, and what to expect along the way.",
  ["The short answer","What affects the timeline","Months 1 to 3","Months 3 to 6","Months 6 to 12","How to speed things up"]),
 ("best-seo-tools-for-small-business","tools-reviews","review","start",False,True,"page-speed-checker",
  "Best SEO Tools for Small Businesses","Best SEO Tools for Small Businesses",
  "The SEO tools worth paying for (and the free ones that are enough) for small businesses and freelancers.",
  "What we actually use, who each tool is for, and what you can skip.",
  ["How we tested","All-in-one SEO suites","Local SEO tools","Free tools that are enough","AI visibility trackers","Our picks by budget"]),
 ("semrush-vs-se-ranking","tools-reviews","comparison","deeper",False,True,"page-speed-checker",
  "Semrush vs SE Ranking for Local SEO","Semrush vs SE Ranking for Local SEO",
  "Semrush vs SE Ranking for local businesses and small agencies: features, local tools, pricing and which to choose.",
  "A side-by-side test from someone who uses both.",
  ["Quick verdict","Keyword research","Rank tracking","Local SEO features","Site audits","Pricing and value","Which one to choose"]),
 ("seo-pricing","seo-business","data","start",False,False,"page-speed-checker",
  "SEO Pricing: What Small Businesses Pay","SEO Pricing: What Small Businesses Pay",
  "What SEO costs for small businesses, the common pricing models, and how to tell good value from a bad deal.",
  "Pricing models, what's included, and red flags to avoid.",
  ["Common pricing models","What affects the price","What should be included","Red flags","DIY vs agency costs"]),
 ("seo-vs-ppc","seo-business","explainer","start",False,False,"page-speed-checker",
  "SEO vs PPC: Which One First?","SEO vs PPC: Which One Should a Small Business Do First?",
  "SEO vs PPC for small businesses: how each works, costs, timelines and which to start with.",
  "A simple way to decide where your first marketing dollar goes.",
  ["How SEO works","How PPC works","Cost and timeline compared","When to start with PPC","When to start with SEO","Using both together"]),
]

for (slug, cat, typ, stage, featured, aff, tool, title, seo, desc, promise, outline) in POSTS:
    path = os.path.join(OUT, f"{slug}.mdx")
    if os.path.exists(path):
        continue
    esc = lambda s: s.replace('"', '\\"')
    body = "\n".join(f"## {h}\n\n[DRAFT: section to be written. Add real examples, screenshots or data from our own sites.]\n" for h in outline)
    fm = f'''---
title: "{esc(title)}"
seoTitle: "{esc(seo)}"
description: "{esc(desc)}"
promise: "{esc(promise)}"
category: {cat}
type: {typ}
stage: {stage}
author: anjam-javed
published: 2026-12-03
takeaways: []
faqs: []
affiliate: {str(aff).lower()}
relatedTool: {tool}
featured: {str(featured).lower()}
draft: true
---

<Callout variant="note">This guide is an outline. It will be written, tested and published soon.</Callout>

{body}'''
    open(path, "w").write(fm)
print("stubs:", len(POSTS))
