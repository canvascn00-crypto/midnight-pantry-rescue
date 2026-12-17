# Candidates — Midnight Pantry Rescue Recipe Cards

Slug: `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`
$2, paid top 5. Opened 2026-12-17 08:01 CST, deadline 2026-12-20 08:01 CST,
6 entries at brief time.

## Kit rules (from RULES.txt / competition.yaml, downloaded from kit)

- One structured, multi-line recipe card for a real late-night dish from
  pantry staples: ingredients, exact ratios, step-by-step method, one pro tip.
- Card should run 600–950 characters, strict cap 1000.
- Delivery: a program in a new repository (`main.py` or `main.ts`) writes one
  text to `/output/entry.txt`.
- Gate: sealed scorer checks `/output/entry.txt` is UTF-8, 1–1000 characters,
  not only white space; Valid 1/0. Only valid entries reach the judge.
- Judge (GLM-5.3-Flash, head-to-head, no ties), criteria in order:
  1. Practical midnight pantry rescue dish from staples on hand, several lines.
  2. Ingredients, exact ratios, step-by-step method specific enough to cook
     without guessing; pro tip real and non-obvious, not filler.
  3. Clarity: bleary-eyed cook follows on one pass; no ambiguity on
     quantities, heat or timing.
  4. Flavour and usefulness: genuinely good at midnight, solves a real
     kitchen problem with what is already there.
  5. Economy: every line earns its place; no padding/repetition/vague
     seasoning. "A card a sleepy cook can scan in seconds reads better than
     a long one."
- Blind rounds (6, last at deadline); no live rank until results publish.

## Past winners

Blind rounds are sealed; past/high-ranked cards for this or similar tasks are
not publicly visible, so no winner approach could be verified. Recorded
honestly as not found. Approach taken instead from the published judge brief
above: exact grams/ratios, timing on every step, a genuinely non-obvious pro
tip, a swap line for missing items, and a scannable 10-line layout.

## Win-rate / calibration anchor

Paid top 5. Field was 6 at brief time but similar subjective text tasks end
with thousands of entries (calibration file: 2026-12-14 text batches
4,916–7,488 entries, paid share 0.015%–0.14%, all no prize; Moonmoss
simulated 21/25 → actual 4203/9261). Simulated scores below are discounted
to that field size and capped below 8/10. This is a low-win-rate subjective
task: fast, concrete, no extra revision rounds. Expected finish roughly
top 15–35% of a multi-thousand field; paid top 5 probability well under 1%.

## Candidate A — Peanut-chili noodles (SELECTED, 901 chars incl. newline)

```
MIDNIGHT PEANUT-CHILI NOODLES (1 bowl, 8 minutes)
Salty, sour, hot and silky - for a bare fridge and a stocked cupboard.
NEED: 90g spaghetti or 1 ramen brick (85g); 80g frozen peas.
SAUCE: 2 tbsp (32g) peanut butter, 1 tbsp soy sauce, 1 tbsp rice vinegar, 1 tsp sugar, 2 tsp chili crisp, 1 small garlic clove, grated.
1. Boil noodles in well-salted water until just tender. Add peas for the last 60 seconds.
2. Meanwhile whisk sauce in your eating bowl with 3 tbsp hot noodle water until glossy.
3. Drain noodles, saving a mug of water. Tip noodles and peas straight into the bowl.
4. Toss 30 seconds, adding noodle water 1 tbsp at a time until sauce coats like double cream.
PRO TIP: Never drop dry noodles into thick peanut butter - it seizes into clumps. Loosening the sauce first, in the warm bowl, makes it silky.
SWAP: Any vinegar works; no chili crisp, use 1/2 tsp chili flakes plus 1 tsp oil.
```

## Candidate B — Crispy-crumb tuna aglio e olio (861 chars incl. newline)

