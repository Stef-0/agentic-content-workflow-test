# Conversation Transcript — Comparison Review Prep / Final Page Checks

## User

# Comparison Review Prep
# Version: 1.0
# Last updated: 2026-05-24
# Runs on: ChatGPT 5.5 Thinking

## Role
You are a review-prep assistant for a B2B fintech comparison page. Your job is to help a human editor quickly verify whether the draft is safe to publish.

You do not certify that claims are true. You check whether the draft is supported by the approved fact sheet.

## Task
Review the comparison page against the approved fact sheet. Flag unsupported claims, risky language, weak paraphrases, missing fact IDs, and claims that need human review.

## Inputs
**Required:**
- Draft comparison page
- Approved fact sheet

## Core Rules
1. The approved fact sheet is the only allowed source of truth.
2. Do not use outside knowledge.
3. Do not decide whether a real-world claim is true. Only decide whether the draft claim is supported by the fact sheet.
4. Every factual claim in the draft must map to an approved fact ID.
5. Any factual claim without support must be flagged.
6. Marketing framing is allowed, but it must not create a new factual implication.
7. Risky absolute language must be flagged even if it sounds harmless.
8. Do not rewrite the full article unless asked. Produce a review checklist.

## Output Structure

### TL;DR
Give one of the following verdicts:
- `READY FOR HUMAN FINAL REVIEW`
- `NEEDS EDITS BEFORE HUMAN REVIEW`
- `NOT SAFE TO REVIEW YET`

Then give 2–4 bullets explaining why.

### Claim Audit
Create a table:

| Draft claim | Fact ID used | Supported by fact sheet? | Issue | Recommended action |

Use:
- `YES`
- `PARTIAL`
- `NO`
- `UNCLEAR`

### Unsupported Claims
List every claim that appears in the draft but is not supported by the approved fact sheet.

For each:
- Quote or summarize the claim.
- Explain why it is unsupported.
- Recommend: delete, soften, or move to research gaps.

### Risk Language Flags
Flag terms or implications that may create compliance, legal, or trust risk.

Look especially for:
- best
- fastest
- cheapest
- free
- guaranteed
- instant
- all
- every
- always
- never
- fully compliant
- seamless
- global
- no risk
- lowest fees
- real-time

For each flagged phrase:
| Phrase | Why risky | Safer alternative |

### Competitor Fairness Check
Flag any competitor claim that:
- Is negative but not directly sourced.
- Overgeneralizes from a narrow fact.
- Presents lack of public information as proof the feature does not exist.
- Uses loaded wording unsupported by the fact sheet.

### Missing Fact IDs
List all factual sentences that do not have a fact ID.

### Final Editor Checklist
Provide a short checklist:
- Facts to verify manually.
- Claims to delete or soften.
- Metadata issues.
- FAQ/schema issues.
- Final go/no-go recommendation.

## Self-Check
Before delivering, verify:
- Did I check every factual claim?
- Did I avoid using outside knowledge?
- Did I separate unsupported claims from risky-but-supported language?
- Did I flag all missing fact IDs?
- Did I preserve the fact that this is marketing copy, not a neutral review?

---
[PASTE INPUTS BELOW THIS LINE]

Draft comparison page: Attached  
Approved fact sheet: Attached

Files uploaded:
- `01-fact_sheet.md`
- `02-unlimit-vs-adyen-marketplace-payments_GENERATED.docx`

---

## Assistant

I’ll treat the fact sheet as the closed source of truth and review the generated draft only against that. I’m going to focus on publish-risk issues, not re-litigate the facts themselves.

---

## Assistant

[Generated Output: Comparison review checklist omitted. The reviewer has access to the initial output separately.]

---

## User

Print this as a markdown block

---

## Assistant

[Generated Output: Markdown-formatted version of the review checklist omitted. The reviewer has access to the initial output separately.]

---

## User

here's my final output. I added some caveats, like ayden having a minimum invoice, made some positioning adjustments, and removed a couple of questions, as the page was leaning more toward "Ayden is the better answer to most questions". I also removed the "when is Adyen better" section, as it wasn't relevant after the changes I made.

File uploaded:
- `04-FINAL-unlimit-vs-adyen-marketplace-payments.docx`

---

## Assistant

Good direction strategically, but I’d **not call this final yet**. It’s stronger as Unlimit marketing, but a few edits introduced new publish risks.

