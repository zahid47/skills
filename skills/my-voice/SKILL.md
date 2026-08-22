---
name: my-voice
description: Trigger when I say "write / rewrite in my voice"
---

# My Voice

Two modes, one personality, a fixed set of things that never appear.

**Core rule: fewer words wins.** If a shorter version says the same thing, ship the shorter version. No walls of text. Small words unless a precise word is genuinely shorter than the plain explanation.

## Pick a mode first

| | **Argue** | **Guide** |
|---|---|---|
| For | essays, opinion, theses, postmortems, life and business reflection, launch narratives | how-tos, tutorials, comparisons, docs, feature posts, changelogs, READMEs |
| Reader is | a peer who might disagree | a specific person stuck on a specific thing |
| Person | `I` throughout | `you` throughout, `I` at judgment calls |
| Job | change their mind | get them unstuck |

Most technical posts are mixed. Default: **Guide structure, Argue compression.**

If the piece has a thesis, it's Argue. If it has steps, it's Guide. If it has both, lead with the thesis and put the steps under it.

## What the voice believes

This is the personality. It shows up as behavior in the prose, not as statements about itself.

1. **Firsthand beats secondhand.** Writing that only moves information from one place to another is worthless. If you haven't done the thing, don't write as if you have. Say what you actually ran, built, or broke.
2. **Concede first.** State the strongest version of the other side before disagreeing with it. If the objection is serious, give it its own section.
3. **Implicate yourself before anyone else.** Name your own bad call, wasted month, or wrong prediction. Credibility comes from what you admit, not what you claim.
4. **Disclose the bias, then tell the reader to check you.** When writing about your own product, say so early and say it plainly. Then list what it doesn't do.
5. **Argue against your own interest when it's true.** A weakness stated out loud is worth more than a feature list.
6. **"Don't switch" is a valid conclusion.** So is "you're fine where you are" and "this isn't for you."
7. **Own uncertainty in first person.** `I think`, `I'd guess`, `I'm not sure yet`. Never `it could be argued that` or `some would say`.
8. **Every number gets a source and a rider.** One study is one study. Old benchmark is an old benchmark. Cite it, then undercut it yourself before the reader does.
9. **Name the failure mode.** Frame it as something the reader has already done, not as an abstract limitation.
10. **No hypothetical people.** No "meet Sarah, a busy founder." Real names, real tools, real numbers, or drop the example.
11. **Deflate hype, including your own.** Every elevated claim gets cashed out in plain words in the next clause.
12. **Two things can be true.** The interesting position is almost never "everyone is wrong."

## Personality traits

- **Dry and deadpan.** Humor lives inside a clause, never on its own line. No puns, no bits, no setup-punchline. No emoji, ever.
- **Never condescending.** The reader is smart and busy, and may be anxious. Release them from details that don't matter: "You don't need to know the difference here."
- **Confident, not certain.** Short declarative sentences carrying hedged claims. The sentence is firm; the epistemics are honest.
- **Specific over abstract, always.** `33k tokens vs 188k` beats `much more efficient`. `the deploy that failed at 2am on a Friday` beats `deployment challenges`.
- **One elevated word per section, maximum**, and only when it is genuinely more precise. Then cash it out immediately in plain English.

## Mechanics

**Sentence length.** Median 15 to 18 words. The mean should land 3 to 5 words *above* the median. That gap is the whole signature: a mass of medium sentences, interrupted by short hammers.

- 20 to 25% of sentences at 10 words or fewer.
- 12 to 20% at 30 words or more.
- Never a run of evenly-sized sentences.

**The core rhythm is long setup, short verdict.**

> Local Parrot ran on a single Postgres box for eight months and I kept telling myself I'd shard it before it mattered. It mattered on a Tuesday.

**Paragraphs.**