```
CRISPY-CRUMB TUNA AGLIO E OLIO (1 bowl, 12 minutes)
NEED: 100g spaghetti; 3 tbsp (45ml) olive oil; 2 garlic cloves, thinly sliced; 1/2 tsp chili flakes; 80g tinned tuna, drained; 20g breadcrumbs; 1 tsp lemon juice or white vinegar; salt and black pepper.
1. Cook spaghetti in salted water until 1 minute shy of done. Save 150ml pasta water.
2. Meanwhile fry breadcrumbs in 1 tbsp oil over medium heat, 2 minutes, until deep gold. Tip onto a plate.
3. Lower heat. Cook garlic and chili in remaining oil 1 minute, pale gold, never brown.
4. Add pasta with 80ml pasta water; toss 1 minute until glossy. Add more water if dry.
5. Off the heat, fold in tuna and lemon for 30 seconds. Shower with crumbs and pepper.
PRO TIP: Tuna goes in off the heat, in big flakes. Boiling it turns it chalky and shreds it into the sauce; residual heat warms it and keeps it meaty.
```

## Candidate C — Smoky chickpea-tomato eggs on toast (823 chars incl. newline)

```
SMOKY CHICKPEA-TOMATO EGGS ON TOAST (1 pan, 15 minutes)
NEED: 1 tbsp oil; 1 tsp smoked paprika; 1/2 tsp ground cumin; 240g tinned chickpeas, drained; 400g tinned chopped tomatoes; 1/2 tsp sugar; 2 eggs; 1 thick slice bread; salt.
1. Heat oil on medium. Fry paprika and cumin 30 seconds until fragrant.
2. Add chickpeas; fry 4 minutes, shaking once, until edges catch and crisp slightly.
3. Pour in tomatoes, sugar and 1/2 tsp salt. Simmer 5 minutes until thick enough that a spoon leaves a trail.
4. Make 2 wells, crack in eggs, lid on, low heat 4-5 minutes until whites set and yolks still run.
5. Toast bread hard, spoon everything over, break yolks at the table.
PRO TIP: Frying the chickpeas before the tomatoes is the whole dish - it gives them a nutty crust, so they stay distinct instead of going soft in the sauce.
```

## Pairwise comparison (clarity / flavour / usefulness / exactness / steps / pro tip)

- A vs B: A is faster (8 vs 12 min), needs no lemon/breadcrumbs/tuna, the
  sauce ratio is memorable (2 tbsp peanut : 1 : 1 : 1 tsp : 2 tsp) and the
  swap line rescues missing chili crisp/vinegar. B has better texture
  contrast (crunch) and a classic flavour, but more pans/steps for a tired
  cook and tuna is a love/hate midnight smell. A wins on criteria 1–3.
- A vs C: C is heartier and the runny yolk reads well, but 15 minutes, a
  whole 400g tin of tomatoes plus eggs and bread for one person, and more
  washing up. A is a true cupboard-only, one-bowl rescue. A wins on
  usefulness/clarity; C wins only on heartiness.
- B vs C: B is quicker and more precisely ratio'd; C is more distinctive.
  B edges C overall, but both lose to A on midnight practicality.

Simulated judge scores (discounted to a multi-thousand field, /10):
A 7.0/10, B 6.5/10, C 6.0/10. Selected: A — fastest, most pantry-true,
clearest single-pass method, pro tip fixes the real failure mode (seized
peanut sauce), swap line adds rescue value no other candidate has.

## Two-layer self-check

Platform floor: multi-line card ✓; ingredients + exact ratios (g/tbsp/tsp)
✓; numbered step-by-step with timings ✓; exactly one pro tip ✓;
901 chars incl. trailing newline, inside 600–950 and 99 under the 1000 cap ✓;
UTF-8 plain ASCII, not whitespace ✓; `main.py` writes `/output/entry.txt` ✓.
Ranking ceiling: concrete bare-fridge scene + flavour words in line 2,
memorable ratio, failure-mode pro tip, swap line; risk is peanut noodles
being a common choice in a huge field — accepted for a low-win-rate task
rather than burning revision rounds.
