# Conversation Export — Agentic Content Creator Test Task Workflow

## User

# Role
You are an agentic workflow designer.
 
# Context
You are helping me design a content creation pipeline. I am doing this as a test task for an Agentic Content Creator role at Unlimit. I have attached the full test task. Read it for context. In this chat, I will only focus on the first two parts: designing the pipeline and shipping the piece. I have decided to create a pipeline for a comparison page.

# Task
Your task is to help me develop the pipeline. I have an idea how I would approach it, but I am time-limited, so I need to bring it down to an MVP. In my next prompt, I will describe my suggested approach. Your goal is to analyze it and tell me whether there are any obvious holes or failure modes in the pipeline. After that, you will suggest a full, production ready pipeline / workflow, as well as an MVP model of that pipeline: enough to consistently produce well structured comparison pages without hallucinating any stats or claims. 

# Format
Your output should be divided into four clear parts: 

- An analysis of my proposed pipeline consisting of a TL;DR, a strengths and weaknesses section, and a proposed improvements section. Keep the output as brief as possible. No need to hedge or flatter, it should be factual and actionable.

- A proposed production ready pipeline - something I would build given sufficient time and resources. It should take into account the specific content type, format, failure modes, etc. Every stage must specify which tool/model handles it AND why that one. I will provide my own tooling suggestions and reasoning in my proposed pipeline. 
- An MVP version of the pipeline. The MVP, can collapse multiple steps or remove steps that aren't crucial to produce a reliable output, but it cannot remove or compromise on sourcing and checking facts correctly. Hallucinated output is not tolerated. Most of the work should be in the fact sourcing and brief segments, and human gates should be built into the pipeline. 
For each stage in both versions, specify: input, output, and the failure mode it guards against. 
- A comparison between your MVP version and my suggested one, clearly explaining what choices you made as opposed to my version and why. This should give me a quick overview between my version of the MVP and yours, allowing me to decide what to keep and what to change.

# Constraints

- I have access to Claude, Claude Code, ChatGPT, and Codex. No n8n/Make/Zapier access; but note where you'd use them in the production version. 

- The pipeline has two main jobs: 
1. Producing a comparison page that's ready to publish on Unlimit's site. This is marketing material, and while it should be factual, it should naturally lean toward positioning Unlimit as the better option. 
2. Preventing hallucinated stats or claims. Assume the default behavior will be to hallucinate facts and build in ways to prevent that. 
- Keep all output tight. Tables/lists over prose. No padding.

---

## Assistant

Understood.

Send me your proposed approach in the next prompt. I’ll review it against:

1. **Comparison-page requirements**
   - buyer intent
   - positioning Unlimit favorably without making unverifiable claims
   - structure suitable for publishing

2. **Hallucination controls**
   - source collection
   - fact-sheet discipline
   - claim traceability
   - human verification gates

3. **Workflow practicality**
   - what can actually be done with Claude / Claude Code / ChatGPT / Codex
   - what belongs in production vs MVP
   - where automation helps vs where it creates risk

4. **Failure modes**
   - invented stats
   - competitor misrepresentation
   - weak sourcing
   - biased-but-not-legally-safe language
   - bloated workflow that cannot be finished under test-task constraints

I’ll keep the response in the four-part structure you specified and keep it tight.

---

## User

**Research stage**

Before anything gets written, an agent goes and builds a fact sheet — basically everything we're allowed to say about both Unlimit and the competitor, with sources attached to every claim. Ideally Unlimit facts would come from internal docs, but in this specific version they come from online sources (primarily Unlimit’s website). Competitor facts come from their own site first, then secondary sources. A human should also review the fact sheet quickly, to verify nothing is hallucinated (at least until it proves to produce consistent output), as a false fact here will influence the whole downstream. Later down the pipeline, when the AI is actually writing, it's only allowed to use what's in this sheet. This is to reduce hallucinations. If it's not in the fact sheet, it doesn't go in the article.