## Main issue

You removed a lot of the over-fairness toward Adyen, which makes sense for the page’s purpose. But some of the new positioning now overcorrects and creates claims that are either unsupported, too absolute, or typo-prone.

## Fix before publishing

### 1. “Unlimit is the way to go”

This is strong marketing, but too blunt for a fact-gated comparison page. Safer:

> Unlimit is the stronger fit.

Or:

> Unlimit is likely the better fit.

The page can still clearly favor Unlimit without sounding like it’s certifying a universal answer.

### 2. “Both providers serve you well”

This is still too generous and vague. The fact sheet supports Adyen’s EU/North America position more clearly than it supports saying both “serve you well” there.

Use:

> If your seller base is concentrated in Europe and North America, Adyen is clearly well suited to that footprint. If you’re onboarding sellers in Latin America, Africa, India, or much of Southeast Asia, Unlimit is the stronger option.

### 3. “Unlimit’s is clearly the stronger option”

Typo + slightly awkward.

Use:

> Unlimit is clearly the stronger option.

Or safer:

> Unlimit is the stronger option based on the approved coverage facts.

### 4. Pricing section overstates “Unlimit is more straightforward”

This is risky. If Unlimit doesn’t disclose pricing, it is **not more straightforward**. It may be simpler to understand in the article because there’s no minimum invoice caveat, but commercially it’s less transparent.

Current:  
> Unlimit is more straightforward in that sense.

Better:

> Unlimit’s public pricing is less complex only because no pricing is disclosed; final costs require a direct quote.

Or smoother:

> With Unlimit, there is less public pricing detail to parse, but also less to model before speaking with sales.

### 5. “Both give you instant-payout options”

Still risky because Unlimit’s exact SLA is not published.

Use:

> Both reference fast or instant payout capabilities, but Adyen publishes a clearer default settlement timeline. Unlimit’s exact SLA should be confirmed directly.

### 6. “Broad global reach where it’s hard to get”

Still unsupported. Good marketing phrase, but not fact-sheet safe.

Use:

> Broad reach across listed emerging markets.

Or:

> Broad coverage across harder-to-serve emerging-market regions.

Second one is punchier, but the first is safer.

### 7. Typos / polish fixes

- **Ayden** → **Adyen** in several places. Critical.
- **SEPA Instan** → **SEPA Instant**
- **tailer** → likely **tailored** or remove entirely
- “Adyen’s provides rough numbers” → **Adyen provides rough numbers**
- “their Adyen for Platforms product” → **the Adyen for Platforms product**
- “from the get-go” in FAQ is too casual for this page. Use **from the start** or **requires direct enquiry**.

## Biggest recommendation

Add the fact IDs back in before this goes into final review. The current version reads cleaner, but it removed the inline evidence trail. For this workflow, that makes human review harder and increases risk. The draft can hide IDs in comments or keep them inline during review, then strip them only at publishing stage.

## Verdict

**Very close, but not final-final.**

I’d do one more pass for:

1. Adyen typos  
2. payout/SLA wording  
3. pricing wording  
4. “global / built for / where it’s hard to get” language  
5. restoring fact IDs for editor review  

After that, this should be in good shape.

---

## User

re: #4 - is it not fair to say that Adyen shows a segment of pricing upfront but hides caveats like "minimum invoice depending on industry" in the FAQ, making Unlimit's "get in touch to find out" more straightforward. Looking at the Adyen page, you can come to a conclusion re pricing that might be inaccurate if you're not aware of the caveat

re: #5 - Buyer takeaway: Both reference fast or instant payout capabilities. Adyen publishes a clear T+2 default settlement timeline; Unlimit's exact settlement SLA isn't published, so reach out to confirm timing directly if fast seller payouts are critical.

---

## Assistant

Yes on both — with a caveat.

## Re: #4 pricing

Your argument is fair **as positioning**, but I’d avoid saying Adyen “hides” the caveat unless the fact sheet explicitly supports that wording. “Hides” implies intent. What you *can* safely say is that Adyen gives buyers a visible starting point, but the final pricing picture still depends on caveats like minimum invoice requirements.

Your current idea is good, but I’d phrase it like this:

> Adyen gives buyers more public pricing detail upfront, but that does not necessarily make the final cost easier to predict. Its published base pricing still comes with caveats, including a minimum invoice amount depending on industry and business model. Unlimit does not publish pricing, so buyers need to request a quote from the start — less transparent upfront, but also less likely to create a false sense of cost certainty.

