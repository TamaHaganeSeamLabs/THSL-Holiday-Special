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

## The door has to be open

This is for food that most people can walk up and get.

If it's for one kind of person, like college students or people over 60, it can go on here, as long as that's all they ask. Those say *(only some people)*, and they're never in bold.

If you have to be on Medicaid, Medicare or some other government program to get it, it isn't on here. If you're on one of those, you're already getting the mail, and there's somebody you can call. This is for the people nobody's writing to.

## The map so far

**Bold** means food gets handed out, and most people can walk up and get it. *(lead)* means nobody's looked it up yet.

<!-- map -->
| | United States | Everywhere else |
| --- | --- | --- |
| All year | **Langar**, **Hare Krishna Sunday Feast**, **Food pantries**, **Little Free Pantries and community fridges**, **Food pharmacies (doctors)**, **Lasagna Love (home cooks)**, **Food Not Bombs**, Movers (Move For Hunger), **Pet food pantries (animal shelters and vets)**, **Pay-what-you-can cafés (chefs)**, Truckers (Food Drop), Fishermen (SeaShare), Farmers (Harvest for All), Home bakers (Community Loaves), Gamers, Lunch at the senior center (only some people) | **Langar**, **Hare Krishna Sunday Feast**, **Little Free Pantries and community fridges**, **Lasagna Love (home cooks)**, **Food Not Bombs**, Movers (Move For Hunger), Gamers, **Kodomo shokudō (children’s cafeterias)**, **Annadanam (temple meals)**, **Public canteens (Amma, Indira, Samridhi and others)**, School lunch (PM POSHAN) (only some people) |
| Jan | Soup joumou, **Martin Luther King Jr. Day breakfasts**, Scouting for Food, Three Kings Day (lead), Martin Luther King Jr. Day of Service (lead), Swipe Out Hunger (college students) (only some people) | Soup joumou, **Laba Festival**, Three Kings Day (lead), Nanakusa (lead), Pongal (lead) |
| Feb | Souper Bowl of Caring, Ramadan, 40 Cans for Lent, Scouting for Food, Candelaria (lead), Friday fish fries (lead), Swipe Out Hunger (college students) (only some people) | Ramadan, Candelaria (lead) |
| Mar | Ramadan, 40 Cans for Lent, **St. Joseph’s Table**, Purim gifts to the poor, Maot chitim (wheat money), Scouting for Food, Friday fish fries (lead), Swipe Out Hunger (college students) (only some people) | Ramadan, **St. Joseph’s Table**, Purim gifts to the poor, Maot chitim (wheat money) |
| Apr | Maot chitim (wheat money), **Vaisakhi**, Scouting for Food, Swipe Out Hunger (college students) (only some people), Legal Food Frenzy (lawyers), Plant for Hunger and Harvest for Hunger (gardeners) | Maot chitim (wheat money), **Vaisakhi** |
| May | Eid al-Adha, Stamp Out Hunger, Swipe Out Hunger (college students) (only some people), Legal Food Frenzy (lawyers) | Eid al-Adha, World Hunger Day |
| Jun | **SUN Meals (free summer meals for kids)**, St. Anthony’s bread (lead), Feds Feed Families (government workers and the military) | St. Anthony’s bread (lead), Ashure (lead) |
| Jul | **SUN Meals (free summer meals for kids)**, Feds Feed Families (government workers and the military) | — |
| Aug | **SUN Meals (free summer meals for kids)**, Hunters for the Hungry (South Carolina), Plant for Hunger and Harvest for Hunger (gardeners), Feds Feed Families (government workers and the military) | — |
| Sep | Hunger Action Month, Gleaning, Swipe Out Hunger (college students) (only some people), Hunters for the Hungry (South Carolina) | Harvest Festival |
| Oct | Gleaning, Swipe Out Hunger (college students) (only some people), Hunters for the Hungry (South Carolina) | Harvest Festival, World Food Day, Sukkot (lead) |
| Nov | Gleaning, Scouting for Food, The Devil’s Pantry, **Holiday plates and food boxes**, Swipe Out Hunger (college students) (only some people), Hunters for the Hungry (South Carolina), Canstruction (architects and engineers), Cranksgiving (bicyclists), **Lodges and clubs (Elks, Lions, Moose, Eagles, Shriners, Rotary)**, Motorcycle clubs, Police and firefighters (Fill the Cruiser, Fill the Fire Truck), Musicians (Hungerthon) | Supermarket collections, **Annakut** (lead), Soul cakes (lead), Martinmas (lead), Canstruction (architects and engineers), Police and firefighters (Fill the Cruiser, Fill the Fire Truck) |
| Dec | Scouting for Food, The Devil’s Pantry, **Holiday plates and food boxes**, Kwanzaa Karamu (lead), Swipe Out Hunger (college students) (only some people), Hunters for the Hungry (South Carolina), **Lodges and clubs (Elks, Lions, Moose, Eagles, Shriners, Rotary)**, Police and firefighters (Fill the Cruiser, Fill the Fire Truck), Musicians (Hungerthon) | **Daikodaki**, Toji (winter solstice), St. Stephen’s Day and Boxing Day (lead), Police and firefighters (Fill the Cruiser, Fill the Fire Truck) |
<!-- /map -->

