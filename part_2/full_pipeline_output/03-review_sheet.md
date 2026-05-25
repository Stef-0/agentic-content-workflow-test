## TL;DR

**Verdict: `NEEDS EDITS BEFORE HUMAN REVIEW`**

- The draft is largely well-controlled and mostly maps claims to fact IDs.
- Main issue: a few marketing conclusions create stronger implications than the fact sheet supports, especially around “global providers don’t,” “both serve you well,” “both give instant-payout options,” and “built for that job.”
- `UNLMT-10` and `UNLMT-20` are used cautiously, but they are still used in body copy despite being marked `NEEDS_HUMAN_REVIEW` in the fact sheet.
- Metadata is mostly fine, but the title/description use “Which is better?” / “global coverage” without fact IDs, so I’d treat metadata as needing a final human pass.

---

## Claim Audit

| Draft claim | Fact ID used | Supported by fact sheet? | Issue | Recommended action |
|---|---:|---|---|---|
| Unlimit is the stronger fit for marketplaces with sellers in LATAM, Africa, India, and South/Southeast Asia | UNLMT-03, UNLMT-04, UNLMT-05, UNLMT-06, UNLMT-16, COMP-03 | PARTIAL | Directionally supported, but “stronger fit” is an interpretation, not a fact. Acceptable marketing framing, but should stay tied to seller geography. | Keep, but phrase as “likely the stronger fit if…” |
| Unlimit operates across 200+ locations | UNLMT-03 | YES | Supported. | Keep. |
| Unlimit supports 1,000+ payment methods | UNLMT-01 | YES | Supported. | Keep. |
| Unlimit holds local acquiring and aggregator licenses “where many global providers don’t” | UNLMT-15, UNLMT-16, UNLMT-17 | PARTIAL | The licenses are supported; “many global providers don’t” is not directly supported. | Delete “where many global providers don’t” or replace with “in markets highlighted in the fact sheet.” |
| Adyen formal acquiring runs through 8 regions | COMP-03 | YES | Supported. | Keep. |
| Adyen’s 8 regions make Unlimit the better match for a globally distributed seller base | COMP-03, UNLMT-03–06 | PARTIAL | “Globally distributed” is broad. Better if narrowed to LATAM/Africa/India/Southeast Asia. | Change to “for seller bases concentrated in those listed emerging-market regions.” |
| Adyen is a serious platform with deep, well-documented marketplace tooling | COMP-08, COMP-09, COMP-26 implied | PARTIAL | “Serious” is subjective but harmless. “Deep” is interpretive, supported by split docs/customer roster but not fact language. | Keep or soften to “well-documented.” |
| Unlimit’s coverage/licensing footprint is “built for that job” | UNLMT-03–17 | PARTIAL | Marketing phrasing. Supported by facts, but “built for” implies intent/product positioning. | Acceptable, but safer: “well aligned with that need.” |
| Unlimit reaches more emerging markets; Adyen is concentrated in EU/North America and parts of APAC | UNLMT-04–06, COMP-03 | YES/PARTIAL | Supported for listed regions. “Emerging markets” is a category label, not a fact-sheet field. | Keep, or add “listed” / “reviewed” emerging markets. |
| Comparable on acceptance currencies | UNLMT-02, COMP-05 | YES | Both list 150+ currencies. | Keep. |
| Verify payout-currency needs with both | UNLMT-08, GAP-10 | YES | Good caution. | Keep. |
| Both offer flexible payouts including instant options | UNLMT-09, UNLMT-10, COMP-10, COMP-12 | PARTIAL | Adyen instant options supported; Unlimit “instant” is flagged `NEEDS_HUMAN_REVIEW` and lacks SLA. | Change to “Both list multiple payout rails/options; confirm instant timing and SLAs directly.” |
| Adyen publishes a clear default; Unlimit SLA isn’t published | COMP-11, GAP-03 | YES | Supported. | Keep. |
| Adyen pricing is easier to model before sales | COMP-13, COMP-15, UNLMT-22 | YES | Reasonable buyer inference from published vs unpublished pricing. | Keep. |
| Unlimit headline method count is higher | UNLMT-01, COMP-07 | PARTIAL | The draft correctly avoids direct numeric comparison in FAQ, but here compares Unlimit count to Adyen’s named set. | Safer: “Unlimit provides a higher published headline count.” |
| Both are well covered for mainstream Western and major-APAC methods | COMP-07, UNLMT-07 | PARTIAL | Supported generally, but “well covered” is subjective and “mainstream” is not fact-sheet language. | Keep if acceptable, or soften: “both list major Western and APAC methods.” |
| Both meet top-tier security standards | UNLMT-13, COMP-16 | YES/PARTIAL | PCI DSS Level 1 supports “top-tier PCI,” but “security standards” broadly may imply more. | Change to “Both meet PCI DSS Level 1.” |
| Unlimit brings broader emerging-market licensing footprint | UNLMT-15–17, COMP-19–21 | PARTIAL | Supported directionally, but “broader” depends on the exact comparison set. | Keep with qualifier: “broader in the listed emerging-market licensing examples.” |
| Adyen has named marketplace customers; Unlimit does not publicly name marketplace customers in reviewed sources | COMP-26, GAP-07 | YES | Supported and cautiously phrased. | Keep. |
| Unlimit uses semi-automated KYB/KYC with online verification | UNLMT-20 | UNCLEAR/PARTIAL | Fact exists but is marked `NEEDS_HUMAN_REVIEW`. Draft flags it later, but body still asserts it. | Keep only with inline caveat, or move to research gaps. |
| Adyen supports onboarding KYC across 33 countries / 23 languages | COMP-27 | YES | Supported. | Keep. |
| Why choose Unlimit bullets | UNLMT-01, 03–17 | MOSTLY YES | Strong but fact-backed. Watch “where it’s hard to get” and “top-tier.” | Soften two phrases. |
| “When might Adyen be worth considering?” section | COMP-03, COMP-08, COMP-13, COMP-15, COMP-21, COMP-26 | YES | Fair and sourced. | Keep. |
| FAQ: “Do both providers support split payments?” | UNLMT-11, COMP-08, COMP-09 | PARTIAL | Unlimit split support is fact-sheeted but flagged for review/gap because it comes from editorial/blog source. | Add “based on reviewed sources” or leave for human check. |
| CTA: Unlimit is built to accept payments and pay out sellers across LATAM, APAC, Africa, India, and Europe | UNLMT-03, UNLMT-19 | PARTIAL | Broad “built to” and region list partly supported, but Europe is not specifically cited in the CTA. | Change “built to” to “supports” and cite region-specific IDs or remove Europe. |

