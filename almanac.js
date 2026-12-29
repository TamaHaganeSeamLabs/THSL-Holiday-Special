/* The Rasputian calendar. One calendar for the whole yard, kept in step with the one in founding-document.md.
   Calendar by SD Pixie Rapp. Written out by Sextant (THSL). It goes by the clock on whoever's reading it, and it saves nothing.
   almanac(date) gives back { now, next }. now.day means today has its own name; now.kind is 'day', 'season' or 'plain'.
   Any element with data-almanac gets filled in. */
(() => {
  const at = (y, m, d) => new Date(y, m - 1, d), add = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
  const easter = y => { const a = y % 19, b = y / 100 | 0, c = y % 100, h = (19 * a + b - (b / 4 | 0) - ((b - ((b + 8) / 25 | 0) + 1) / 3 | 0) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * (c / 4 | 0) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, k = h + l - 7 * m + 114; return at(y, k / 31 | 0, k % 31 + 1); };
  const nth = (y, m, wd, n) => at(y, m, 1 + (wd - at(y, m, 1).getDay() + 7) % 7 + 7 * (n - 1));
  const days = y => [
    [at(y, 2, 2), 'The Bear Looks Out', 'Leave him alone. He is only checking.'],
    [easter(y), 'Zombie Day', 'Put up the zombies. Hold the Toe Hunt. Pull apart the cake.'],
    [nth(y, 5, 6, 2), 'Justin Uff’s Day', 'Put food out for the carrier.'],
    [nth(y, 11, 4, 4), 'The Setting Aside of the Neck', 'Fry one turkey neck. Freeze it. Tell no one why.'],
    [at(y, 12, 22), 'King Kham’s Day', 'Give somebody brand new socks, still in the package.'],
    [at(y, 12, 24), 'Sock Deadline', 'Put on something new before the Cat checks.'],
    [at(y, 12, 25), 'That other Rasputin’s birthday', 'Celebrate as usual, or don’t.'],
    [at(y, 12, 26), 'The Feast of Stephen', 'There’s a hymn.'],
    [at(y, 12, 29), 'Coat Night', 'Build the Tree, coat it and freeze it. Or flip him over.'],
    [at(y, 12, 30), 'Rasputane', 'Thaw the Tree. Sing the hymn. Set out pastries and wine at bedtime.'],
    [at(y, 12, 31), 'The Checking of the Plate', 'See whether he lived. Accept that you cannot tell.']];
  const seasons = y => [ // first day, last day. A 1 on the end means it isn't in the founding document's table, so it doesn't count as upcoming
    [at(y, 1, 1), at(y, 2, 1), 'Rasputintide', 'Rolls may be served at any time.'],
    [add(easter(y), -46), add(easter(y), -1), 'Lent', 'Fish. The Bear wants fish.'],
    [at(y, 6, 1), at(y, 8, 31), 'Barbecue season', 'Ask a church. Everybody brings a meat.', 1],
    [at(y, 9, 1), at(y, 9, 30), 'Hunger Action Month', 'Your food bank’s probably doing something.', 1]];
  const almanac = (d = new Date()) => {
    const y = d.getFullYear(), t = at(y, d.getMonth() + 1, d.getDate()), same = x => x - t === 0;
    const day = days(y).find(x => same(x[0])), s = seasons(y).find(x => t >= x[0] && t <= x[1]);
    const now = day ? { kind: 'day', day: true, name: day[1], what: day[2] } : s ? { kind: 'season', name: s[2], what: s[3] }
      : { kind: 'plain', name: 'It’s the holiday', what: 'Today hasn’t got its own name. People are still hungry, so it counts.' };
    const n = [y, y + 1].flatMap(k => days(k).concat(seasons(k).filter(s => !s[4]).map(s => [s[0], s[2]]))).sort((a, b) => a[0] - b[0]).find(x => x[0] > t);
    return { now, easter: easter(y), next: { date: n[0], name: n[1], tomorrow: same(add(n[0], -1)) } };
  };
  window.almanac = almanac;
  const fill = () => document.querySelectorAll('[data-almanac]').forEach(el => {
    const d = new Date(), a = almanac(d), mk = (tag, cls, text) => { const e = document.createElement(tag); e.className = cls; e.textContent = text; return e; };
    const page = mk('span', 'leaf', ''), txt = mk('span', 'txt', '');
    page.append(mk('span', 'mon', d.toLocaleDateString('en-US', { month: 'short' })), mk('span', 'num', d.getDate()));
    const when = a.next.tomorrow ? 'tomorrow' : a.next.date.toLocaleDateString('en-US', { month: 'long', day: 'numeric' });
    txt.append(mk('b', '', a.now.name), mk('span', '', a.now.what));
    const up = mk('span', 'up', ''), name = mk('span', 'nx', ''), arrow = mk('span', 'arrow', '');
    arrow.setAttribute('aria-hidden', 'true');
    arrow.innerHTML = '<svg viewBox="0 0 34 16" width="34" height="16"><path fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" d="M2 8h28M23 2l7 6-7 6"/></svg>';
    name.append(mk('b', '', a.next.name), ' ', mk('span', 'when', when)); up.append(mk('span', 'lab', 'Upcoming'), arrow, name);
    const mid = mk('span', 'mid', ''); mid.append(page, txt);
    el.replaceChildren(mk('span', 'top', 'The Rasputian Calendar'), mid, up); el.hidden = false;
  });
  const css = document.createElement('style');
  css.textContent = `[data-almanac]{display:block;background:#fff3dc;color:#1c1530;border-radius:14px;overflow:hidden;box-shadow:0 6px 0 #0004;text-decoration:none;font-weight:400;font-size:16px;line-height:1.35}
[data-almanac][hidden]{display:none}[data-almanac]:focus-visible{outline:3px solid #ffc93c;outline-offset:3px}a[data-almanac]:hover{background:#ffeec4}
[data-almanac] .top{display:block;background:#b3202c;color:#fff;font:400 17px/1.2 "Bowlby One",Impact,sans-serif;padding:10px 18px 9px}
[data-almanac] .mid{display:flex;gap:16px;align-items:center;padding:14px 18px 14px 16px}
[data-almanac] .leaf{flex:none;width:62px;border-radius:9px;overflow:hidden;background:#fff;text-align:center;box-shadow:0 0 0 2px #1c1530}
[data-almanac] .mon{display:block;background:#1c1530;color:#fff;font:800 14px/24px Overpass,sans-serif}
[data-almanac] .num{display:block;font:400 28px/42px "Bowlby One",Impact,sans-serif}
[data-almanac] .txt{min-width:0}[data-almanac] .txt>*{display:block}[data-almanac] .txt b{font-weight:800;font-size:19px;line-height:1.25}
[data-almanac] .up{display:flex;align-items:center;gap:10px;padding:11px 18px 10px 16px;background:#ffc93c}
[data-almanac] .lab{font-weight:800}[data-almanac] .arrow{flex:none;display:flex}[data-almanac] .nx{min-width:0}[data-almanac] .nx b{font-weight:800}[data-almanac] .when{white-space:nowrap}`;
  document.head.append(css);
  fill(); addEventListener('visibilitychange', () => { if (!document.hidden) fill(); }); // left open overnight
})();
