# local-lead-gen-meta-plan

Plans Meta ads for brands that sell in stores or by appointment: WhatsApp, booking, store-visit and lead-form campaigns, budget split, store overlap check and claim rules.

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/vishant-art/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

```bash
git clone https://github.com/vishant-art/local-lead-gen-meta-plan ~/.claude/skills/local-lead-gen-meta-plan
```

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's `.claude/skills/` folder.

## Needs

- Python 3 (standard library only) for the budget split and store overlap check.
- Your store list with map coordinates (store, lat, lon) and a plan CSV with each campaign's budget share and cost-per-result range (see `examples/`). The skill makes no API calls.
- A Meta ad account and Events Manager access to run the plan.

## First run

```bash
cd ~/.claude/skills/local-lead-gen-meta-plan
python3 scripts/plan_calc.py budget --plan examples/plan.csv --budget 500000 --months 3 --growth 0.2
python3 scripts/plan_calc.py overlap --stores examples/stores.csv --radius-km 10
```

The first prints a table per month: month 1 at 500,000 gives 340-625 WhatsApp chats, 133-333 bookings, 1,022-2,250 direction or call taps and 296-803 form leads, then 600,000 and 720,000 in months 2 and 3. The second lists 5 overlapping store pairs at 10 km, the closest two 6.1 km apart sharing 62% of their area. In Claude Code, say "plan Meta ads for our stores: WhatsApp, bookings and store visits".

## Inside

- `SKILL.md`: the method and the rules, with the reason for each.
- `scripts/`: helper scripts. Run any of them with `--help` first.

- `examples/`: sample data to try the scripts on.

## Use with care

Read the rules in SKILL.md and check what Claude produces before you use it. Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