---

## Unsupported Claims

1. **“where many global providers don’t”**  
   Unsupported because the fact sheet compares Unlimit and Adyen, not “many global providers.”  
   **Recommended action:** Delete.

2. **“both providers serve you well” for Europe and North America**  
   The fact sheet supports Adyen’s EU/North America coverage and Unlimit’s broad location/currency claims, but it does not directly establish equivalent EU/North America marketplace suitability.  
   **Recommended action:** Soften to: “both may be viable, depending on exact seller/payment needs.”

3. **“Both give you instant-payout options”**  
   Adyen’s instant/cashout options are supported. Unlimit’s “instant” language is flagged for human review and lacks SLA detail.  
   **Recommended action:** Change to: “Both reference fast or instant payout capabilities, but Unlimit’s exact SLA should be confirmed.”

4. **“where it’s hard to get”**  
   This appears in “Broad global reach where it’s hard to get.” The fact sheet supports emerging-market coverage, not difficulty of access.  
   **Recommended action:** Replace with “in listed emerging-market regions.”

5. **“top-tier security baseline”**  
   PCI DSS Level 1 supports strong PCI positioning, but “security baseline” can imply broader security posture.  
   **Recommended action:** Replace with “PCI DSS Level 1 security baseline.”

6. **CTA: “Europe” in the regional list**  
   The CTA says Unlimit supports LATAM, APAC, Africa, India, and Europe, but the CTA only cites 200+ locations and single integration, not a specific Europe fact ID.  
   **Recommended action:** Add the relevant fact ID if available, or remove “Europe” from the CTA list.

---

## Risk Language Flags

