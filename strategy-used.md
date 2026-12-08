# Strategy used — BTC Tomorrow: Sharpest Price Call Wins

Bounty: `u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` ($2).
"Tomorrow" = 9 December 2026. Blind rounds; next round 2026-12-08T08:00:00Z.

## Research (measured 07:15 WIB, 8 Dec 2026 — parent's numbers, not invented)

- BTC ~$47,800 (Binance/Bybit/CoinGecko).
- 7 Dec close ~$47,185–47,805; rebound from Saturday low $40,875.
- Catalyst: Anthropic + OpenAI statements triggered a 7% Sunday rebound.
- Resistance $48,700–$50,000; support $45,849 / $45,000.
- Context: −19.9% over 5 sessions, −37% over 1 month; high post-crash volatility.

## Judge criteria (from RULES.txt, in order)

1. BTC tomorrow, 1–2 sentences, key catalyst + exact invalidation level.
2. Invalidation = concrete BTC price or checkable condition, not vague direction.
3. Commit to ONE direction + ONE price path/target, no hedging both ways.
4. Catalyst specific to the next 24h — named event/flow/level with a stated mechanism.
5. One coherent thesis, no filler, no market recap, no second call bolted on.

## Lessons applied

- **L-024**: match the judge's FIRST criterion before anything else — every
  candidate below is checked against criterion 1 first (BTC + tomorrow +
  catalyst + exact invalidation), only then judged on sharpness.
- **L-034**: raw scores don't compare across bounties; for number-calls the
  format is judged differently — the target number must be a plausible,
  checkable price (here: a real resistance level, not a round-number guess).
- **ONE-LINER-STANDARD.md**: ≥6 candidates brainstormed, concrete scene over
  repetitive/abstract beats, avoid the first cliché answer, one punchline.

## Candidates (8 brainstormed)

### #1 — CHOSEN
> "BTC breaks $48,700 and runs to $50,000 tomorrow as the Anthropic and
> OpenAI AI-optimism rebound keeps risk appetite flowing into crypto; the
> call is dead if BTC closes below $45,849."
> (182 characters, 1 sentence)

**Why chosen:** passes criterion 1 literally (BTC, tomorrow, named catalyst,
exact invalidation). One direction (up), one path ($48,700 breakout →
$50,000 target — the top of the real resistance band). Catalyst is the
freshest named 24h event with a stated mechanism (AI statements →
risk appetite → crypto). Invalidation is a concrete price AND a checkable
condition (daily close below $45,849, the real support level). Reads as one
coherent thesis; no recap, no second call.

### #2 — Runner-up (bullish, close-based target)
> "BTC closes above $49,000 tomorrow as AI optimism from Anthropic and
> OpenAI keeps buyers pushing through $48,700 resistance; a close below
> $45,849 invalidates it."

**Why rejected:** nearly as sharp, but the $49,000 target is an arbitrary
mid-band number — less defensible than #1's $50,000 (psychological level +
top of the resistance band). "Closes above $49,000" is also a weaker
commitment than "breaks $48,700 and runs to $50,000", which names the
whole path.

### #3 — Bearish fade
> "BTC gives back the AI bounce and slides back toward $45,000 tomorrow as
> Sunday's 7% relief rally meets profit-taking after a 37% monthly crash;
> dead if BTC reclaims $50,000."

**Why rejected:** committed and checkable, but the catalyst ("profit-taking")
is generic — no named event/flow with a mechanism, so it loses criterion 4
to #1. It also fights the freshest data: the 7% rebound happened yesterday
and the named catalyst is still the live driver.

### #4 — Bearish crash continuation
> "BTC breaks below $45,000 tomorrow and falls toward $42,000 as the
> post-crash downtrend resumes after the AI bounce fades; dead above
> $48,700."

**Why rejected:** sharp shape, but "bounce fades" is not a named 24h
catalyst with a mechanism (criterion 4 fails), and $42,000 is an invented
target with no level behind it (no support cited there), unlike #1's
$50,000.

### #5 — Bullish, weaker wording
> "BTC clears $48,700 tomorrow and grinds toward $50,000 on continued
> AI-led risk-on flows after Anthropic and OpenAI's statements; a break
> back below $45,849 kills the call."

**Why rejected:** same thesis as #1 but "grinds toward" is a softer,
less committed verb than "runs to", and "break back below" is looser than
"closes below". Same facts, less sharp delivery.

### #6 — Hedged range (REJECTED — fails criterion 3)
> "BTC trades between $45,000 and $50,000 tomorrow, with the AI rebound
> supporting buyers but resistance capping gains; a break either way
> decides the next move."

**Why rejected:** lists both directions and refuses to take a view. Fails
criterion 3 outright; also the invalidation ("a break either way") is not
a single exact level. Classic hedged call — exactly what loses.

### #7 — Vague catalyst (REJECTED — fails criteria 2 and 4)
> "BTC rises tomorrow on strong momentum after the weekend rebound; watch
> the trend for confirmation."

**Why rejected:** no exact invalidation ("watch the trend" is the vague
direction the brief explicitly punishes), catalyst is just "momentum"
with no named event or mechanism, and no price target at all.

### #8 — Recap + second call (REJECTED — fails criterion 5)
> "BTC crashed 37% in a month then rebounded 7% Sunday from $40,875 on
> AI news. It could push to $50,000 tomorrow, or fall back to $45,000 if
> buyers step aside; invalidated below $45,849."

**Why rejected:** opens with a market recap, then bolts on a second
direction ("or fall back") — two calls in one text. Fails criteria 3 and 5
even though the levels themselves are real.

## Final call

Same as candidate #1 (182 characters, 1 sentence, UTF-8). Written by
`main.py` to `/output/entry.txt` (absolute path / `MAKEFUN_OUTPUT_DIR`).
