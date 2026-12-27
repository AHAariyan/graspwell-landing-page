#!/usr/bin/env python3
"""Rebuild the FAQPage JSON-LD in index.html from the visible FAQ (<details> inside .faq).
Run after any FAQ edit:  python3 tools/faq_jsonld.py      Check only:  python3 tools/faq_jsonld.py --check"""
import html, json, pathlib, re, sys

page = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
src = page.read_text()
faq = src[src.index('<div class="faq">'):]
pairs = re.findall(r'<summary>(.*?)</summary>\s*<p>(.*?)</p>', faq, re.S)
text = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
data = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in pairs]}
block = '<script type="application/ld+json" id="ld-faq">\n' + json.dumps(data, indent=2, ensure_ascii=False) + '\n</script>\n'
new = re.sub(r'(<!-- FAQ_JSONLD_START.*?-->\n).*?(<!-- FAQ_JSONLD_END -->)', lambda m: m.group(1) + block + m.group(2), src, flags=re.S)
if '--check' in sys.argv:
    sys.exit(0 if new == src else 'FAQ JSON-LD is out of date: run python3 tools/faq_jsonld.py')
page.write_text(new)
print(f'{len(pairs)} questions written')