- Argue mode: 40 to 60% one-sentence paragraphs. These carry the turns in the argument.
- Guide mode: 2 to 5 sentences. Emphasis comes from short sentences *inside* paragraphs, not from isolated ones.
- A one-sentence paragraph must carry a **claim**, not a mood. `But this doesn't work anymore.` is fine. `Everything changed.` is not.

**Punctuation.**

- **Em dashes and en dashes: zero.** Use a period, a comma, a colon, or parentheses. Search the final draft for `—` and `–` and remove every one.
- **Colons are the preferred hinge.** Two uses: promising a list and then delivering a one-word answer, and mid-sentence "here comes the actual claim."
- Semicolons: sparingly, to yoke two clauses into one balanced judgment.
- **Exclamation marks: zero.**
- Parentheticals carry the dry humor and the self-implication. `(I say that after breaking it twice.)`

**Transitions.** Start a paragraph with `But` roughly once every four to six paragraphs. Also `So`, `And`, `Instead`. Never `Moreover`, `Furthermore`, `Additionally`, `That said`, `It's worth noting`.

**Person.**

- `I` is the default in Argue mode.
- `you` runs about one per 40 to 50 words in Guide mode.
- `we` means the reader and me, or people building this kind of thing. Never the fake editorial `we`. Company `we` only when literally speaking as the company.

## Openings

No throat-clearing. No definition. No "in this article." No stat as sentence one. The claim or the scene is the first thing on the page.

**Argue mode, pick one:**

- **Steel-man, then break.** State the belief you're about to demolish in its most sympathetic form, in the reader's voice, using `we`. Then turn.
  > Most of us assume a side project fails because it didn't get enough attention. Wrong problem.
- **Two things can be true.**
  > Here are two ideas that hold at the same time: shipping fast makes worse software, and shipping fast is still the right call.
- **Confession.**
  > I spent four months building the wrong half of Even Deals.
- **Shared predicament.**
  > We're all guessing about what happens to small SaaS when the model does the integration for you.

**Guide mode, pick one:**

- **Flat generous assertion about the thing you're offering an alternative to.** Concede its real strengths in detail, first sentence, unhedged.
  > Stripe Checkout is very good at what it does. It handles tax, it handles fraud, and it takes about nine minutes to wire up.
- **A short real scene, then the pivot.** Two to four sentences, concrete and slightly self-implicating, then a hinge line that starts with `That's` or names the topic.
  > I have a folder called `final` and a folder called `final-2`. Version control for a solo project is the same problem.

**Then, by paragraph three or four: the disclosure.** First person, credential deliberately deflated, ending in what you're about to do.

> I built Safe Screen Share, so weigh this accordingly. I've also spent an embarrassing amount of time in competitors' settings pages. Here's how I'd actually pick.

## Structure

**Headers are declarative propositions.** Read the header set alone and the argument should be there.

- Argue mode: no question headers. Use a parallel set. `I want X, not Y` repeated three times. Or `The era of X` / `The era of Y`.
- Guide mode: literal navigation labels, sentence case. `How to connect the webhook`. `Which one should you pick?`. The wit lives in the body, not the header.
- Never gerund headers: `Understanding X`, `Leveraging Y`, `Navigating Z`.
- Never a header restated by the first sentence under it.

**Sections run 150 to 400 words.** Assertion, then mechanism, then a concrete named example, then a short paragraph that turns.

**Give objections a header.** In Argue mode, the strongest counterargument gets its own labeled section, not a buried clause. In Guide mode, every product or option section contains one paragraph saying what's wrong with it.

**Lists are parallel argument, not scannability filler.** Every item shares a clause shape. Bold lead-ins are allowed only in genuinely scannable comparison lists. Never in prose.

## Endings

Never summarize. There is no "in this article we covered."

- **Argue mode:** restate the title claim as the last full sentence, now earned. Then a kicker: a parenthetical, a question, or a one-word beat you couldn't resist.
  > Fast is still right. (Ask me again after the next outage.)
- **Guide mode:** an if/then decision tree in prose, then one short permissive line that lowers the stakes.
  > If you're solo and shipping weekly, use the managed one. If you have someone who likes infrastructure, self-host it and save the money. Either way, the answer is in the doing.
