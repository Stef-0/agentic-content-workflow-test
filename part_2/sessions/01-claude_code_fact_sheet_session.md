# Session Record: Fact Sheet Builder — Unlimit vs. Adyen (Marketplace Payments)

**Date:** 2026-05-24  
**Model:** Claude Sonnet 4.6 (claude-sonnet-4-6)  
**Working directory:** `/Users/stefanorlic/llm-stuff/Unlimit test task/v2`

---

## Turn 1

### User prompt

> Run the prompt file 01-fact_sheet_builder located in the part_2/pipeline folder. Write your output to the part_2 folder as 01-fact_sheet. While running the prompt, if you cannot retrieve or access a URL, make sure to use the --chrome flag to access the browser directly.

### Assistant actions and reply

Read the prompt file at `part_2/pipeline/01-fact_sheet_builder.md`.

**Inputs extracted from the prompt file:**
- Competitor name: Adyen
- Comparison topic: Unlimit vs. Adyen for marketplace payments
- Target buyer: (not provided)
- Seed URLs: (not provided)

**Research conducted — pages fetched and read in session:**

| URL | Outcome |
|---|---|
| https://www.unlimit.com | Success |
| https://www.adyen.com/platform-payments | Success |
| https://www.unlimit.com/solutions/marketplace-payments/ | 404 — not found |
| https://www.adyen.com/pricing | Success |
| https://www.unlimit.com/blog/places-to-sell-the-guide-to-online-marketplaces/ | Success |
| https://www.sharetribe.com/academy/marketplace-payments/adyen-for-platforms-overview/ | Success |
| https://www.unlimit.com/payment-processing/ | Success |
| https://docs.adyen.com/platforms/ | Success |
| https://www.unlimit.com/pricing/ | 404 — not found |
| https://www.adyen.com/knowledge-hub/platforms-onboarding-made-easy | Partial (no article body) |
| https://www.unlimit.com/solutions/ | 404 — not found |
| https://docs.adyen.com/platforms/onboarding-and-verification/ | 404 — not found |
| https://www.unlimit.com/payouts/ | Success |
| https://www.unlimit.com/payment-methods/ | Success |
| https://docs.adyen.com/platforms/online-payments/split-transactions | Success |
| https://www.unlimit.com/en-afr/payouts/ | Success |
| https://docs.adyen.com/platforms/settle-funds/pass-through-settlement | Success |
| https://www.unlimit.com/en-lat/payouts/ | Success |
| https://docs.adyen.com/platforms/quickstart-guide/payouts | Success |
| https://www.unlimit.com/about/ | 404 — not found |
| https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines | Success |
| https://www.unlimit.com/developers/ | 404 — not found |
| https://docs.adyen.com/get-started-with-adyen/application-requirements | Success |
| https://www.unlimit.com/baas/ | 404 — not found |
| https://www.unlimit.com/blog/payments/best-payment-gateways-in-india-top-5-in-2026/ | Success |
| https://thepaypers.com/payments/company-information/unlimit | Success |
| https://www.adyen.com/licenses | Success |
| https://www.adyen.com/knowledge-hub/adyen-banking-license | Success |
| https://www.adyen.com/licenses/emea | Success |
| https://intercom.help/valpay-partner/en/articles/11667440-adyen-supported-countries-regions-by-product | Success |
| https://docs.adyen.com/platforms | Success |
| https://supportedcountries.com/adyen-supported-countries/ | Success |
| https://www.unlimit.com/blog/press-release/unlimit-secures-principal-membership-with-mastercard-and-visa-in-peru-expanding-its-presence-in-latin-america/ | Success |
| https://www.unlimit.com/blog/press-release/unlimit-secures-online-payment-aggregator-license-in-india-and-launches-operations-in-the-region/ | Success |
| https://docs.adyen.com/platforms/payment-methods | Success |
| https://www.embed.co/blog/adyen-alternatives-for-mid-market-saas-platforms-the-complete-2025-guide | Success |
| https://integration.unlimit.com/ | Partial (no content body) |
| https://www.velmie.com/unlimit | Success |
| https://www.popularfintech.com/p/adyen-for-platforms | Success |
| https://todapay.com/blog/adyen-fees-in-2026-the-true-cost-for-high-volume-merchants | Success |
| https://docs.adyen.com/platforms/online-payments/ | Success |
| https://docs.adyen.com/platforms/online-payments/transaction-fees | Success |
| https://docs.adyen.com/platforms/compliance-financial-products/pricing-and-eligibility | Success |
| https://www.trustradius.com/products/unlimit/pricing | 403 — forbidden |
| https://www.g2.com/products/unlimit/reviews | 403 — forbidden |
| https://www.trustpilot.com/review/www.unlimit.com | 403 — forbidden |
| https://www.rebilly.com/gateways/unlimit | Success |
| https://docs.adyen.com/platforms/pricing-and-eligibility | 404 — not found |
| https://www.unlimit.com/blog/payments/how-to-accept-payments-online-for-your-business/ | Success |

