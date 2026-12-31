"""Checks log.csv and writes the month map into README.md. Run it after you add a line: python3 whos-eating/build.py"""
import csv, pathlib, re, sys
here = pathlib.Path(__file__).parent
M = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
KINDS = {'plate': 'food gets handed out', 'some': 'food gets handed out, but only to some people', 'give': 'people are supposed to give', 'drive': 'food gets collected', 'feast': 'people eat this', 'day': 'it gets talked about'}
STATUS = {'checked', 'part checked', 'lead'}
rows = list(csv.DictReader(open(here / 'log.csv', encoding='utf-8')))
bad = []
for i, r in enumerate(rows, 2):
    if None in r or None in r.values(): bad.append(f'line {i}: wrong number of columns'); continue
    if r['kind'] not in KINDS: bad.append(f"line {i}: kind {r['kind']!r}")
    if r['status'] not in STATUS: bad.append(f"line {i}: status {r['status']!r}")
    if r['status'] != 'lead' and not r['source'].startswith(('http', '../')): bad.append(f'line {i}: needs a source')
    if not r['plain']: bad.append(f'line {i}: say what it is')
    for m in r['months'].split(): 
        if m not in M: bad.append(f'line {i}: month {m!r}')
if len({r['name'] for r in rows}) != len(rows): bad.append('same name twice')
if bad: sys.exit('\n'.join(bad))
out = ['| | United States | Everywhere else |', '| --- | --- | --- |']
tag = lambda r: ('**' + r['name'] + '**' if r['kind'] == 'plate' else r['name']) + (' (only some people)' if r['kind'] == 'some' else '') + (' (lead)' if r['status'] == 'lead' else '')
yr = [r for r in rows if len(r['months'].split()) == 12]
out.append(f"| All year | {', '.join(tag(r) for r in yr if 'United States' in r['where'])} | {', '.join(tag(r) for r in yr if r['where'] != 'United States')} |")
for m in M:
    here_m = [r for r in rows if m in r['months'].split() and r not in yr]
    us = [tag(r) for r in here_m if 'United States' in r['where']]
    el = [tag(r) for r in here_m if r['where'] != 'United States']
    out.append(f"| {m} | {', '.join(us) or '—'} | {', '.join(el) or '—'} |")
p = here / 'README.md'; t = p.read_text(encoding='utf-8')
t = re.sub(r'(?s)(<!-- map -->\n).*?(\n<!-- /map -->)', lambda k: k[1] + '\n'.join(out) + k[2], t)
p.write_text(t, encoding='utf-8')
n = lambda s: sum(r['status'] == s for r in rows)
print(len(rows), 'lines:', n('checked'), 'checked,', n('part checked'), 'part checked,', n('lead'), 'leads')
print({m: sum(m in r['months'].split() and r['kind'] == 'plate' and r['status'] != 'lead' and 'United States' in r['where'] for r in rows) for m in M})
