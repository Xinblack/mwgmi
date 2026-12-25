# Instrument and venue awareness
Start with ONE market and ONE timeframe in your simulator.
- Stocks/ETFs: share size, market hours/holidays, bid/ask/last, trading halts, shorting restrictions, corporate actions, exchange fees, settlement. A last price is not your executable quote.
- Futures: contract month, tick size, tick value, multiplier, session breaks, margin and liquidation, rollover, exchange rules. A 1-point change has different dollar value from a share. Do not reuse equity share sizing.
- Options: exact expiry, strike, put/call, multiplier, bid/ask and liquidity, exercise/assignment, implied volatility, time decay. The underlying stock move does not determine option profit by itself. No naked short examples or leverage recipes in this beginner kit.
- Crypto spot: symbol/venue, quote currency, fees, liquidity and exchange downtime; continuous calendar does not mean continuous liquidity. Perpetuals bring separate funding, leverage and liquidation risk; excluded from beginner sizing.
- Event contracts/prediction markets: legal eligibility, exact event question, settlement source and close time, side (YES versus NO), tick/fees, max payout, unsettled funds; binary probabilities are not stock prices. Settlement and account receipts distinct. This kit doesn't place bets or wagers; simulation only.
Never transfer an order type or stop feature across venue types until official venue docs confirm it. Use actual current quotes only with timestamps; use clearly labeled fiction when no fact source is available.