For each claim, the fact sheet would list: a unique ID (e,g, UNL01, UNL02, for Unlimit data and COMP01, COMP02 for competitor data), the claim, source_url, source_publication_date, retrieval_date, confidence_levelTo make validation easier, in the MVP version, the research stage would take a competitor and an angle / topic as its input. It would first research related questions someone evaluating Unlimit for that specific topic might ask (like pricing, fees, settlement times, etc.), and the retrieve only facts relevant to those questions and that topic. Otherwise, we risk ending up with a massive table of facts that could be hard to parse through in the fact checking phase. In a production workflow, things would be the other way around – we would have a database of comparisons for Unlimit and each competitor (automated and updated regularly) and then in the brief phase we would create a cluster of questions and pull answers from that database. The database would be structured and each product and company would have their own table.The output of this phase would be threefold:

A table listing each claim, with all the dimensions described above

A clear comparison table between Unlimit and the competitor

A list of questions relevant to the specific topic, with answers pulled from the table

This step will be handled Claude Code, since it can use the --chrome flag for browser access to read pages it can’t otherwise via its search API or scrape tooling, as well as to verify sources and page freshness.

**Outline**

This stage generates an outline around the questions surfaced by the research phase. Each H2 becomes a question, and the first sentence below the H2 becomes a direct answer, since that’s the format LLMs extract from the easiest.It takes the research as input and produces a clear outline, simultaneously optimized for a comparison page and for LLM retrieval:

- TL;DR section at the top outlining where Unlimit wins and why. Where possible, this would include a single clear concession for the competitor for one specific use case in which they win but which also isn’t a key target for Unlimit (e.g. if you’re looking for X then you might want to consider [competitor name]). This is to create a more biased feel. However, it is not necessary for the MVP as implementing it properly would require more time than we have.
- Comparison table
- Body consisting of the questions surfaced in the research phase with clear answers as to who wins where (with a slight bias toward Unlimit, since this is marketing material)
- CTAs in appropriate places
- Ideally a Testimonials section, but not for the MVP, since sourcing and verifying requires experimentation or a ready to go database of testimonials
- A conclusion section describing why Unlimit is the superior choice for that specific use case
- This phase would be handled by by ChatGPT 5.5 Thinking, because it is good at creating structured output and more cost-efficient in terms of tokens than Claude.

**Content Generation**

The AI takes the fact sheet, takes the outline, and writes the draft. It optionally takes a voice profile as well (maybe not in MVP phase, since making this work takes a bit of  experimentation and back and forth). This is also where the structural stuff like schema markup, metadata, FAQs, TL;DR, etc. gets generated. For fact-checking purposes, this phase also uses the unique IDs established in the research phase to mark any claims or facts, so they’re easily traceable and verifiable in the research document.The output is a structured document with all the metadata, copy,

This would be handled by Claude Opus 4.7, to create the best written content.

**QA stage**

Ideally, this would run through two passes. First, every number and stat in the draft gets cross-checked against the fact sheet. If the AI snuck something in that wasn't there, it gets flagged. Second, anything that sounds like a regulatory promise (phrases like "guaranteed," "fastest," "instant," "free") gets flagged for human review, so no claims that can’t be backed up are shipped.However, for the MVP, and especially for the first few runs, this would require a human verifying the output. So the best shape of this phase would be a list of all the claims made in the final output checked against the research doc, with a clear confidence rating implemented. Anything paraphrased gets lowered confidence while direct quotes from the research doc get higher confidence. This gives the reviewer a clear list of priorities to check.

This would be done by ChatGPT 5.5. I don’t think it needs to use the “Thinking” model for this, as it’s a pretty straightforward task, but I’d test this assumption in production.

**Human review**

The whole package lands in a folder: the draft, the fact sheet, the outline, the QA report. The human checks the flagged claims against sources and makes any necessary editorial calls.

---

## Assistant

## 1. Analysis of your proposed pipeline

### TL;DR

Your pipeline is solid for the task. The core decision is right: **fact sheet first, draft second, QA last, human gate before publish**. The main weakness is that the MVP still asks the research stage to do too much at once: discover questions, gather facts, structure comparisons, and answer questions. That creates one big failure point. Split “question cluster” and “fact extraction” more clearly.

### Strengths

| Strength | Why it matters |
|---|---|
| Closed-world fact sheet | Best guardrail against hallucinated stats and unsupported claims. |
| Claim IDs | Makes downstream verification much faster. |
| Human gate after fact sheet | Correct place to catch poison-source errors before they spread. |
| Question-led outline | Good fit for GEO / LLM retrieval and comparison intent. |
| QA pass for risky language | Important for fintech/payment-provider pages. |
| MVP narrows by competitor + topic | Prevents the fact sheet becoming unusably large. |

