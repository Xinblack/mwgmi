# Research Library • MWGMI public edition
Checked December 25, 2026. Linked resources are independent originals; this kit incorporates no third-party source code. Check license and pinned revision before importing. A repo's existence, stars or README claims are not performance proof. No affiliate links.

## Official order, simulation & consumer sources
- SEC Investor.gov: [Stop, stop-limit and trailing stop basics and pitfalls](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15).
- SEC Investor.gov: [Market, limit and stop orders](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders).
- Alpaca [Paper Trading](https://docs.alpaca.markets/us/docs/paper-trading) and [Order types](https://docs.alpaca.markets/us/docs/orders-at-alpaca): study modeled fills, source latency, high-water marks and supported order types. The live API is not part of this starter; paper fill simulation differs from execution.
- [FINRA: risks of auto-trading services](https://syndication.finra.org/content/know-risks-auto-trading-services-offered-unregistered-entities): verify provider, avoid credential sharing and misleading return promises.
- [CFTC: AI trading bot fraud advisory](https://www.cftc.gov/PressRoom/PressReleases/8854-24): no AI can guarantee future returns.
- [Kalshi public data and demo docs](https://docs.kalshi.com/getting_started/making_your_first_request): venue-specific concepts, event data and simulated environment, not an instruction to wager.

## Open research projects to study, not copy blindly
| Project | Observed license | What we learn |
|---|---|---|
| [Freqtrade](https://github.com/freqtrade/freqtrade) | GPL-3.0-only per project pyproject | [Lookahead analysis](https://github.com/freqtrade/freqtrade/blob/develop/docs/lookahead-analysis.md) compares baseline and sliced tests for leaked data; [recursive analysis](https://github.com/freqtrade/freqtrade/blob/develop/docs/recursive-analysis.md) tests warm-up dependency; strategy vs trade state. No copied code. |
| [QuantConnect LEAN](https://github.com/QuantConnect/Lean) | Apache-2.0 | [Reality models](https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/key-concepts) and [reconciliation](https://www.quantconnect.com/docs/v2/writing-algorithms/live-trading/reconciliation); model fill, fee, slippage; live outcomes differ. |
| [QuantStats](https://github.com/ranaroussi/quantstats) | Apache-2.0 | Performance reporting and drawdown distributions, not signals. |
| [Backtesting.py](https://github.com/kernc/backtesting.py) | AGPL-3.0 | Deterministic tests, timing assumptions, out-of-sample comparison; concept study only. |
| [Microsoft Qlib](https://github.com/microsoft/qlib) | MIT | Chronological research pipelines/data separation; no default profitable model. |

## Research overfitting
- Bailey et al., [The Probability of Backtest Overfitting](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2326253): trying many configurations increases selection bias.
- Bailey and López de Prado, [The Deflated Sharpe Ratio](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551): account for selection bias and non-normal returns.

## Social claim audit
Illustrative public self-reports, not verified live ledger evidence:
- [Short two-week tight-stop parameter test](https://www.reddit.com/r/algotrading/comments/1skauaj/): overfit risk, sample duration, costs, out-of-sample.
- [Author's three-month live test update](https://www.reddit.com/r/algotrading/comments/1jhngth/): author's reported live results versus backtest illustrate why a full account reconciliation is necessary.
- [Self-reported first losing day and failed alert](https://www.reddit.com/r/algotrading/comments/1wd4gq8/my_bot_took_the_first_loss_today_and_im_not_even/): trade intent, alert, submitted order, fill and settlement are distinct.
Do not reprint personal details, assets, screenshots, or payout claims. X search did not establish any verified earnings. Follow public links responsibly rather than scraping private accounts.

## Direction flips, same-bar ambiguity and fill mechanics
- [TradingView position reversal concept](https://www.tradingview.com/support/solutions/43000754950-reverse-position/): close exposure and open opposite exposure are distinct, transaction quantity differs from the target.
- [TradingView strategy emulator](https://www.tradingview.com/pine-script-docs/v5/concepts/strategies/): simulated fill assumptions and reversal size; same-bar order timing is not an execution guarantee.
- [AMP Futures educational interface video](https://www.youtube.com/watch?v=x8YpBCM9ELA): observe interface mechanics only, not a performance example.
- [NautilusTrader positions](https://github.com/nautechsystems/nautilus_trader/blob/develop/docs/concepts/positions.md) and [reconciliation policies](https://github.com/nautechsystems/nautilus_trader/blob/develop/docs/concepts/execution/policies.md): record partial closures, residual exposure, fees only once, netting vs hedging; missing report isn't proof of flat. [Release page](https://github.com/nautechsystems/nautilus_trader/releases) includes pre-release fixes; not production proof. LGPL-3.0, study only.
- [VectorBT discussion #516](https://github.com/polakowo/vectorbt/discussions/516): contributor discusses same-tick stop/re-entry ambiguity, not validated performance. [License](https://github.com/polakowo/vectorbt/blob/master/LICENSE.md) uses Apache-2 plus Commons Clause, study only.

Targeted X searches for public trading-bot repos, reversal/flip clips and earnings claims returned no inspectable individual X posts in the available search results. We do not assert verified X performance. These primary docs and public videos are stronger baseline evidence for the lesson. No scraped or copied media.

## Optional lesson: implied-volatility context (December 28, 2026)

Treat a volatility-derived range as a **research hypothesis**, not support/resistance, direction, an entry signal, or a guaranteed probability of profit. Implied volatility (IV) reflects assumptions inferred from option prices; it is not a forecast of a particular price path. IV can vary by strike, expiry, time and pricing model. A social-media depiction of a weekly floor/ceiling or win rate, without a complete independent ledger, cannot establish performance.

Primary background:
- [CME Group: options analytics and implied volatility](https://www.cmegroup.com/education/lessons/understanding-options-analytics-greek-and-implied-volatility).
- [Cboe Options Institute glossary](https://www.cboe.com/optionsinstitute/glossary).
- [SEC Investor.gov: avoiding investment fraud](https://www.investor.gov/protect-your-investments/fraud/how-avoid-fraud/what-you-can-do-avoid-investment-fraud).

### Copy-ready supplemental paper research prompt

> Work in PAPER_ONLY or READ_ONLY. Given a fictional underlying price, annualized decimal IV, explicit day-count convention and a fixed future observation horizon, describe an illustrative uncertainty band. First verify same underlying and currency, option expiry, quote source, quote timestamp, observation horizon, data delay, bid/ask ordering, and IV model/convention. Do not substitute a different market or a last print for missing quote evidence. Missing, stale, inconsistent or crossed inputs return WAIT; no order authority. Freeze the inputs and assumptions before a later observation. Compare coverage and interval width with a simple pre-registered baseline on untouched data. Count WAIT and exclusions independently. Do not convert interval coverage into win rate, P&L or a recommendation. Any independent paper fill experiment separately models costs and drawdown. Return evidence, limitations and one falsifiable next review. No credentials, live orders, or account actions.

### Fictional illustration, not a strategy

An invented spot price of 100, constant annualized IV of 20% and a seven-calendar-day horizon under an ACT/365 convention yield an illustrative linearized scale of 100 × 0.20 × sqrt(7/365) ≈ 2.77, or a symmetric range of roughly 97.23–102.77. This simple scaling assumes constant volatility and a particular time convention; neither symmetry nor future coverage is assured, and tails, jumps, skew and liquidity can materially change outcomes. It neither establishes a trade nor predicts the sign of the move.

Record the input receipt before observation, its frozen horizon, later observation source, eligible sample count, excluded/WAIT count and coverage. A valid observation can be outside the range. Do not use future information to reselect an interval or cherry-pick examples. A complete ledger is a separate experiment. This supplemental document adds general education only; proprietary JGMI models, private receipts, adapters and calibrated rules remain excluded. The original numbered starter cards, downloaded archives and pinned bootstrap manifest remain unchanged.