| Phrase | Why risky | Safer alternative |
|---|---|---|
| “Which is better” | Fine for SEO, but absolute-sounding. Needs the page to answer “better for whom?” | “Which is better for your seller base?” |
| “global coverage” | “Global” can imply comprehensive worldwide coverage. | “regional coverage” or “cross-border coverage” |
| “stronger fit” | Acceptable marketing framing, but should remain conditional. | “stronger fit for seller bases in the listed regions” |
| “many global providers don’t” | Unsupported competitor/category claim. | Delete. |
| “better match for a globally distributed seller base” | Too broad; fact sheet supports specific regions. | “better match for seller bases across LATAM, Africa, India, and much of APAC” |
| “deep marketplace tooling” | Subjective; supported only indirectly. | “well-documented marketplace tooling” |
| “built for that job” | Implies product intent beyond facts. | “well aligned with that use case” |
| “serve you well” | Vague performance/suitability claim. | “may both be viable” |
| “both give you instant-payout options” | Unlimit instant timing lacks SLA and is flagged. | “both reference fast/instant payout capabilities; confirm SLA” |
| “well covered” | Subjective adequacy claim. | “both list major methods including…” |
| “top-tier security standards” | Could imply broader security/compliance than PCI. | “PCI DSS Level 1 certification” |
| “where it’s hard to get” | Unsupported market difficulty claim. | “across the listed emerging-market regions” |
| “seamless” | Not present — good. | No action. |
| “guaranteed / always / never / lowest fees / no risk” | Not present — good. | No action. |

---

## Competitor Fairness Check

Mostly fair. The draft gives Adyen a credible concession section, names supported strengths, and avoids the weakest Tier 3 “Adyen is too big/expensive/complex” angle. Good.

Issues to fix:

- **“Adyen is concentrated in EU/North America and parts of APAC”** is supported by the 8 formal acquiring regions, but be careful not to imply Adyen has no other payment capabilities outside those regions unless the sentence stays specific to formal acquiring.  
  **Action:** Keep “formal acquiring regions” close to the claim.

- **“Adyen’s formal acquiring regions don’t include LATAM or Africa”** is supported by COMP-03 and GAP-08.  
  **Action:** Fine as written.

- **The draft does not weaponize lack of public Unlimit customer names.** It says none were found in reviewed sources and recommends requesting references, which is fair.  
  **Action:** Keep.

- **The draft avoids hard claims from COMP-14, COMP-22, COMP-23, COMP-04, and COMP-06.** Good. The final page’s own self-check says these were deliberately omitted.  
  **Action:** Keep omitted.

---

## Missing Fact IDs

I did not see major body claims without IDs, but these areas need attention:

1. **Metadata**
   - SEO title: “Which Is Better?” has no ID.
   - Meta description: “global coverage” has no ID.
   - This is not necessarily fatal, but metadata should be reviewed as claim-bearing copy.

2. **Section headings**
   - “Which provider covers more of the markets where my sellers actually are?” implies a comparison. Supported by the section, but the heading itself has no ID.
   - “Why choose Unlimit?” is marketing framing, not a factual claim. Fine.

3. **Buyer takeaways**
   - Several takeaway sentences summarize facts without their own IDs, relying on the paragraph/table above. This is acceptable editorially, but for strict review you may want IDs at the end of takeaway sentences too.

4. **CTA**
   - The CTA includes regional and “single integration” claims with IDs, but “Europe” needs either a specific fact ID or deletion.

---

## Final Editor Checklist

### Facts to verify manually

- `UNLMT-10`: Confirm whether “instant” / “real-time” payout language can be used, and under what conditions. The fact sheet explicitly says no SLA was found.
- `UNLMT-20`: Confirm whether semi-automated KYB/KYC should be used in body copy or kept in gaps only. It is marked `NEEDS_HUMAN_REVIEW`.
- `UNLMT-11`: Confirm split-payment details, since the fact sheet notes the source is editorial/blog, not dedicated API documentation.

### Claims to delete or soften

- Delete “where many global providers don’t.”
- Replace “both give you instant-payout options” with SLA-safe wording.
- Replace “where it’s hard to get.”
- Soften “built for that job.”
- Tighten “globally distributed seller base” to the specific regions supported by the fact sheet.

### Metadata issues

- SEO title is fine, but “Which Is Better?” should be understood as conditional, not absolute.
- Meta description’s “global coverage” is a little broad. Better: “regional coverage” or “marketplace coverage.”
- Slug is fine.

### FAQ/schema issues

- FAQ copy is mostly safe.
- The FAQ answer “Do both providers support split payments?” should be reviewed because Unlimit’s split-payment fact is approved only with a known documentation gap.
- The pricing FAQ is good: it avoids inventing Unlimit pricing and correctly frames direct enquiry.

### Final go/no-go recommendation

**Go after light edits.** This is not “ready to publish,” but it is close. The draft successfully positions Unlimit as the better choice without inventing hard claims. The risky bits are mostly overconfident connective tissue, not factual fabrication.