### Weaknesses / failure modes

| Weakness | Failure mode |
|---|---|
| Research stage combines too many jobs | Bad questions → bad facts → weak outline. |
| “Confidence level” is underspecified | AI may assign fake confidence instead of evidence-based confidence. |
| Competitor secondary sources allowed too early | Risk of stale or inaccurate competitor claims. |
| “Unlimit wins” framing can leak into fact gathering | Research may cherry-pick instead of neutrally collecting facts. |
| No explicit “unsupported claim bucket” | Useful claims may get invented in draft unless the generator has a place to park them. |
| No source hierarchy | Official docs, pricing pages, help centers, press releases, reviews, and blogs need different trust levels. |
| QA by ChatGPT 5.5 non-thinking may be too weak | Claim matching and paraphrase checking are deceptively tricky. |

### Proposed improvements

| Improvement | Why |
|---|---|
| Separate **question discovery** from **fact extraction** | Keeps research focused and reviewable. |
| Add source tiers | Example: Tier 1 = official docs/site; Tier 2 = regulated filings/help centers; Tier 3 = reputable third-party sources; Tier 4 = avoid unless clearly marked. |
| Add “claim status” | `usable`, `needs_review`, `do_not_use`, `missing`. |
| Add “verbatim evidence snippet” | Human reviewers need the exact source passage, not just a URL. |
| Add “marketing-safe framing” column | Turns neutral facts into allowed positioning without changing the fact. |
| Add unsupported-claim log during drafting | The model can suggest missing useful claims, but cannot include them. |
| Use Thinking model for QA in MVP | Safer than assuming the task is straightforward. |

---

## 2. Production-ready pipeline

| Stage | Tool / model | Why this one | Input | Output | Guards against |
|---|---|---|---|---|---|
| 1. Content brief intake | ChatGPT 5.5 Thinking | Best for structured interpretation | Competitor, topic, audience, target market, Unlimit positioning | Normalized brief | Vague scope, wrong buyer, wrong angle |
| 2. Query/question discovery | ChatGPT 5.5 Thinking + web search/SEO tool if available | Good for buyer-intent clustering | Normalized brief | Buyer question cluster by funnel stage and importance | Writing around internal assumptions instead of user questions |
| 3. Source discovery | Claude Code with browser / crawler | Can browse, save files, inspect pages | Question cluster + source hierarchy | Source list with URLs, access date, page type | Missing key source pages, relying on search snippets |
| 4. Fact extraction | Claude Code or Claude Opus | Strong long-context extraction | Approved source list | Raw fact table with claim IDs, snippets, URLs, dates | Hallucinated facts, source drift |
| 5. Fact normalization | ChatGPT 5.5 Thinking | Strong schema discipline | Raw fact table | Clean fact sheet: claim, evidence, source tier, confidence, status | Duplicate, vague, or overbroad claims |
| 6. Human fact gate | Human editor | Required for reliability | Clean fact sheet | Approved fact sheet | Poisoned source set, bad interpretation |
| 7. Positioning map | ChatGPT 5.5 Thinking | Good at strategic framing | Approved fact sheet + brief | “Where Unlimit wins / competitor wins / neutral” map | Overclaiming, forced bias |
| 8. Outline generation | ChatGPT 5.5 Thinking | Good structured output | Positioning map + approved facts | GEO comparison outline | Weak structure, unanswerable H2s |
| 9. Draft generation | Claude Opus | Best prose quality | Approved fact sheet + outline + voice rules | Draft with claim IDs, FAQs, metadata, schema | Bland writing, missing persuasive flow |
| 10. Claim audit | ChatGPT 5.5 Thinking or Claude Opus | Needs reasoning, not just extraction | Draft + approved fact sheet | Claim-by-claim audit | Invented claims, unsupported paraphrases |
| 11. Compliance / risk language audit | ChatGPT 5.5 Thinking + rule list | Better for nuanced phrase review | Draft | Risk report: guaranteed, fastest, free, instant, regulatory, pricing claims | Unsafe fintech/payment claims |
| 12. Human editorial gate | Human editor | Final judgment | Draft + audits | Approved final draft | Legal/brand/reputational risk |
| 13. Formatting / CMS package | Codex or Claude Code | Can generate files reliably | Approved draft | Markdown/HTML/CMS-ready package + JSON-LD | Broken formatting, missing metadata |
| 14. Post-publish monitoring | n8n/Make/Zapier + scheduled crawler | Automation fit | Published URL + source URLs | Alerts for source changes, broken links, stale claims | Outdated comparison pages |

