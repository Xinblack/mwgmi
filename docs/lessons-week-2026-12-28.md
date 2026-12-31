# Lessons from the week of December 28, 2026 (JGMI / MWGMI)

Status: proposed lessons for owner review. Educational and review material only. Nothing here grants order authority, and nothing here is a performance claim. Backtest figures are historical replays on small samples, not forecasts. Account identifiers, balances and private receipts are deliberately left out.

This document consolidates one week of live-session lessons and historical replays (Dec 28 - Dec 31, 2026) into general JGMI/MWGMI review rules. It builds on the quote, reconciliation, flip-guard, trailing and journal gates already in `rules/` and `prompts/`, and on the implied-volatility context lesson (commit d4008a1, merged to main in PR #3).

## 1. Process lesson: one rulebook, explicit precedence

On Dec 30-31 the scheduled scans produced no trades for more than a day. Newer approved entries had been saved in a separate notes file, while the routine instructions still carried older, stricter blocks. The scans followed the older text.

Rules going forward:
- Each routine or assistant instruction is one consolidated, self-contained rulebook. Side notes are history, not live rules.
- Every rulebook states precedence: hard risk limits first, then entry-type rules, then preferences.
- When a new lesson is approved, write it into the rulebook itself and remove the lines it replaces.
- Every scan evaluates every enabled entry type before deciding there is no trade.
- Schedules are synchronized: monitoring routines cover every hour an entry routine can open a trade, and routines for different markets do not fire inside each other's blocked hours.

## 2. Review gates carried forward

- **Quote gate.** Confirm instrument, contract, open session and a current quote. Missing, stale, crossed, invalid, off-tick or mismatched quotes mean WAIT.
- **Reconciliation gate.** Reconcile side, filled quantity, working orders and position before an entry. A timeout means unknown, not failed. Do not resubmit while state is unknown.
- **Flip guard.** Do not reverse on an opposite signal until the prior position and its orders are closed and reconciled.
- **No revenge or martingale.** Never add to a loser or increase size to recover a loss.
- **Trail and fill check.** Stops trail only in the favorable direction. A stop trigger is not a fill; confirm the fill and flat state.
- **Journal.** Record setup, invalidation, actual fill and one lesson per close. Change at most one rule per lesson.

## 3. Implied-volatility context (from d4008a1)

- An implied-volatility range is a research hypothesis and context only. It is not support or resistance, not a direction, not an entry and not a win probability.
- Before using any IV-derived band, confirm the same underlying, expiry, quote source, timestamp and horizon, and that the quote is not stale or crossed. Missing, stale, inconsistent or crossed inputs mean WAIT.
- Do not turn interval coverage into a win rate, P&L or recommendation.
- Related live lesson (Dec 29): on options with implied volatility over 100%, the option stop must still leave room for the underlying to reach the setup's real invalidation level. Otherwise wait for a better entry or skip. Do not widen the stop to compensate.

## 4. Frozen-level confirmation (Dec 28)

- A wick through a level, or a completed close exactly at the level, is not a confirmed break. The close must be strictly beyond the level.
- A break-and-hold prefers two consecutive completed closes strictly beyond the level. A later close that loses the strict relationship resets the streak.
- If the same bar reaches both the level and the invalidation side before confirmation, the order inside the bar is unknown: WAIT.
- Missing, incomplete, out-of-order, stale or mismatched bars mean WAIT.
- A confirmed break is an observation, not an entry or a win probability. Do not move a level after seeing how price behaved around it.

## 5. Futures micro lessons

Hard limits stayed unchanged all week: daily and overnight loss caps, a stop on new entries after two losing closes (a win resets the count, a scratch does not), protective brackets on every entry, one position at a time, no adding to losers, no entries in the first 15 minutes after the cash open, and a flatten before the daily close.

Entry lessons:
- **Pullback baseline.** Trade with the 30m trend, wait for a pullback to a mapped level or the 5m EMA20 zone, and trigger on a completed 1m reclaim or rejection plus a 30-second break.
- **Failed first zone (Dec 29).** After the first support zone fails on the way down, a long in the next zone needs a 1m three-candle swing-low retest or a correlated contract holding a higher low. Mirror for shorts. Keeping this filter improved replay results in both halves.
- **Trend continuation.** On stair-step trend days, when the 30m and 15m step the same way, a completed 1m break of the prior 1m swing after a pause of at least two bars (plus 30-second follow-through) is a valid with-trend entry, even at fresh session extremes. Do not enter after three or more consecutive big impulse bars. Use small size, move to breakeven at half the risk, and exit if a completed 5m bar closes back beyond the broken level. An earlier variant that required a two-close level break plus a flag lost money in the fit half of the replay, so this entry is an owner-directed activity choice, not a proven edge.
- **SMT divergence** between correlated contracts is a confirmation check only, never a standalone entry or a reason to add size.
- **Rejected standalone entries:** London sweep-and-reclaim, VWAP reclaim/rejection, opening-range retest, and index SMT divergence. None was positive in both halves.
- **Contract and session priority:** in replay, the pullback baseline on the S&P and gold micros won more often than on all contracts. Gold was the only micro not negative in the London window. Treat these as low-confidence priorities from about 20 sessions.

Exit lessons:
- No mini targets below 1R. The 1.25R first target with breakeven at +0.5R was the only target positive in R and dollars in both halves.
- Doubling and staggered early trims did not add an edge; keep scale-ins secondary, only while a trade is working, and trim at 1R or later.
- Keep the profit-lock trail behind the latest completed 5m swing, the stall exit, and the exit on a completed 15m break of the pullback level.
- While a scalp is open, check price, P&L and the stop about every minute.

## 6. Options lessons

- Every replayed variant of the option-scalp rules lost money. Spread and slippage on cheap options explained most of the loss (about $5-6 per trade in the model). These rules reduce losses; they do not create an edge.
- Use tight spreads and limit orders near the mid.
- Choose the strike closest to the money that fits the premium cap with delta at least 0.30. Lottery strikes lost the most, except in a separate, small lotto bucket.
- Working stop around -20%. At +10%, move the stop to entry +5%. Take profit near +25% and trail runners behind completed 5m swings.
- Time stop around 30 minutes for scalps; shorter for trend entries.
- Trade in the direction the index and sector leaders agree on. Puts worked best on failed bounces into a broken level; calls on held pullbacks.
- On trend days, a trend-continuation entry (and a small lotto bucket on clear trend days only) keeps the process from sitting out the whole move. Waiting only for perfect setups produced no trades.
- Sector news is context, never an entry.

## 7. Event-contract (crypto 15-minute) lessons

The earlier rule set lost money out of sample despite a high win rate, because wins were small and losses were the full stake. Changes that held up in both halves brought the replay to about breakeven; no version showed a reliable positive edge after costs.
- No entry before 6 minutes into the window; prefer 8-10 minutes.
- Require a minimum cushion of 0.20% past the target on the chosen coin, with at least 3 coins on the same side.
- Pick the qualifying coin with the biggest cushion, not the cheapest.
- Hold to settlement; routine early sells cost more than they saved.
- The 60-minute trend does not block a side.
- Limit orders at most 2c above the quote.
- Two-leg combos only when priced no more than about the product of the leg asks plus a small margin, and each leg qualifies on its own.
- Leader markets: no entry before 8 minutes, and the lead must hold for 2+ completed candles.
- Keep the price cap, the per-session loss stop and the base stake. Cap compounding from wins.

## 8. Backtest hygiene

- Split fit and test chronologically; keep a change only if it held in both halves (and across bar sizes where available).
- Model spread, fees and slippage; count the stop first when one bar touches both stop and target.
- Report sample sizes and label low-confidence results. Re-run after more data accumulates rather than retuning on a few sessions.
