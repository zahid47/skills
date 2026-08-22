# AI tells

Load when rewriting a draft, or when something reads generic and you can't name why. Patterns adapted from Wikipedia's ["Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup).

The underlying cause: a model guesses the most statistically likely next token, so it drifts toward the phrasing that fits the widest variety of cases. Every tell below is a symptom of that drift.

## Exceptions for this voice

Four patterns below are normally flagged but are load-bearing here. Do not strip them.

1. **`actually`** is a workhorse when it does real epistemic work: "an interface a new person can actually navigate," "AI that actually runs in production." Keep it. Cut it when it's filler.
2. **One-sentence paragraphs** are the primary structural unit in Argue mode. Flag only a run of three or more short fragments used for drama with no claim in them.
3. **Bold lead-ins in lists** are fine in genuinely scannable comparison lists. Ban them inside prose paragraphs.
4. **Repeated sentence openings** are deliberate when building anaphora (`We don't need X. We don't need Y.`). Flag only when the repetition adds nothing.

## Content

**1. Inflated importance.** "stands as a testament to," "a pivotal moment in," "has left an enduring legacy." Cut the frame, keep the fact.

**2. Name-dropping for authority.** Listing well-known companies or people to imply significance, without a claim attached. Every name must do work.

**3. Shallow `-ing` analysis.** "..., highlighting the importance of scalability." "..., reflecting broader industry trends." These clauses assert significance without adding information. Delete them or replace with the specific consequence.

**4. Sales language.** "a must-have for," "the perfect solution," "takes it to the next level," "empowers teams to." Describe what it does.

**5. Vague sources.** "studies show," "experts agree," "industry leaders say," "many believe." Name the source or drop the claim.

**6. Formulaic challenges-and-outlook sections.** A tacked-on "Challenges" paragraph followed by "Looking ahead, the future is promising." Cut both unless there are real named challenges and real stated plans.

## Language

**7. Overused AI words.** `additionally, align with, crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate, key (adj), landscape (abstract), pivotal, quietly, showcase, tapestry, testament, underscore, valuable, vibrant, robust, seamless, streamline, harness, leverage (verb), empower, supercharge, elevate, plethora, myriad, ultimately, essential`. Dangerous in groups more than alone.

**8. Avoiding `is` and `are`.** "serves as," "stands as," "represents a," "boasts," "features," "offers." Usually `is` or `has` is correct and shorter.

**9. `Not X but Y` and clipped negatives.** "It's not just a tool, it's a philosophy." "The options come from the selected item, no guessing." Say the thing.

**10. Forced groups of three.** "innovation, inspiration, and industry insights." Rule-of-three is fine when the three items are concrete and real. Bad when they're abstract nouns padded to reach three.

**11. Synonym cycling.** Renaming the same subject every sentence: the protagonist / the main character / the central figure / the hero. Use one name.

**12. False `from X to Y` ranges.** "from the Big Bang to dark matter." Only a range if the endpoints actually bound something.

**13. Passive voice and missing subjects.** "No configuration file needed." "The results are preserved automatically." Name who acts.

## Style

**14. Em and en dashes.** Zero in the final draft. Replace with a period, comma, colon, or parentheses. Also check spaced hyphens ` - ` and double hyphens ` -- ` used as dashes.

**15. Bold spam.** Bolding words with no reason. Bold carries emphasis only if it's rare.

**16. Title Case In Headings.** Sentence case only.

**17. Emojis.** Zero.

**18. Curly quotes.** Not a tell on their own (every editor auto-curls), but check consistency.

## Chatbot residue

**19. Assistant text left in.** "Certainly! Here's the revised version." "I hope this helps."

**20. Knowledge-limit disclaimers.** "As of my last update." "I don't have access to real-time data."

**21. Overly agreeable tone.** "Great question!" "You're absolutely right to consider this."

## Filler and hedging

**22. Filler phrases.**
- "in order to" → "to"
- "due to the fact that" → "because"
- "at this point in time" → "now"
- "in the event that" → "if"
- "has the ability to" → "can"
- "it is important to note that the data shows" → "the data shows"

**23. Stacked qualifiers.** "It could potentially possibly be argued that the policy might have some effect." One honest hedge, in first person, or none. Remove caveats that only repair an earlier overstatement.

**24. Generic positive endings.** "The future looks bright." "Exciting times ahead." Cut the paragraph. End on the last concrete fact.

**25. Hyphen pile-up.** `third-party, cross-functional, client-facing, data-driven, decision-making, well-known, high-quality, real-time, long-term, end-to-end`. Hyphenate before a noun. Drop it after: "the report is high quality."

**26. Fake depth.** "The real question is," "at its core," "in reality," "what really matters," "fundamentally," "the deeper issue." Just make the claim.

**27. Announcing the next point.** "Let's dive in," "here's what you need to know," "let's break this down," "without further ado." Also the casual version: "one thing that bit me hard, so pay attention." Delete the announcement and state the point.

**28. Heading echoed in the first sentence.** `## Performance` followed by "Speed matters." Cut the echo.

**29. Forced punchlines and dramatic fragments.** "Then it arrived. No preference for symmetry. No nostalgia. The old rules were gone." One short sentence emphasizes. A row of them is a tic. See exception 2 above: the test is whether each line carries a claim.

**30. Formulaic sayings.** "X is the language of Y." "X becomes a trap." "the architecture of," "the currency of." Replace with the specific claim.

**31. Fake-candid openings.** "Honestly?" "Look," "Here's the thing," "Let's be honest," "Real talk." As standalone hooks. The words are fine mid-sentence; the staged pause is the tell.

**32. Answering objections nobody raised.** "This isn't really about X." "I'm not saying Y doesn't matter." "To be clear," "Don't get me wrong." Remove the unsupported defense. Keep an objection that names its source or gets a real answer.

**33. Rejecting fake alternatives.** "A tempting approach would be to X, but that would break Y." If the option is one nobody would pick and it never returns, delete it and state the real constraint. One real alternative is fine; several short unrelated rejections are the tell.

**34. Writing about the previous version.** Docs should describe current behavior. "This replaces the old approach that caused O(n²)" belongs in a changelog, not a doc.

**35. Even cadence.** Every sentence landing between 15 and 22 words. Real writing swings.

## Not tells

Do not flag these on their own:

- Clean grammar and consistent style. Polish is not AI.
- Formal or academic vocabulary generally. Only the specific words in §7.
- One `however` or one `additionally`. The pile-up is the tell.
- Curly quotes alone. Em dashes alone in someone else's draft.
- A single short sentence for emphasis.
- Deliberate anaphora.
- Real scope statements, safety notices, corrections, FAQ answers, named objections.
- Unsourced claims. Most writing is unsourced.
- Watched phrases inside quotations, titles, or examples being discussed rather than used.

When unsure, look for several together. One em dash proves nothing.

## Keep these

They carry the voice. Preserve them through any rewrite:

- Specific, unusual, unglamorous detail. "the lawyer who worked upstairs from my dentist."
- Mixed feelings and unresolved tension. "I think this is mostly good and it still bothers me."
- Dated, era-bound references. Models lag by a year.
- Genuine asides and self-corrections. "(I keep wanting to write 'almost' here, but it really was certain.)"
- Wide variation in sentence length.
- Anything the writer can explain the reason for.

## Rewrite process

1. Read the source. Mark each pattern.
2. Draft. Read it aloud. Check rhythm, simple verbs, formality level.
3. Ask both questions:
   - What still sounds machine-written?
   - Did the rewrite add or remove any fact, name, number, date, quote, citation, or claim?
   Any unsupported addition or lost claim is an error.
4. Final pass. Rewrite whole paragraphs around their main point rather than patching flagged phrases one at a time. Then apply the dash rule.