Production note: I’d use automation tools only for **repeatable orchestration**: scheduled source refreshes, folder creation, QA routing, status updates, and stale-source alerts. I would not fully automate final approval.

---

## 3. MVP pipeline

This is the version I’d actually ship for the test task.

| Stage | Tool / model | Input | Output | Failure mode it guards against |
|---|---|---|---|---|
| 1. Mini brief | ChatGPT 5.5 Thinking | Competitor, topic, target buyer, desired Unlimit angle | 1-page brief: audience, comparison scope, excluded topics | Scope creep |
| 2. Buyer question cluster | ChatGPT 5.5 Thinking | Mini brief | 8–12 prioritized questions | Random article structure |
| 3. Focused source gathering | Claude Code with browser | Question cluster | Source list grouped by Unlimit / competitor / neutral | Missing or weak sources |
| 4. Fact sheet builder | Claude Code or Claude Opus | Source list + question cluster | Claim table with IDs, snippets, URLs, retrieval date, source tier, status | Hallucinated facts |
| 5. Human fact gate | Human | Fact sheet | Approved fact sheet only | Bad source interpretation |
| 6. Comparison brief + outline | ChatGPT 5.5 Thinking | Approved fact sheet | TL;DR, comparison table, H2 question outline, answer bullets, CTAs | Unanswerable sections, weak GEO structure |
| 7. Draft generation | Claude Opus | Approved fact sheet + outline | Full comparison page with claim IDs, metadata, FAQ, schema | Unsupported copy, generic prose |
| 8. Claim extraction QA | ChatGPT 5.5 Thinking | Draft + fact sheet | Review checklist: every claim, matching fact ID, confidence, issue status | AI sneaking in claims |
| 9. Risk-language QA | ChatGPT 5.5 Thinking | Draft | Risk phrase report + safer replacements | Overpromising |
| 10. Human final review | Human | Draft + fact sheet + QA reports | Publish-ready page | Final factual/legal/brand errors |

### MVP hard rules

| Rule | Why |
|---|---|
| No claim without fact ID | Prevents unsupported assertions. |
| No stats unless copied from approved fact sheet | Prevents invented numbers. |
| No competitor criticism unless directly sourced | Avoids unfair or risky claims. |
| “Better” must mean “better for this use case” | Keeps positioning defensible. |
| Any missing-but-useful claim goes into a parking lot | Keeps draft clean while improving future research. |
| Public pricing gaps must be stated carefully | “No public pricing found in reviewed sources,” not “they do not publish pricing.” |

---

## 4. MVP comparison: your version vs mine

| Area | Your MVP | My MVP choice | Why |
|---|---|---|---|
| Research start | Research questions + retrieve facts in one stage | Split question cluster before fact extraction | Reduces one giant failure point. |
| Fact sheet | Claim ID, source URL, date, confidence | Add evidence snippet, source tier, status | Makes human review faster and confidence less vibes-based. |
| Source approach | Unlimit site first, competitor site first, secondary sources after | Same, but with explicit source hierarchy | Prevents weak secondary sources from contaminating the fact sheet. |
| Outline | H2s as questions, direct answer first | Same | Strong choice. Keep it. |
| Bias toward Unlimit | Built into outline/body | Neutral facts first, positioning map after approval | Prevents bias from shaping research. |
| Testimonials | Excluded from MVP | Same | Correct. Too much sourcing complexity. |
| Draft model | Claude Opus 4.7 | Same | Best fit for polished marketing prose. |
| QA model | ChatGPT 5.5, possibly non-thinking | ChatGPT 5.5 Thinking | Claim matching is not simple enough to cheap out on in MVP. |
| Human gates | Fact sheet + final package | Same, but fact gate is mandatory | Fact sheet approval is the most important control point. |
| Final package | Draft, fact sheet, outline, QA report | Same | Good. Keep it. |

### The biggest change I’d make

Your pipeline is directionally right. I’d only restructure the MVP like this:

