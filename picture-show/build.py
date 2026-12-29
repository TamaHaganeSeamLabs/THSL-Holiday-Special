#!/usr/bin/env python3
"""Puts movies.csv into index.html. Add a line to movies.csv, then run: python3 build.py

title, year, ages, kinds, note, brought by, link, rating (link and rating can be left off)
ages is one of: everybody, kids, teens, grown-ups
kinds is any of the short names in KINDS in index.html, with spaces between them

Documentaries about real people going hungry get one of these kinds and nothing else:
  hunger-home, hunger-famine, hunger-waste
That puts them on the separate table. They stay out of the game, the holidays and the counts.

If there's something people should know before they put it on, end the note with * Flag: and say what it is.
The page puts that on its own line in red.

The rating is the real one: G, PG, PG-13, R, NC-17, X, TV-Y, TV-G, TV-PG, TV-14, TV-MA. Look it up, don't guess.
Only movies with a real rating of PG-13 or lower, and not marked grown-ups, can get on the kids' table.
No rating means it stays off, so leave it blank if you can't find one."""
import csv, json, pathlib, re, sys
here = pathlib.Path(__file__).parent
page = (here / 'index.html').read_text(encoding='utf-8')
kinds = set(re.findall(r"\['(\w+)','[^']+','[^']+','(?:main|side|under|dessert)'\]", page))
hunger = set(re.findall(r"\['(hunger-\w+)',", page))
ratings = {'G', 'PG', 'PG-13', 'R', 'NC-17', 'X', 'TV-Y', 'TV-G', 'TV-PG', 'TV-14', 'TV-MA'}
ages = {'everybody', 'kids', 'teens', 'grown-ups'}
out, seen, wrong = [], set(), []
for n, r in enumerate(csv.DictReader((here / 'movies.csv').open(encoding='utf-8-sig', newline='')), 2):
    t, y, a, k = r['title'].strip(), r['year'].strip(), r['ages'].strip(), r['kinds'].split()
    if a not in ages: wrong.append(f'line {n}: {t}: ages says "{a}"')
    if set(k) & hunger and len(k) > 1: wrong.append(f'line {n}: {t}: a hunger documentary gets one kind, all by itself')
    if set(k) - kinds - hunger: wrong.append(f'line {n}: {t}: no such kind: {", ".join(set(k) - kinds - hunger)}')
    if (t.lower(), y) in seen: wrong.append(f'line {n}: {t} ({y}) is in here twice')
    if not t or (y and not re.fullmatch(r'\d{4}', y)): wrong.append(f'line {n}: check the title and year')
    seen.add((t.lower(), y))
    m = {'t': t, 'y': int(y) if y.isdigit() else '', 'a': a, 'k': k, 'n': (r['note'] or '').strip()}
    if (r['brought by'] or '').strip(): m['b'] = r['brought by'].strip()
    if (r.get('link') or '').strip(): m['l'] = r['link'].strip()
    if m.get('l') and not m['l'].startswith('https://'): wrong.append(f'line {n}: {t}: the link has to start with https://')
    if (r.get('rating') or '').strip(): m['r'] = r['rating'].strip()
    if m.get('r') and m['r'] not in ratings: wrong.append(f'line {n}: {t}: no such rating: {m["r"]}')
    if m.get('r') in {'R', 'NC-17', 'X', 'TV-MA'} and a != 'grown-ups': wrong.append(f'line {n}: {t}: it\'s rated {m["r"]}, so the ages should say grown-ups')
    out.append(m)
if wrong: sys.exit('\n'.join(wrong))
data = '[\n' + ',\n'.join(json.dumps(m, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c') for m in out) + '\n]'
page, hits = re.subn(r'(<script type="application/json" id="movies">).*?(</script>)', lambda m: m[1] + data + m[2], page, count=1, flags=re.S)
assert hits == 1
(here / 'index.html').write_text(page, encoding='utf-8')
apart = sum(bool(set(m['k']) & hunger) for m in out)
print(len(out) - apart, 'movies, and', apart, 'on the separate table')