Things that go on all year get their own row at the top, so they don't cover up the holes in the rest of it. If you're hungry today, start with that row, or go to [Find food any day](#find-food-any-day).

An empty spot means we haven't found it. It doesn't mean nobody's doing it. This started in the United States, in English, in one afternoon, so that's how it leans.

## Adding a line

Put one line in `log.csv` and run `python3 whos-eating/build.py`. It checks the line and redraws the map.

| Column | What goes in it |
| --- | --- |
| `name` | What people who do it call it |
| `when`, `next` | The rule, then the next actual date |
| `months` | `Jan Feb Mar`, with spaces. This is what the map reads |
| `where` | Country, or `Worldwide`. More than one gets a semicolon |
| `kind` | `plate` (food gets handed out, and most people can get it), `some` (only some people can), `give` (people are supposed to give), `drive` (food gets collected), `feast` (people eat this), `day` (it gets talked about) |
| `food` | What it is |
| `plain` | What it is and who's doing it, to somebody who's never heard of it |
| `do_you_have_to_do_anything` | See above |
| `if_youre_hungry`, `if_youve_got_extra` | What to do next |
| `source` | Where it came from |
| `status` | `checked`, `part checked` (some of it's still a guess, so look before you print it), or `lead` |

Anything that goes by the moon gets its date looked up again every year.

If a place says in public that it feeds people, it can go on here. Put the phone number with it. We don't ask on anybody's behalf. The number's there so a hungry person can.

## Look by job, too

We started with religions and months. Then Pixie asked about doctors, and it turned out that a lot of people do this with the people they work with, or the people they ride bikes with. So far we've got doctors, lawyers, movers, mail carriers, architects, hunters, gardeners, librarians, bicyclists, college students, animal shelters and vets, chefs, truckers, fishermen, farmers, bakers, gamers, motorcycle clubs, police and firefighters, musicians, unions, government workers, the military, and the lodges.

If your job's not in there, tell us what you do.

## Find food any day

These aren't holidays. They're open all year. This part's for the United States.

| Where to look | What it is |
| --- | --- |
| [Call 211](tel:211) | A person who can look up food near you, and help with other things too |
| [Feeding America](https://www.feedingamerica.org/find-your-local-foodbank) | Search by ZIP code or by state. It gives you the big food bank for your area, and they know which pantries are near you |
| [Pantries, state by state](https://www.homelessshelterdirectory.org/foodbanks/) | Pick your state and it lists pantries and soup kitchens. It isn't official and it misses some, so call before you drive |
| [Little Free Pantry map](https://mapping.littlefreepantry.org/) | Boxes outside with food in them. Take what you need. People add their own, so there are probably more than it shows |
| [Community fridge map](https://www.freedge.org/locations) | Same idea, with a refrigerator |
| [Pay-what-you-can cafés](https://www.oneworldeverybodyeats.org/current-member-cafes) | Restaurants where you pay what you can |
| 1-800-548-6479 | WhyHunger's phone line. Call it, or text it your ZIP code, and it finds free food near you |

### If you've got a little money and a phone

There are apps where restaurants, bakeries, delis and grocery stores sell what they didn't sell that day. It's marked way down, usually right before they close. You pay on your phone, and then you go pick it up. We're not naming any, because they change, and they're not in every town. Search for "surplus food app" and see which ones have stores near you.

Know this before you pay:

- **It isn't free.** It's just cheap. Some apps also have neighbors giving food away, and that part's free.
- **You need a phone, a way to get online, and usually a card.** The Wi-Fi at the library works.
- **A lot of it is a surprise bag.** You don't get to pick what's in it. If you've got a food allergy, ask the store before you buy it.
- **There's a pickup time.** If you miss it, you might not get your money back.

No phone? Walk in and ask what time they mark things down. A lot of bakeries and grocery stores do it every day, and they'll tell you.

## If you're not in the United States

We live in the United States, so that's the part we can do the most with. Somebody who lives where you do has already made a better list than we could. Start with theirs.

| Where | Start here |
| --- | --- |
| United Kingdom | [Trussell](https://www.trussell.org.uk/get-help/find-a-foodbank/) is the biggest one. A lot of theirs want a voucher first, and the food bank can tell you who gives them out. [IFAN](https://foodaidnetwork.org.uk/our-members) has a map of the independent ones |
| Canada | [Food Banks Canada](https://foodbankscanada.ca/find-a-food-bank/), or call 211 |
| Australia | [Ask Izzy](https://askizzy.org.au/). It's free, you don't give your name, and on Telstra and Vodafone it works even if you're out of credit |
| New Zealand | [Kore Hiakai's map](https://korehiakai.squarespace.com/find-a-community-food-organisation), or call the Salvation Army at 0800 53 00 00. Look for a pātaka kai, too. It's a pantry on the street that's always open |
| France | [Soliguide](https://soliguide.fr/fr) |
| Germany | [Tafel](https://www.tafel.de/english-information) |
| Spain | [FESBAL](https://fesbal.org/) |
| The rest of Europe | [The European Food Banks Federation](https://www.eurofoodbank.org/members/). Pick your country |
| Mexico | [BAMX](https://www.bamx.org.mx/) |
| Japan | [Musubie](https://musubie.org/), for the kodomo shokudō. The name means "children's cafeteria," but most of them will feed anybody |
| India | Ask at a gurdwara or a big temple, or ask what the city canteen's called where you are. In Kochi it's [Samridhi](https://www.samridhiatkochi.com/), and the site says what's open right now |
| Delhi, India | [A guide to the langars, temple meals and iftars](https://swaadchowk.in/explore/delhi-langars-and-bhandaras-guide). Most are free, and a few cost a rupee or so. Some of the times don't match, so check first |
| Everywhere else | [The Global FoodBanking Network](https://www.foodbanking.org/global-reach) is in more than 50 countries. Some food banks don't hand out food themselves, but they'll know who does |
| Anywhere there's a gurdwara | [A map people add to](https://www.sikhiwiki.org/index.php/Gurdwara_Map) |

Know a better one where you live? Tell us, and we'll put it here.

## Put one up

A little free pantry is a box outside with a door on it. Neighbors put food in, and neighbors take food out. Some people call it a blessing box. You don't have to be a church or a charity to put one up. The people who started it say to [copy it freely](https://littlefreepantry.org/what-we-do).

**Check first**

1. **Whoever owns the land.** On private property, the owner saying yes is [usually enough](https://www.littlefreepantry.org/do-i-need-a-permit).
2. **The HOA**, if there is one. They can have their own rules.
3. **The city or county.** Ask about zoning and permits. The rules are different everywhere. If it's public land, you need their okay. Stay off the strip between the sidewalk and the street.
4. **811, before you dig a hole for the post.** It's free. [Call or go online](https://811beforeyoudig.com/) a few business days ahead, and they'll mark the buried lines so you don't hit one.
5. **Your insurance**, if it's on your property. Ask if it covers the box.

**Plans, with the measurements**

| Plan | What you get |
| --- | --- |
| [Ana White's pantry box](https://www.ana-white.com/woodworking-projects/little-library-or-community-pantry-box-free-plans) | Free, and meant for beginners. About 18½ inches wide, 14 inches deep and 20 inches tall, with one shelf. It takes one 4 x 4 foot sheet of ¾ inch outdoor plywood and a 4x4 post, set 2 feet in the ground. It can also stand in a big planter full of dirt, if you can't dig |
| [The original Little Free Pantry](https://www.LittleFreePantry.org/s/LFP-Pilot-Plans-Construction-and-Cutting-Guide.pdf) | The materials and cutting list for the first one. They say it's [a small challenge to build](https://www.LittleFreePantry.org/s/Little-Free-Pantry-Construction.pdf) |
| [The Mission Continues](https://images.missioncontinues.org/wp-content/uploads/Little-Free-Pantry-1.pdf) | Their estimate is 2 to 3 hours, one or two people, and about $125. Prices may have gone up |

You don't have to build one. An old cabinet or a newspaper box works, if it keeps the rain out.

**What goes in it**

Canned meat and vegetables go fast. So do soap, toilet paper and diapers. Leave out razors, chemicals, alcohol, and anything that has to stay cold. Look in it every day if you can. Throw out any can that's bulging or leaking, especially after a freeze or a heat wave.

It'll be empty a lot. That means it's working.

**Then put it on the map.** [Add it here](https://mapping.littlefreepantry.org/), or nobody will know it's there.

**A refrigerator is harder.** It needs power, a roof over it, and somebody watching it, and the health department may have rules. Call them before you plug it in. [Freedge](https://freedge.org/freedge-yourself/) has the guides.

**If you're worried about getting sued:** there's a federal law, the Bill Emerson Good Samaritan Food Donation Act, that protects people who give food in good faith in most situations. Little Free Pantry [won't promise it covers every box](https://littlefreepantry.org/frequently-asked-questions), and neither can we. If it matters where you are, ask a lawyer.

## Did we leave you out?

Probably. Tell us, and we'll put it in.

If you're over 60, or pregnant, or you've got little kids, or you can't leave the house, call [211](tel:211) and ask what else you can get.