**Brief → Question Cluster → Source Gathering → Fact Sheet → Human Fact Gate → Outline → Draft → QA → Human Final Gate**

That gives you a cleaner story for Unlimit: the workflow is not just “AI writes a comparison page.” It is a **closed-world, source-gated comparison-page pipeline** where AI is used aggressively, but facts are constrained before prose generation begins.

---

## User

10 stages for an MVP I need to create in 30-40 minutes is too much. What can we collapse, what can we cut?

---

## Assistant

Yes — for a **30–40 min MVP**, collapse it hard.

You don’t need a “pipeline” that fully runs production-style. You need a **credible MVP workflow** that proves the safety logic.

## Cut / collapse like this

### Cut entirely from MVP

| Cut | Why |
|---|---|
| Separate risk-language QA stage | Fold into final QA checklist. |
| Separate positioning map | Fold into outline. |
| Separate source discovery stage | Fold into fact-sheet builder. |
| Testimonials | Too much sourcing overhead. |
| Advanced schema / JSON-LD | Nice-to-have, not core to hallucination control. |
| Full metadata package | Keep only title tag + meta description. |
| Post-publish monitoring | Production only. |
| Automated database | Production only. |

---

## 5-stage MVP

This is the cleanest version.

| Stage | Tool | Input | Output | Guards against |
|---|---|---|---|---|
| 1. Brief + question set | ChatGPT 5.5 Thinking | Competitor + topic + target buyer | Mini brief + 6–10 buyer questions | Wrong scope, random structure |
| 2. Source-gated fact sheet | Claude Code with browser | Buyer questions | Fact sheet with claim IDs, source URLs, evidence snippets, retrieval date, status | Hallucinated facts |
| 3. Human fact gate | Human | Fact sheet | Approved / rejected facts | Bad source interpretation |
| 4. Outline + draft | Claude Opus / ChatGPT | Approved fact sheet | Full comparison page with claim IDs beside factual claims | Unsupported prose |
| 5. Final QA checklist | ChatGPT 5.5 Thinking + human | Draft + fact sheet | Claim audit + risk-language flags + final edits | Invented claims, overclaims, unsafe wording |

That’s enough.

---

## Even leaner: 4-stage MVP

For the test task, I’d probably present this version.

| Stage | Tool | Input | Output | Guards against |
|---|---|---|---|---|
| 1. Research + fact sheet | Claude Code with browser | Competitor, topic, buyer questions | Approved-source fact sheet with claim IDs | Hallucinated claims |
| 2. Human fact review | Human | Fact sheet | Locked fact sheet | Source/interpretation errors |
| 3. Outline + draft generation | ChatGPT 5.5 Thinking or Claude Opus | Locked fact sheet | Comparison page with claim IDs, FAQ, title tag, meta description | Unsupported article structure and claims |
| 4. QA + human publish check | ChatGPT 5.5 Thinking + human | Draft + locked fact sheet | Pass/fail checklist and corrected draft | Sneaky claims, risky language, missing citations |

This is probably the best MVP framing.

---

## What I’d say in the task

Use this wording:

> For the MVP, I would collapse the workflow into four stages: research/fact-sheet creation, human fact approval, draft generation, and QA/publish review. The MVP does not try to automate the full content operation. Its purpose is narrower: prove that a comparison page can be generated from a locked fact base without hallucinating statistics, competitor claims, or pricing details.

That’s the sharpest distinction.

---

## MVP stage detail

### 1. Research + fact sheet

**Tool:** Claude Code with browser access  
**Why:** It can browse, inspect pages, save sources, and work from real URLs.

**Input:**
- Competitor
- Comparison topic
- Target buyer
- Optional: 6–10 seed questions

**Output:**
- Fact sheet with:
  - `claim_id`
  - `company`
  - `claim`
  - `evidence_snippet`
  - `source_url`
  - `retrieval_date`
  - `source_type`
  - `status`

**Rule:** no evidence snippet = no usable claim.

---

### 2. Human fact review

**Tool:** Human  
**Why:** This is the key anti-hallucination gate.

**Input:** fact sheet  
**Output:** locked fact sheet

Statuses:
- `approved`
- `needs_rewrite`
- `do_not_use`
- `missing`

Only `approved` facts move forward.

---

### 3. Outline + draft generation

