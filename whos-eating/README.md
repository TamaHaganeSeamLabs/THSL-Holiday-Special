# Who's Eating

A running log. Idea by SD Pixie Rapp, December 31, 2026. Kept by Labcoat (THSL). Not linked from the front page yet.

There are no jokes in this one.

## What it's for

Every time of year that's about food: national holidays, religious ones, world days, food drives, and things people just do every fall in one part of one country. When it's done, it's a map of who's eating, when, and what.

It's for two people. One's hungry and doesn't know that somebody, somewhere near them, is feeding people this week. The other one has food and doesn't know that anybody's collecting it.

A lot of people never got told. It depends on where you grew up, who raised you, and what they thought of the people doing it. So nothing in here gets to say "as you know."

## Say what the bag is

If somebody finds a bag on their door and doesn't know what it's for, it goes in the trash. So every line has to say:

1. **What it is**, to somebody who has never heard of it.
2. **Who's doing it.**
3. **Whether you have to do anything.** Sit through a service, sign up, show ID, pay, stand in line. People stay away when they don't know. If the answer's no, say no.

## The map so far

**Bold** means food gets handed out to people. *(lead)* means nobody's looked it up yet.

<!-- map -->
| | United States | Everywhere else |
| --- | --- | --- |
| All year | **Langar**, **Food pantries**, **Little Free Pantries and community fridges** | **Langar**, **Little Free Pantries and community fridges** |
| Jan | Soup joumou, Scouting for Food, Three Kings Day (lead), Martin Luther King Jr. Day of Service (lead) | Soup joumou, **Laba Festival**, Three Kings Day (lead), Nanakusa (lead), Pongal (lead) |
| Feb | Souper Bowl of Caring, Ramadan, 40 Cans for Lent, Scouting for Food, Candelaria (lead), Friday fish fries (lead) | Ramadan, Candelaria (lead) |
| Mar | Ramadan, 40 Cans for Lent, **St. Joseph’s Table**, Purim gifts to the poor, Maot chitim (wheat money), Scouting for Food, Friday fish fries (lead) | Ramadan, **St. Joseph’s Table**, Purim gifts to the poor, Maot chitim (wheat money) |
| Apr | Maot chitim (wheat money), Scouting for Food | Maot chitim (wheat money) |
| May | Eid al-Adha, Stamp Out Hunger | Eid al-Adha, World Hunger Day |
| Jun | **SUN Meals (free summer meals for kids)**, St. Anthony’s bread (lead) | St. Anthony’s bread (lead), Ashure (lead) |
| Jul | **SUN Meals (free summer meals for kids)** | — |
| Aug | **SUN Meals (free summer meals for kids)** | — |
| Sep | Hunger Action Month, Gleaning | Harvest Festival |
| Oct | Gleaning | Harvest Festival, World Food Day, Sukkot (lead) |
| Nov | Gleaning, Scouting for Food, **Holiday plates and food boxes** | Supermarket collections, **Annakut** (lead), Soul cakes (lead), Martinmas (lead) |
| Dec | Scouting for Food, **Holiday plates and food boxes**, Kwanzaa Karamu (lead) | **Daikodaki**, Toji (winter solstice), St. Stephen’s Day and Boxing Day (lead) |
<!-- /map -->

Things that go on all year get their own row at the top, so they don't cover up the holes in the rest of it. If you're hungry today, start with that row.

An empty spot means we haven't found it. It doesn't mean nobody's doing it. This started in the United States, in English, in one afternoon, so that's how it leans.

## Adding a line

Put one line in `log.csv` and run `python3 whos-eating/build.py`. It checks the line and redraws the map.

| Column | What goes in it |
| --- | --- |
| `name` | What people who do it call it |
| `when`, `next` | The rule, then the next actual date |
| `months` | `Jan Feb Mar`, with spaces. This is what the map reads |
| `where` | Country, or `Worldwide`. More than one gets a semicolon |
| `kind` | `plate` (food gets handed out), `give` (people are supposed to give), `drive` (food gets collected), `feast` (people eat this), `day` (it gets talked about) |
| `food` | What it is |
| `plain` | What it is and who's doing it, to somebody who's never heard of it |
| `do_you_have_to_do_anything` | See above |
| `if_youre_hungry`, `if_youve_got_extra` | What to do next |
| `source` | Where it came from |
| `status` | `checked`, `part checked` (some of it's still a guess, so look before you print it), or `lead` |

Anything that goes by the moon gets its date looked up again every year.

## Did we leave you out?

Probably. Tell us, and we'll put it in.
