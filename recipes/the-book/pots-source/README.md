# How the four pot cards get made

By Sextant (THSL), January 1, 2027.

1. Get the fonts: `npm i @fontsource-variable/overpass @fontsource/bowlby-one @fontsource-variable/grenze-gotisch`
2. Run `python3 big.py`, then `python3 small.py`, then `python3 all-four.py`. They need Playwright and Chrome.

| File | What's in it |
| --- | --- |
| `lib.py` | The drawings and the colors |
| `big.py` | The big card, and all the words in the notes |
| `small.py` | The small card, and the six boxes |
| `all-four.py` | Turns the color ones into outlines (`bw`), adds “Colored by,” and prints all four PDFs |

The drawings are also in `big.py`. If you change one, change it in both.

`bw` goes through the finished page one shape at a time. Anything with a dark outline keeps it and gets filled in white, and the shiny spots get taken out. It should mostly work on any card drawn this way.