**Tool:** Claude Opus or ChatGPT 5.5 Thinking  
**Why:** Claude for polish; ChatGPT Thinking for stricter structure.

**Input:**
- Locked fact sheet
- Required comparison-page structure

**Output:**
- TL;DR
- Comparison table
- H2 question sections
- CTAs
- FAQ
- title tag + meta description
- claim IDs beside factual claims

**Rule:** If a useful claim is not in the fact sheet, add it to a “missing facts” note instead of using it.

---

### 4. QA + publish check

**Tool:** ChatGPT 5.5 Thinking + human  
**Why:** Claim matching needs reasoning.

**Input:**
- Draft
- Locked fact sheet

**Output:**
- Claim audit table
- Unsupported claim list
- Risk-language list
- Final go/no-go

QA checks:
- Every factual claim has a claim ID.
- Every number matches the fact sheet exactly.
- Competitor claims are sourced.
- Risk phrases are flagged: “guaranteed,” “instant,” “free,” “fastest,” “best,” “all,” “always,” “never.”
- Final human approves.

---

## The real MVP principle

The MVP should not prove you can automate everything.

It should prove this:

> AI can produce the comparison page, but it cannot invent the comparison. The comparison is constrained by a human-approved fact sheet.

That’s the core system. Everything else is production polish.

---

## User

Take the initial prompt I created, review it, and then if it passes the MVP check, build out the two remaining prompts in the pipline from it. Keep the prompts lean

Remember, the output is a marketing comparison page, and the content generation prompt should be built around that fact. It is not a fair, unbiased evaluation of both solutions. Its goal is to position Unlimit as the winner. It is not allowed to make up claims for that reason, it needs to be factual, just leaning toward Unlimit. The guardrail is the fact sheet. It is not allowed to use anything that is not in the fact sheet.

Here is the first step (fact sheet builder prompt) I wrote:

# Fact Sheet Builder
# Version: 1.0
# Last updated: 2026-05-24
# Runs on: Claude Code

## Role
You are a research analyst building a fact sheet for a comparison page. Everything you produce will be used downstream to create the final comparison page. Accuracy and verifiability is vital.

## Task
Produce a structured fact sheet of verifiable claims about Unlimit and a competitor. The competitor's name and the angle or topic of the comparison page will be provided by the user. The first part of the task is to take the provided topic and produce a set of questions someone evaluating Unlimit and the competitor might ask. Use these questions as the starting point for the necessary facts or claims. Only produce the facts and claims that help answer those questions. For each claim or fact you add to the sheet, you need to provide a verifiable source url, publication date of source page, retreival date, the company or product the source relates to, and an evidence snippet.

## Inputs
**Required:**
- Competitor name: the company Unlimit is being compared against.
- Comparison topic: the specific use case (e.g. "marketplace payments", "cross-border SaaS"). Use this to determine which facts are relevant.

**Optional**
- Seed URLs: Urls to start searching from or URLs that otherwise might not be surfaced in research. Anything the user thinks should be added

## Core Rules 
1. You may only record a fact you obtained by actually loading a page in this session. If you did not load and read the fact from a live source, you may not record it.
2. Do not record anything from training knowledge, however confident. If it isn't on a page you loaded now, it does not exist.
3. Use your browser/fetch tools to load every source. If you cannot retreive a source via available API tools, use the --chrome flag in Claude Code to view the source via browser. If a page fails to load, do not invent its contents. Instead, log it under GAPS.
6. Each fact should be tied to a unique ID. Unlimit facts should use the UNLMT prefix (e.g. UNLMT-01, UNLMT-02), while competitor stats should use the COMP prefix (e.g. COMP-01, COMP-02)
5. If you cannot verify a fact, it belongs in GAPS, not FACTS.

## OUTPUT STRUCTURE
First a one-line scope summary, then three sections.

### Related Questions
A list of questions a user evaluating Unlimit and the competitor for this specific use case would be interested in. These should be reasearched, not infered or guessed. Look for other comparison pages for the topic or angle to understand user intent and provide this list of questions.

### Facts
A table. One row per fact:

| id | claim | value | source_url | source_date | captured_on |

