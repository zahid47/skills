---
name: marclou-viral-landing
description: Use when creating a new landing page or improving an existing one for a product, app, or SaaS — writing or auditing the headline, hero, copy, CTAs, page structure, and visual direction. Triggers include "write my landing page", "improve my landing page", "review this landing page", "my hero/headline is weak", "this page isn't converting".
---

# Marc Lou Viral Landing

Build or audit a high-converting landing page using the landing-page subset of Marc Lou's "31 Principles of a Viral Product" (newsletter.marclou.com). Source ideas: Marc Lou. This skill covers only the page-craft principles (copy, structure, visual direction) — it does **not** prescribe pricing model, product strategy, or distribution, because those depend on the product.

**Core principle:** a good agent already writes decent copy but forgets Marc's distinctive moves. This skill forces those moves via a fixed output shape so none get skipped.

## When to use

- Writing a new landing page from a product description → **Create mode**
- Improving / critiquing an existing page from a URL or pasted copy → **Audit mode**
- Use for: landing page, sales page, marketing page, hero section, headline, CTA, conversion problems.
- Don't use for: choosing a pricing model, naming the product, or planning traffic/distribution (out of scope — see bottom).

## Mode detection

| Input | Mode |
|---|---|
| Product description (no existing page) | **Create** |
| A URL | **Audit** — fetch the live page; if it can't be fetched, ask for pasted copy |
| Pasted copy/screenshot of a page | **Audit** |

## The principles (the reference)

Apply every one. Numbers are Marc's original numbering.

**1. Headline & hero**
- #20 Hero sells on its own — 80% never scroll; the first viewport must make them understand AND want it.
- #24 Sell the outcome (more money/time/status, less pain), not the feature.
- #18 Emotional headline — make them feel something (laugh, "wow", "wtf is this"), not list a feature.
- #7 A fifth grader understands it — simple words, no jargon.
- #3 Numbers, not adjectives — "Save 4 hours/week" beats "Fast".
- #17 Memorable next day — draft 5 headlines, keep the one a friend recalls 24h later.

**2. Copy quality**
- #9 Copy only you could write — if a competitor could paste it on their site, it's too generic. Write from experience/founder voice.
- #26 No weak words — cut "most/many/usually/probably". Make claims people can picture.
- #21 Empathy before selling — describe the problem better than they can, then solve it.
- #14 Talk like customers — use the exact words customers use.
- #30 Under-10-word description — one sentence anyone can repeat.

**3. Calls to action**
- #22 One CTA — one next step, repeated down the page. Every extra button creates hesitation.
- #28 Specific CTA — "Analyze My Website" not "Get Started". Say what happens next.

**4. Structure & flow**
- #6 One idea per screen — each section says one thing.
- #10 Show the product before explaining it — demo/visual over paragraphs.
- #25 Let them try before buying — put an interactive demo (dummy or real data) on the page, not behind signup.
- #29 Social proof — testimonials present (collect before launch).
- #4 Shareable footer — 97% won't buy but might share; end strong.
- #16 Pricing in the header nav — visitors look there to understand the product.

**5. Visual & brand direction** (directives, not code — hand off to build)
- #2 Three colors — black text, white background, ONE accent color reserved for the CTA.
- #5 OG image like a YouTube thumbnail — it's seen more than the site; design it to earn the click.
- #15 Founder visible — a founder face or screen recording beats a corporate promo.

## Output — Create mode

Produce this exact structure. Every slot is REQUIRED; never drop the Design directives.

```
1. ONE-LINER (<10 words):
2. HEADLINE: <chosen> + 4 alternates (note: pick the one recalled next day)
   SUBHEAD:
3. HERO: what it shows (product/demo first) | single CTA text
4. SECTION ORDER (one idea each): empathy/problem → demo (try-before-buy) → proof → ... → shareable footer
   (for each section: one-line purpose + key copy)
5. CTA: one, specific, says-what-happens-next (used at every scroll depth)
6. DESIGN DIRECTIVES:
   - Palette: black / white / <one accent for CTA>
   - OG image concept (thumbnail-style):
   - Founder-visible element (face or screen recording):
   - Pricing link in header: yes
   - Interactive demo element:
```

Then offer handoff: `frontend-design` to build the page, `image` skill to generate the OG image.

## Output — Audit mode

Mark every principle ✓ or ✗; for each ✗ give the specific problem (quote the page) and a concrete rewrite. Order findings by impact — **hero/headline first**. To avoid miscounting, end EACH bucket with its subtotal `passes/size`, then make `Score` the sum of the five subtotals (total = 22). Finish with the **top 3 fixes**.

Bucket sizes are fixed: Hero & headline = 6, Copy = 5, CTA = 2, Structure = 6, Visual = 3.

```
HERO & HEADLINE (6)
  ✗ #20  <problem, quoted>  →  <rewrite>
  ✓ #3   <what's working>
  ...
  → Hero: 4/6
COPY (5)        → Copy: 3/5
CTA (2)         → CTA: 1/2
STRUCTURE (6)   → Structure: 2/6
VISUAL (3)      → Visual: 0/3
Score: 10/22   (4 + 3 + 1 + 2 + 0)
Top 3 fixes: 1) ... 2) ... 3) ...
```

## Common mistakes

- Dropping the **Design directives** block (agents forget visual principles — they're the #1 baseline gap).
- Writing a feature headline instead of an outcome/emotion headline.
- More than one CTA, or a vague CTA ("Get Started").
- A trial instead of an on-page interactive demo for #25.
- Letting hedge words ("probably", "usually") survive #26.

## Out of scope (product-dependent — mention, don't prescribe)

Pricing model (#1 free plan, #12 tiers, #27 subscription, #31 charge more), product strategy (#11 do one thing, #13 ride a wave, #19 novelty), validation (#8 hard paywall), naming (#23). Note these exist if relevant, but defer the decision to the founder.