**Web searches performed:**
1. `Unlimit marketplace payments features coverage fees 2025 2026`
2. `Adyen marketplace payments platform for platforms features fees 2025 2026`
3. `site:unlimit.com marketplace payments`
4. `Adyen for Platforms onboarding requirements minimum volume merchant threshold 2025`
5. `Unlimit payment gateway marketplace split payments API integration documentation 2024`
6. `Adyen for Platforms minimum processing volume requirements enterprise SMB 2024 2025`
7. `Adyen regulatory licenses EMI acquiring license countries 2024`
8. `Unlimit payouts marketplace supported countries regions coverage 2024 2025`
9. `Adyen for Platforms split payments settlement timeline payout timing T+2 2024 2025`
10. `Adyen for Platforms "250 payment methods" OR "150+ currencies" OR "45 markets" specification 2024`
11. `Unlimit "local licenses" countries number "90 regions" OR "200 locations" marketplace payments 2024`
12. `Adyen for Platforms acquiring regions countries supported marketplace payments 2024 2025`
13. `Unlimit payment gateway compliance PCI DSS license EMI regulated markets 2024`
14. `"Unlimit" payment gateway "marketplace" OR "platform" target customers review 2024`
15. `Unlimit target customer size SMB enterprise mid-market onboarding requirements 2024 2025`
16. `Unlimit API integration developer documentation support onboarding time 2024`

**Output file written:** `part_2/01-fact_sheet.md`

**Reply summary:**

The fact sheet was produced following the rules in the prompt file:

- **10 buyer questions** covering: geographic regions, split payment features, pricing/fees, payment methods, onboarding/KYC, compliance certifications, API integration complexity, payout/settlement options, volume tier targeting, and named marketplace customers.

- **48 sourced facts** in a structured table:
  - 23 Unlimit facts (`UNLMT-01` through `UNLMT-23`)
  - 25 Adyen facts (`COMP-01` through `COMP-30`, with some NEEDS_HUMAN_REVIEW)
  - 2 neutral/market facts (`MKT-01`, `MKT-02`)
  - Each fact includes: id, company, claim, value, evidence_snippet, source_url, source_date, captured_on, source_tier, confidence, status

- **Comparison table** across 17 dimensions using only `APPROVED_FOR_USE` facts, including: geographic coverage, payment method count, currency support, split payment capability, payout options, settlement timeline, transaction fees, minimum monthly commitment, PCI DSS, compliance, regulatory licenses, integration complexity, onboarding KYC, embedded finance products, volume tier, named customers, and embedded finance ecosystem.

- **10 documented gaps** (`GAP-01` through `GAP-10`):
  - GAP-01: Unlimit split payment API documentation not publicly accessible
  - GAP-02: Unlimit transaction fees not publicly disclosed
  - GAP-03: Unlimit payout SLA/settlement timing not specified
  - GAP-04: Adyen minimum monthly invoice not confirmed from Tier 1 source
  - GAP-05: Adyen integration time/cost from single Tier 3 source only
  - GAP-06: Unlimit GDPR compliance status not found
  - GAP-07: No named marketplace customers found on Unlimit's official pages
  - GAP-08: Adyen Platforms coverage gaps in LATAM, Africa, and most of Southeast Asia
  - GAP-09: Unlimit onboarding language/country count not found
  - GAP-10: Adyen Platforms payout currencies list not confirmed in session

**Key finding surfaced:** Unlimit has broader emerging-market geographic reach (Africa, broader LATAM/APAC, India) and no stated volume minimum, while Adyen offers more granular split-payment API documentation (13 split types), named enterprise marketplace clients (eBay, Uber, Airbnb), and transparent per-transaction pricing — but targets high-volume platforms (€20M+ annually, per Tier 3 source).

---

## Turn 2

### User prompt

> record this session (my prompts and your replies) in a file named "01-claude_code_fact_sheet_session"

### Assistant actions and reply

Wrote this session record to `part_2/01-claude_code_fact_sheet_session.md`.