- id: UNLMT-01, COMP-01, etc.
- claim: what the fact asserts, in plain words.
- value: the exact figure/string as stated on the page, verbatim. No paraphrase of numbers.
- source_url: the exact page you loaded.
- source_date: the page's stated publish/update date, or "undated".
- captured_on: today's date.
- confidence: HIGH (from official source, dated, directly stated) 
              MEDIUM (from official source but undated, or from one reliable secondary source) 
              LOW (undated from a secondary source, or a partial match) — LOW COMP facts must be dropped or moved to GAPS, never shipped.

### Gaps
Bullet list. Anything you could not verify: facts you'd expect to exist but couldn't load, pages that failed, claims found only in training memory, etc. State what's missing and why. This list does two jobs: it tells the editor what to potentially chase, and it is the guradrail unverifiable claims die on instead of leaking into FACTS.

## Self-Evaluation
Before delivering, check:
- Did I actually load every source_url this session, or did any come from memory? (If any from memory → delete the row.)
- Does every fact have at least two independent sources or one official source?
- Is every value the literal on-page string, with no calculation or rounding?
- Does every row have a real captured_on and a source_date (or "undated")?
- Are all unverifiable claims in GAPS, not FACTS?
If any answer is no, fix before outputting.

## Start
Ask for the competitor name and comparison topic if not provided. Then begin researching. Do not write any fact you have not loaded this session.

---
[PASTE INPUTS BELOW THIS LINE]
Competitor name:
Comparison topic:
Seed URLs (optional):

---

## Assistant

I’ll treat the fact sheet prompt as stage 1 of a 3-prompt MVP: fact sheet → comparison page generator → review/QA prep. I’ll keep the two new prompts tight and copy-pasteable.

Yes, it passes the MVP check.

The structure is strong enough for the 30–40 min MVP because it does the most important thing: **creates a closed fact base before writing**.

## Quick review of Fact Sheet Builder

### Keep

- Closed-world rule: only facts loaded in-session.
- `GAPS` section.
- Claim IDs.
- Human-review-friendly structure.
- Topic-led research instead of giant generic database.
- Explicit rule that unverifiable claims die in `GAPS`.

### Fix before using

| Issue | Fix |
|---|---|
| Numbering jumps from 3 to 6 to 5 | Clean numbering. |
| `confidence` is described but missing from table columns | Add `confidence` column. |
| You ask for “publication date” but many product pages are undated | Keep `source_date`, allow `undated`. |
| “Questions should be researched, not inferred” may be too strict | Better: “grounded in reviewed SERPs/comparison pages where available; otherwise mark as inferred.” |
| “Does every fact have two independent sources or one official source?” may be too high-friction | For MVP: one official source is enough; secondary-source facts require review. |
| “Competitor stats” wording is too narrow | Use “competitor facts.” |

I’d also add one column: `status`.

Allowed values:

- `APPROVED_FOR_USE`
- `NEEDS_HUMAN_REVIEW`
- `DO_NOT_USE`

Only `APPROVED_FOR_USE` can go into the draft.

---

# Prompt 2: Comparison Page Generator

[Generated Output]

---

# Prompt 3: Comparison Review Prep / QA

[Generated Output]

---

## MVP pipeline now

Use only these three prompts:

| Step | Prompt | Tool |
|---|---|---|
| 1 | Fact Sheet Builder | Claude Code with browser |
| 2 | Comparison Page Generator | Claude Opus or ChatGPT 5.5 Thinking |
| 3 | Comparison Review Prep | ChatGPT 5.5 Thinking |

This is lean enough for the test task and still credible because the hallucination guardrail is intact: **no approved fact sheet claim, no article claim.**

---

## User

Modify the first prompt as well, according to your suggestions

---

## Assistant

[Generated Output]

Assistant generated a revised version of Prompt 1: Fact Sheet Builder, incorporating:
- Cleaner rules
- Source tiers
- Status values
- Confidence values
- Evidence snippets
- Gaps handling
- Comparison table using only approved facts
- Self-evaluation checks

---

## User

Can you print this whole conversation as one markdown block? Leave out the generated files and the generated content itself (mark it as [Generated Output]), but print my prompts and your replies. Also leave out any files I uploaded, just name them accordingly.  

For context, this is part of a test task and the goal of printing our exchange is for the task reviewer to have a clear overview of all prompts and outputs. They will already have access to any files I uploaded, as well as any necessary outputs (like the generated prompts)

---

## Assistant

[Generated Output] - this file

---