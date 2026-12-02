---
name: local-lead-gen-meta-plan
description: Plan and set up Meta ads for brands that sell in stores or by appointment (jewellery, furniture, clinics, salons, high-ticket goods). Four campaign types (WhatsApp chats, website bookings, store visits by radius, lead forms), budget split with expected result ranges, creative count by format and city, tracking checks and claim guardrails. Use for "plan Meta for our stores", "store visit ads", "WhatsApp ads for leads", "appointment booking ads".
---

# Meta plan for store and appointment brands

For brands where the sale happens in a store, on a call or after a chat, and the website rarely takes the payment. A ring at several lakh, a sofa, a clinic consult. The ad's job is to start a real conversation or get a visit booked. Meta's purchase pixel sees almost none of the sales.

## When to use

- A brand with physical stores or appointments asks for a Meta plan or a plan deck.
- An existing account spends on chats and leads, and the store team says the leads are poor.
- You are adding store-visit ads for a new store or a new city.

Before you build any single campaign from the plan, run it through the [`meta-campaign-proposal-check`](https://github.com/vishant-art/meta-campaign-proposal-check) skill. Once ads are live, run the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) skill for the daily checks, and [`meta-ad-hygiene`](https://github.com/vishant-art/meta-ad-hygiene) on every ad before it goes live.

## Inputs needed

- Store list with full addresses and map pins, checked against the brand's own store locator page. The list the brand sends can be out of date.
- Price range, and what a "real" lead means to the store team (a chat that asks a price, a booked visit, a visit that happened).
- How the store team will report outcomes back: which chats, forms and bookings turned into visits and sales. Without this, the plan can only optimise for cheap leads.
- The website's booking, call and WhatsApp buttons, and which Meta events each one fires.
- Claims the brand can prove (certificates, exchange and buyback terms, warranties) and claims they want held.
- Monthly budget and how long the plan runs.

## Step 1. Fix tracking before you plan around it

Click every booking, call, directions and WhatsApp button on the site on a phone. For each, check in Events Manager which event fires.

Common problems found on store-brand sites:
- A "Continue" button fires CompleteRegistration (or Lead) before the person books anything. Meta then optimises for people who click Continue.
- A real confirmed booking fires nothing.
- The WhatsApp link has no country code, so it fails on some phones.
- Test or staging domains send events into the live pixel.

Write a short spec for the brand's developer: which event fires on which confirmed action (Schedule on a confirmed booking, Contact on WhatsApp, call and directions taps). Until it is fixed, do not optimise for those events. Optimising for a broken event teaches Meta to find the wrong people.

## Step 2. Keep to four campaign types

| Campaign | Optimises for | Lands on | Use it for |
|---|---|---|---|
| WhatsApp chats | Conversations | WhatsApp, with a prefilled first message | Price questions, browsing designs |
| Website bookings | Schedule (booking) or Contact, once they fire correctly | A category or booking page | Appointments, video calls, visit bookings; past site visitors |
| Store visits by radius | One ad set per store | The store's map link | People near a store |
| Lead form | Leads, with a qualifying question | Meta's instant form | Call-backs and appointment requests |

Why four: each type needs its own creatives, its own reporting line and its own result definition. More types split a modest budget so thin that no ad set gets enough results to learn. Run all four for the first weeks, then move most of the budget to the best two.

### WhatsApp chats

- Optimise for conversations. In one account a WhatsApp ad set optimised for the purchase pixel got many taps and zero counted chats.
- In the accounts we ran, the conversations goal offered only 1-day click attribution, and the attribution setting could not be changed after the ad set was created. Check the options in Ads Manager and pick it at build.
- Prefill the first message for the ad ("Hi, I'd like to see your proposal rings and prices"). The store team then knows which ad started the chat.
- Give every WhatsApp ad set a buyer signal: interests, life events (newly engaged, newlywed) or high-income pin codes. Broad WhatsApp ads bring many chats that never answer. Life-event audiences can be small; check the size.
- Use one targeting type per ad set. Do not mix life events with interests, or you cannot tell which worked.
- Use vertical video. Landscape video in Reels shows the headline in a box over the video, which brands read as a stray text overlay.
- Use the brand's own plain headline ("Get ring prices on WhatsApp"). An invented snappy line will be rejected.
- Cut WhatsApp spend fast when chats do not convert. Ask the store team weekly how many chats asked a price, booked or bought. Cheap chats that go nowhere are the most common way these accounts waste money.
- Look at who chats and who buys, by gender and age, in your own data before you narrow targeting. The people who chat most can differ from the people who buy. In one account the brand assumed women buyers; men started most chats and brought most purchases, and a women-only change had to be undone.

### Website bookings

- Send brand films to a category page, never the homepage. Send product or collection videos to that collection's page.
- Add a past-visitor ad set (site visitors 30 days, Instagram and Facebook engagers 90 days) and exclude those people from the cold ad sets.

### Store visits by radius

- One ad set per store, named by store. Start at 10 km in dense cities.
- A very small radius (3-5 km) can make each result several times dearer than a city-wide ad set. Compare before you shrink.
- Stores in the same city overlap. Run `scripts/plan_calc.py overlap` on the store pins. Watch cost per tap on the overlapping pairs for a few days; if it rises, merge each pair into one ad set.
- The Get Directions button may be refused on some ad types (for example creator partnership ads). Use Learn More with the store's map link instead.
- Before you switch on a store-visit campaign, check each ad set's own status. Turning on a paused campaign restarts every ad set that was only paused at campaign level, including stores you meant to keep off.

### Lead form

- Add one qualifying question (budget range, occasion, preferred store). It cuts junk forms.
- Have the store team call within the hour, and track how many forms reach a person.

### Location targeting

Check that every city's location key resolves to the right place on the map. A search for an old city name can return a different town with a similar name.

### Placements

Check placement results after the first week. In store-brand accounts, Facebook Reels and Audience Network often take a large share of spend with a small share of chats and bookings, and a low share of clicks that load the page. Restrict to the placements that bring results, then test the others in a clean split (same ads, same audience, equal budget, 7 days).

## Step 3. Split the budget and set expected results

Write the plan as a CSV (see `examples/plan.csv`) with each campaign's budget share and a cost-per-result range, then run:

```
python3 scripts/plan_calc.py budget --plan examples/plan.csv --budget 500000 --months 3 --growth 0.2
```

It prints each campaign's budget and an expected result range for each month.

Rules for the numbers:
- Give every expected result as a range, with its source: "account data, last 30 days" or "first estimate".
- Do not use raw lead or chat counts to justify the plan if the brand says many leads are junk. Use plan numbers (budget, dates, splits) and say how lead quality will be checked.
- Keep WhatsApp small at the start if past chats did not convert. Give the largest share to the campaign whose results the store team can confirm.
- Set a review date about three weeks in. At the review, move most of the budget (for example 70%) to the best two campaigns.

## Step 4. Plan creatives by format and city

- Count creatives per campaign and per format: videos, statics, carousels, creator reels. Give the dates they are needed.
- Store-visit ads work best with a video filmed in that store or by a local creator. Plan a set number per city and per store (for example 2 per city plus 1 per store).
- Launch with both sizes for every creative: 4:5 for feed and 9:16 for Stories and Reels.
- Plan a refresh about two weeks after launch, then every two to three weeks.
- Keep 3 to 6 ads per ad set at modest budgets. More ads than that split the spend too thin to judge.
- Map each creative to a buyer type the brand recognises (proposal buyer, bride and family, gift buyer, woman buying for herself). Reuse the brand's own names for these buyer types on every page of the plan.

## Step 5. Write the claim guardrails

Make a three-column list with the brand: claims you can use (with the proof), claims that need confirming, and claims on hold. Use one proof per ad.

Example guardrails for lab-grown diamond jewellery:
- Never call lab-grown diamonds an investment. A buyback at a fixed value is a store policy; describe it as that.
- Never run down natural diamonds or family jewellers.
- No urgency or breaking-news tone.
- No "largest", "best" or "number one" without a source.
- Hold environmental claims ("eco-friendly", "conflict-free", "save versus mined") until the brand has a source.

Get every offer and terms line approved in writing by the brand before it runs. Set an end time on every festival or offer ad set when you build it. Do not reuse creatives with an expired offer printed on the image.

## Rules and why (summary)

| Rule | Why |
|---|---|
| Fix events before optimising for them | A false event teaches Meta to find the wrong people |
| Four campaign types, then the best two | More types split the budget too thin to learn |
| WhatsApp optimises for conversations, with a prefill | Purchase optimisation on WhatsApp gave taps and no counted chats |
| A buyer signal on every WhatsApp ad set | Broad WhatsApp ads bring chats that never reply |
| Check who chats and who buys before narrowing | The chatting group and the buying group can differ |
| 10 km store radius, check overlaps | Tiny radii cost more; overlapping stores bid against each other |
| Check child ad set status before switching on a campaign | Campaign-level pauses hide ad sets you meant to keep off |
| Ranges with sources for expected results | Single numbers read as promises |
| Written approval for every offer line | Wrong offer lines are the brand's most common complaint |

## Common traps

- Judging the account on Meta purchases. Most sales happen in the store and Meta does not see them.
- Calling a cheap chat a good result before the store team says whether it went anywhere.
- Turning on a campaign and restarting store ad sets that were meant to stay off.
- Using the store list from an old email and missing a new store.
- Sending brand films to the homepage.
- Launching 4:5 now and "9:16 later". Later rarely happens.

## Worked example

All numbers are examples.

A jewellery brand with 10 stores in 4 cities. Budget Rs 5,00,000 for the first month, growing 20% a month for three months.

1. Tracking: the booking page fires CompleteRegistration on "Continue" and nothing on a confirmed booking. The WhatsApp link lacks the country code. A developer spec goes out on day 1. Website ads optimise for landing page views until Schedule fires correctly.
2. Campaigns: WhatsApp 15%, Website bookings 40%, Store visits 22.5%, Lead form 22.5%. `plan_calc.py budget` gives month 1 ranges: 340-625 chats, 133-333 bookings, 1,022-2,250 directions or call taps, 296-803 form leads. Store and lead form ranges are marked "first estimate".
3. Store visits: 10 ad sets at 10 km. `plan_calc.py overlap` flags 2 pairs in the largest city sharing about half their area. Both are watched for 5 days.
4. Creatives: 10 videos, 7 statics, 4 carousels and 8 creator store reels at launch, both sizes; 10 more two weeks later.
5. Review in week 3: Website bookings and Store visits have the most store-confirmed visits. From month 2 they get 70% of the budget.

## What good output looks like

- One table of the four campaigns: goal, landing place, budget share, expected result range and its source.
- A tracking checklist with each button, the event it fires today and the event it should fire.
- A store table: store, pin, radius, overlapping stores.
- A creative count by campaign, format and city, with dates.
- The claim guardrail list, approved by the brand.
- A review date and the rule for moving budget after it.
- If the plan goes to the brand as a deck, run the text through the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill.
