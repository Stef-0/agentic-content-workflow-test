I scoped this very narrowly, but not entirely on purpose. My initial plan was to use the LLM to help me think through what belonged in the MVP and what should wait, but instead of helping design the tool, it more or less built the core version I had already described. Since I was already over the three-hour limit by then, I kept it.

The deliberate trade-offs were these: I only made it work for .md and .docx, because those were the only formats I actually used in the repo; I treated HTTP 200 as the definition of "pass" and I made sure it could read hyperlinked text, not just bare URLs.

With another two hours, I'd add more supported file types, a --print flag to dump results to a file, and handling for trickier edge cases like redirects or soft-404 pages. The main upgrade, though, would be turning it into a source-matching tool that checks not just whether a page is live, but whether the stated claim actually appears on it. 



 