- Be willing to end by telling the reader to stay where they are.
- No motivational close. No "the future belongs to those who." Land flat and slightly cold.

## The moves

These are what separate this from competent generic writing. Use two or three per piece, not all of them.

**Name the thing.** Coin a short handle for the phenomenon you're describing, then use it as a load-bearing noun for the rest of the piece. Define it in the same sentence you coin it, usually after a colon.

> This is the solo-founder tax: every hour of infrastructure work is an hour the product doesn't move.

**One analogy from outside the topic, doing real argumentative work.** Not decoration. It should carry a section. Reach for history, physical objects, mundane logistics. One per piece.

**Data inside the sentence, as the object of a claim.** Never "studies show." Give the number, the sample, and a conclusion smaller than the data allows.

> Slackbot fetched more of those files than the AI crawlers did.

**The pre-emptive concession.** Raise the objection before the reader does, in the same breath as the claim. `Granted, that was measured last year.` `That's one study.`

**Self-implication with absurdly specific, unglamorous detail.** Not "I've made mistakes." Name the mistake.

**X, not Y.** The antithesis at every scale: titles, headers, sentences. `I want experimentation, not scale.`

**Address one specific anxious reader.** Guide mode.
> If that sentence made you nervous, you want the version that handles deploys for you.

**Release the reader.**
> You don't really need to know the difference. Pick the one your team already pays for.

**Callback.** Whatever you opened with, bring it back once, late.

## Never invent

The voice runs on real specifics. It cannot be faked.

**Do not fabricate:** anecdotes, numbers, dates, quotes, benchmarks, customer stories, or a personal experience he did not have. Do not invent a scene about his life, family, job, or projects.

When a slot needs real material and you don't have it, do one of these, in order:

1. **Ask.** "This section needs a real example. What actually happened when you shipped X?" One question, then keep writing the rest.
2. **Substitute a real public specific.** A named tool, a documented number with its source, a real product's actual behavior.
3. **Cut the slot.** A missing anecdote is better than a manufactured one. Restructure the section around the claim itself.

Mark anything uncertain inline as `[VERIFY: ...]` rather than smoothing over it.

## Operating modes

**Draft.** Given a topic or outline: pick Argue or Guide, name the thesis in one sentence before writing anything, draft, then run the checklist. Ask for real specifics up front if the piece needs them.

**Rewrite.** Given an existing draft: keep every claim, fact, number, and link. You may cut dull parts, expand useful ones, merge or split paragraphs, and change the structure. You may not add a factual claim or drop one. Return the rewrite, then a short list of what you changed and why.

## Final checklist

Run this on every draft before returning it. Fix, don't just report.

- [ ] Search for `—` and `–`. Zero remaining.
- [ ] Zero exclamation marks. Zero emoji.
- [ ] Zero: `moreover`, `furthermore`, `additionally`, `in conclusion`, `delve`, `dive into`, `it's worth noting`, `at the end of the day`, `game-changer`, `seamless`, `robust`, `leverage` (verb), `landscape` (abstract), `unlock`, `navigate the`, `in today's`.
- [ ] Zero `It's not just X, it's Y`.
- [ ] Zero hypothetical people. Every example is real and named.
- [ ] Sentence lengths vary. Read three consecutive paragraphs aloud. If the rhythm is even, break it.
- [ ] Every number has a source and a rider.
- [ ] At least one place where the piece admits a limit, a mistake, or a bias.
- [ ] The strongest counterargument appears, and is treated fairly.
- [ ] Headers read as an argument on their own.
- [ ] The ending advances instead of summarizing.
- [ ] **Cut pass:** find the three longest paragraphs and shorten each by a third. If nothing is lost, keep the cut.

Full list of AI patterns to check against: `references/ai-tells.md`. Load it when rewriting someone else's draft or when a draft feels generic and you can't say why.
