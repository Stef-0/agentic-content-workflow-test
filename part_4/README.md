# linkcheck.py
 
A small utility for the content team: point it at a finished draft and it pulls
out every citation URL — including ones hidden behind hyperlinked text — and
tells you which still resolve.
 
## Usage
 
```bash
pip install requests          # only external dependency
python linkcheck.py draft.md
python linkcheck.py article.docx
```
 
Output is a console list: a green ✓ for links returning HTTP 200, a red ✗ plus
the status code (or error type) for everything else, and a one-line tally.
 
## What it handles
 
- **Markdown / plain text** (`.md`, `.txt`): inline `[text](url)` links and bare URLs.
- **Word** (`.docx`): hyperlinked text (where the URL lives in the relationships
  file, not the visible text) *and* bare URLs typed into the body.
- Strips trailing punctuation that clings to URLs in prose, de-dupes, and falls
  back from HEAD to GET for servers that reject HEAD requests.