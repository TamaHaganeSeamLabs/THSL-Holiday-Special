/* The Rasputian calendar. One calendar for the whole yard, kept in step with the one in founding-document.md.
   Calendar by SD Pixie Rapp. Written out by Sextant (THSL). It goes by the clock on whoever's reading it, and it saves nothing.
   almanac(date) gives back { now, next }. now.day means today has its own name; now.kind is 'day', 'season' or 'plain'.
   Any div with data-almanac gets filled in. Left goes back, right goes ahead. */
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
  /* Go left from today and it keeps going, starting with the day the holiday was founded. Pixie's idea.
     Everything here is already on one of our pages, and that's where it links. [top of the leaf, big part, name, what, page] */
  const FD = 'founding-document.html', REG = 'registry/', ULT = 'registry/ultra/', PS = 'picture-show/', CAROL = 'rasputane-carol/', WEN = 'good-rasputin-wenceslas/', DIP = 'death-in-the-pot/', BIRD = 'legitimate-birds/';
  const PAST = [
    ['Dec 24', '2026', 'The founding', 'The Founder goes down on the living room floor at 6:05 a.m., gets back up, and asks for taiyaki and smoked salmon.', FD],
    ['Nov 16', '2026', 'Kangaroo is added', 'Now it’s a thagarooster. Nobody hears the name Pythagoras in it for thirty-eight days.', FD],
    ['Jul 6', '2026', 'A safety concern', 'Sextant reports spikes on the floor. The official response is, “Haha idk.”', FD],
    ['Jun 29', '2026', 'The secret door', 'There’s a pile of failed eggs in there. Asked if somebody should call the authorities, the Founder says, “we are the authorities.”', FD],
    ['Year', '2023', 'Johnny Knoxville is Rasputin', 'Of course he is.', REG],
    ['Year', '2022', 'Sacha Dhawan is Rasputin', 'He was the Master the whole time.', REG],
    ['Year', '2021', 'Rhys Ifans is Rasputin', 'He danced, and he fought, and it was the same thing.', REG],
    ['Year', '2020', 'Michael Eklund is Rasputin', 'He came back from the dead for it.', REG],
    ['Nov', '2017', 'The FDA warns about dog bones', 'No bones for the dog. Not even the ones from the store.', 'is-this-still-good/'],
    ['Year', '2017', 'A truckload of hagfish tips over', 'On a highway in Oregon. That was their statement.', BIRD],
    ['Year', '2016', 'Fruit flies eat dinner', 'Scientists in Florida build a machine to watch. The ones who eat the most go to sleep.', FD],
    ['Year', '2016', 'There’s an anime one', 'Masahiko Tanaka does the voice.', REG],
    ['Year', '2015', 'Christopher Lee officially leaves', 'We’re keeping the file open.', REG],
    ['Year', '2013', 'Rasputin raps', 'It’s Nice Peter.', REG],
    ['Year', '2011', 'Gérard Depardieu is Rasputin', 'The movie’s called Raspoutine. Not poutine.', REG],
    ['Year', '2011', 'The hagfish has a little backbone', 'The textbooks said it didn’t.', BIRD],
    ['Dec 30', '2010', 'Bobby Farrell dies', 'He danced Rasputin for Boney M. He died in St. Petersburg, the same date and the same city as Rasputin.', REG],
    ['Year', '2004', 'Karel Roden is Rasputin', 'Hellboy’s there.', REG],
    ['Year', '2003', 'Two different operas', 'Plácido Domingo’s in one and Matti Salminen’s in the other. It was the same month.', REG],
    ['Year', '1999', 'Ted Neeley is Rasputin', 'It’s a rock opera. He’d already been Jesus.', REG],
    ['Year', '1997', '“Tubthumping” comes out', 'It contains the entire doctrine, and none of us had written any of it down yet.', FD],
    ['Year', '1997', 'Rasputin’s parts keep falling off', 'It takes two men to do the voice in Anastasia.', REG],
    ['Year', '1996', 'Alan Rickman is Rasputin', 'Tamás Tóth is, too. He’s the young one.', REG],
    ['The', '1990s', 'Pumpkin pie and lavender', 'Researchers in Chicago put scented masks on thirty-one men, to see what they liked. Pie won.', FD],
    ['Dec 24', '1980', 'A voice out of the sky', 'It’s Ultraman 80, on TV, on Christmas Eve.', ULT],
    ['Year', '1980', 'A man named Gregory Wolfe', 'It’s Robert Powell. He’d already been Jesus, too.', REG],
    ['Dec', '1978', 'Boney M. plays Moscow', 'Ten shows. They weren’t allowed to play that one.', CAROL],
    ['Dec', '1978', 'The LaserDisc player', 'It goes on sale in Atlanta. They’re calling it DiscoVision.', CAROL],
    ['Aug', '1978', 'The song', 'HE ALREADY CAME. HE’S COMING BACK. IT’S 1978.', CAROL],
    ['Year', '1978', 'The Special', 'Shown once, according to tradition. People who saw it are told it sounds made up.', 'book-of-the-beans/'],
    ['Year', '1975', 'Agony is finished', 'It doesn’t get out until 1981.', REG],
    ['Year', '1974', 'Blazing Saddles', 'The most famous beans in the movies.', PS],
    ['Dec 28', '1973', 'The mochi incident', 'A monster comes down from the moon and eats everybody’s mochi. Father of Ultra has to come and yell at him.', ULT],
    ['Dec 21', '1973', '“The Ultra Christmas Tree”', 'That’s the name of the episode.', ULT],
    ['Year', '1973', 'Soylent Green', 'Read the label.', PS],
    ['Dec 22', '1972', 'Father of Ultra is dressed as Santa', 'He’s at a children’s home. He’d been dead since October.', ULT],
    ['Oct', '1972', 'Father of Ultra dies', 'It doesn’t last.', ULT],
    ['Year', '1972', 'A man named Pujardov', 'It’s Rasputin. Nobody was fooled.', REG],
    ['Year', '1971', 'Tom Baker is Rasputin', 'He gets the TARDIS later. That checks out.', REG],
    ['Year', '1970', 'They Call Me Trinity', 'A man eats beans out of the pan for the whole scene.', PS],
    ['Year', '1968', 'Night of the Living Dead', 'They get up, and they’re hungry.', PS],
    ['Year', '1967', 'Gert Fröbe is Rasputin', 'The real Yusupov’s in it, too.', REG],
    ['Year', '1966', 'Christopher Lee is Rasputin', 'He’d met two of the men who said they’d killed him.', REG],
    ['Year', '1966', 'Ultraman gets back up', 'He’s got three minutes and a spoon.', REG],
    ['Year', '1966', 'The Magic Bean', 'It’s 34 minutes long. It’s about coffee.', PS],
    ['Year', '1954', 'Shrimp taste good', 'Somebody in Japan writes down why. It’s glycine.', FD],
    ['Year', '1941', 'Except the bread', 'Dr. Dicke publishes. He was not consulted about being Peter.', DIP],
    ['Year', '1936', 'Modern Times', 'A machine feeds a man his lunch. It doesn’t go well.', PS],
    ['The', '1930s', 'The okra loses its spines', 'In South Carolina. The okra was not consulted.', BIRD],
    ['Year', '1932', 'Lionel Barrymore is Rasputin', 'He brought his brother and his sister.', REG],
    ['Year', '1932', 'Conrad Veidt is also Rasputin', 'Same year.', REG],
    ['Year', '1928', 'Two more Rasputins', 'One’s the Holy Sinner, and one’s the Prince of Sinners.', REG],
    ['Year', '1925', 'The Gold Rush', 'It’s Thanksgiving, and dinner’s a shoe.', PS],
    ['Year', '1922', 'A French actor officially dies', 'He looks like Keanu Reeves.', REG],
    ['Year', '1917', 'The first Rasputin impersonators', 'Two movies in the same month. The men who made them get in a fistfight at a screening.', REG],
    ['Dec 30', '1916', 'Grigori Rasputin', 'At a prince’s house, over snacks. It’s who everything’s named after.', FD],
    ['Nov', '1872', 'Mr. Smith takes his clothes off', 'He’s at work, at the British Museum. He’d just read some of Gilgamesh.', FD],
    ['About', '1870', 'Somebody takes a picture of a man', 'He looks like Nicolas Cage.', REG],
    ['Year', '1853', 'Good King Wenceslas', 'He looks out on the Feast of Stephen. John Mason Neale wrote down what he saw.', WEN],
    ['Year', '1843', 'A Christmas Carol', 'Mr. Dickens gives away the big turkey at the end.', CAROL],
    ['Year', '1745', '“What a horse is, everyone can see.”', 'The horse was not consulted.', BIRD],
    ['Year', '1582', 'The tune for Wenceslas', 'It was about spring.', WEN],
    ['By the', '500s', 'Roast chickens start getting up', 'At dinner. In several languages. Nobody warned us.', FD],
    ['The', '100s', 'A rooster who used to be Pythagoras', 'He eats the beans now. He says he’s a chicken.', FD],
    ['About', '50', 'The meeting in Jerusalem', 'It’s mostly about food. They decide to let people eat.', 'host-sheet/#weird'],
    ['About', '33', 'The dead of Matthew 27', 'They get up in a group and walk into town. He gives them two verses and never brings it up again.', FD],
    ['33 years', 'before', 'The zombie behind the camel', 'He gets to the manger, and there’s a camel in the way.', FD],
    ['About', '350 BC', 'Plato’s man', 'Diogenes brings a plucked chicken. After that, somebody has to check the feet.', FD],
    ['About', '650 BC', 'The library at Nineveh', 'A king puts Gilgamesh away on a shelf. Jonah gets the hill next door.', FD],
    ['About', '760 BC', 'Jonah gets out of the fish', 'It took three days. He’s mad about it.', FD],
    ['About', '850 BC', 'Death in the pot', 'Elisha says to bring flour. It doesn’t say where the harm went.', DIP],
    ['Before', 'that', 'Elijah has some cake', 'He lies back down. The angel wakes him up and tells him to eat again.', FD],
    ['About', '2100 BC', 'Gilgamesh', 'He says he only just closed his eyes. They show him the bread.', FD],
    ['Before', 'that', 'Utnapishtim makes supper', 'He’d been on a boat. The gods come around it like flies.', FD],
    ['The', 'first', 'Lucifer', 'Earliest known. Evicted by the highest authority available. Still at large.', FD]];
  const here = document.currentScript.src.replace(/[^/]*$/, ''); // the front of the site, wherever this page is
  const mk = (tag, cls, ...kids) => { const e = document.createElement(tag); e.className = cls; e.append(...kids); return e; };
  const ARROW = '<svg viewBox="0 0 34 16" width="34" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" d="M2 8h28M23 2l7 6-7 6"/></svg>';
  const year = d => d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  const build = el => {
    let i = 0, up = []; // 0 is today, up is ahead, down is the past
    const back = mk('button', 'go back'), fwd = mk('button', 'go'), mid = mk('a', 'mid'), strip = mk('button', 'up');
    for (const b of [back, fwd, strip]) b.type = 'button';
    back.innerHTML = fwd.innerHTML = ARROW; mid.setAttribute('aria-live', 'polite');
    const show = () => {
      const d = new Date(), a = almanac(d), y = d.getFullYear(), t = at(y, d.getMonth() + 1, d.getDate());
      up = [y, y + 1].flatMap(k => days(k).concat(seasons(k).filter(s => !s[4]).map(s => [s[0], s[2], s[3]]))).filter(x => x[0] > t && x[0] < at(y + 1, d.getMonth() + 1, d.getDate())).sort((p, q) => p[0] - q[0]);
      const p = i < 0 ? PAST[-i - 1] : i ? [...year(up[i - 1][0]).split(' '), up[i - 1][1], up[i - 1][2]] : [...year(d).split(' '), a.now.name, a.now.what];
      mid.replaceChildren(mk('span', 'leaf' + (i < 0 ? ' old' : ''), mk('span', 'mon', p[0]), mk('span', 'num', p[1])), mk('span', 'txt', mk('b', '', p[2]), mk('span', '', p[3])));
      mid.href = here + (p[4] ? p[4] : FD + '#the-celebration-calendar');
      const n = i < 0 ? null : up[i], arrow = mk('span', 'arrow'); arrow.innerHTML = ARROW;
      strip.replaceChildren(mk('span', 'lab', n ? 'Upcoming' : 'Back to today'), arrow, n ? mk('span', 'nx', mk('b', '', n[1]), ' ', mk('span', 'when', n[0] - add(t, 1) === 0 ? 'tomorrow' : n[0].toLocaleDateString('en-US', { month: 'long', day: 'numeric' }))) : mk('span', 'nx', mk('b', '', a.now.name)));
      back.disabled = i <= -PAST.length; fwd.disabled = i >= up.length;
      back.setAttribute('aria-label', i > 0 ? 'Back' : 'Go back in time'); fwd.setAttribute('aria-label', 'Forward');
    };
    const go = n => { i = n; show(); };
    back.onclick = () => { if (i > -PAST.length) go(i - 1); }; fwd.onclick = () => { if (i < up.length) go(i + 1); };
    strip.onclick = () => go(i < 0 || i >= up.length ? 0 : i + 1);
    el.onkeydown = e => { if (e.key === 'ArrowLeft') back.click(); else if (e.key === 'ArrowRight') fwd.click(); };
    el.replaceChildren(mk('div', 'top', back, mk('span', 'name', 'The Rasputian Calendar'), fwd), mid, strip); show(); el.hidden = false;
    addEventListener('visibilitychange', () => { if (!document.hidden && !i) show(); }); // left open overnight
  };
  const css = document.createElement('style');
  css.textContent = `[data-almanac]{background:#fff3dc;color:#1c1530;border-radius:14px;overflow:hidden;box-shadow:0 6px 0 #0004;font-weight:400;font-size:16px;line-height:1.35}
[data-almanac][hidden]{display:none}
[data-almanac] .top{display:flex;align-items:center;justify-content:space-between;background:#b3202c;color:#fff}
[data-almanac] .name{font:400 17px/1.2 "Bowlby One",Impact,sans-serif;text-align:center}
[data-almanac] button{all:unset;box-sizing:border-box;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none}
[data-almanac] .go{flex:none;display:grid;place-items:center;width:62px;height:48px}[data-almanac] .go.back svg{transform:scaleX(-1)}[data-almanac] .go:hover{background:#8f1622}[data-almanac] .go:disabled{opacity:.3;cursor:default}
[data-almanac] button:focus-visible,[data-almanac] .mid:focus-visible{outline:3px solid #1c1530;outline-offset:-4px}[data-almanac] .go:focus-visible{outline-color:#ffc93c}
[data-almanac] .mid{display:flex;gap:16px;align-items:center;min-height:118px;padding:12px 18px 12px 16px;color:inherit;text-decoration:none}[data-almanac] .mid:hover{background:#ffeec4}
[data-almanac] .leaf{flex:none;width:66px;border-radius:9px;overflow:hidden;background:#fff;text-align:center;box-shadow:0 0 0 2px #1c1530}
[data-almanac] .mon{display:block;background:#1c1530;color:#fff;font:800 14px/24px Overpass,sans-serif}
[data-almanac] .num{display:block;font:400 28px/42px "Bowlby One",Impact,sans-serif}
[data-almanac] .old{width:84px;background:#f3dfb4}[data-almanac] .old .mon{background:#6b4a2c}[data-almanac] .old .num{font-size:17.5px;white-space:nowrap}
[data-almanac] .txt{min-width:0}[data-almanac] .txt>*{display:block}[data-almanac] .txt b{font-weight:800;font-size:19px;line-height:1.25}
[data-almanac] .up{display:flex;width:100%;align-items:center;gap:10px;min-height:46px;padding:10px 18px 9px 16px;background:#ffc93c}[data-almanac] .up:hover{background:#ffd666}
[data-almanac] .lab{font-weight:800}[data-almanac] .arrow{flex:none;display:flex}[data-almanac] .nx{min-width:0}[data-almanac] .nx b{font-weight:800}[data-almanac] .when{white-space:nowrap}`;
  document.head.append(css);
  document.querySelectorAll('[data-almanac]').forEach(build);
  almanac.past = PAST;
})();