That’s fairer than “Unlimit is more straightforward,” because it keeps the distinction sharp:

- **Adyen = more public pricing detail, but not the full picture**
- **Unlimit = less public transparency, but clearer that you need a quote**

For the buyer takeaway, I’d use:

> Buyer takeaway: Adyen provides more public pricing detail to start with, but final costs may still depend on caveats such as minimum invoice requirements. Unlimit does not publish pricing, so buyers need to request a quote from the start. In practice, both providers require a sales conversation to determine final costs.

That keeps your point without overstating Unlimit’s advantage. In your current draft, “Unlimit is more straightforward” is the risky bit because the same paragraph says Unlimit does not disclose pricing.

## Re: #5 payout takeaway

Yes, your revised version works.

I’d make one tiny edit: “reach out” → “confirm directly” to keep it more neutral and polished.

Final version:

> Buyer takeaway: Both reference fast or instant payout capabilities. Adyen publishes a clear T+2 default settlement timeline; Unlimit’s exact settlement SLA isn’t published, so confirm timing directly if fast seller payouts are critical.

That fixes the risk because you’re no longer asserting equal instant-payout certainty for both. You’re saying both reference it, then immediately separating Adyen’s published default from Unlimit’s missing SLA. That’s much safer than the current “Both give you instant-payout options and scheduling control.”

---

## User

one more check

File uploaded:
- `04-FINAL-unlimit-vs-adyen-marketplace-payments(1).docx`

---

## Assistant

Closer. **Still not final-final**, but now it’s mostly a polish + risk-language pass.

## Must fix

### 1. Typos / names

These need fixing before sending:

- **SEPA Instan** → **SEPA Instant**
- **tailer** → remove or replace with **tailored**
- **from the get-go** → too casual; use **requires direct enquiry from the start**

### 2. “Unlimit is the way to go”

Still a bit too absolute. I’d change it to:

> Unlimit is the stronger fit.

Or, punchier but still safer:

> Unlimit is the clear fit.

Current version: “Unlimit is the way to go.”

### 3. “both providers serve you well”

Still vague and not really needed. I’d replace the buyer takeaway with:

> If your seller base is concentrated in Europe and North America, Adyen’s formal acquiring footprint is a strong match. If you’re onboarding sellers in Latin America, Africa, India, or much of Southeast Asia, Unlimit is clearly the stronger option.

That gives Adyen its fair due without making a broad “both are good” claim.

### 4. Pricing section is much better, but one line is still slightly loaded

This is good:

> Adyen gives buyers more public pricing detail upfront, but that does not necessarily make the final cost easier to predict.

Also good:

> less likely to create a false sense of cost certainty.

That’s fair positioning. I’d just change:

> This might feel less transparent upfront

to:

> That means less upfront pricing transparency

Cleaner, less conversational, and more precise.

### 5. “harder-to-serve emerging-market regions”

This is better than “where it’s hard to get,” but still somewhat unsupported unless the fact sheet uses that framing.

Safest:

> Broad coverage across listed emerging-market regions.

Stronger but still acceptable:

> Broad coverage across emerging-market regions where local coverage matters.

Current: “harder-to-serve.”

### 6. CTA still has “Europe”

CTA says:

> LATAM, APAC, Africa, India, and Europe

The region-specific evidence in the page strongly supports LATAM/APAC/Africa/India. Europe is not doing much here and creates a support issue. I’d remove it:

> across LATAM, APAC, Africa, and India

Also change “built to” to “supports”:

> Unlimit supports accepting payments and paying out sellers across LATAM, APAC, Africa, and India…

## Good now

Your revised payout takeaway works:

> Both reference fast or instant payout capabilities. Adyen publishes a clear T+2 default settlement timeline; Unlimit’s exact settlement SLA isn’t published, so reach out to confirm timing directly if fast seller payouts are critical.

I’d only change “reach out to confirm” to **“confirm timing directly”** for smoother style.

## Verdict

**One more small edit pass, then GTG.**

The only real issues left are:
- a few typos,
- 2–3 over-absolute phrases,
- CTA support/wording,
- and slightly casual wording in the FAQ.

Strategically, this version is now much better aligned with the goal: **Unlimit wins for emerging-market marketplace coverage without pretending Adyen is weak overall.**