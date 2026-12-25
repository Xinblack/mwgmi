# Validate market data

Given a fictional replay or authorized read-only quote, verify instrument, time, source, bid, ask, spread, latency, session and account reconciliation. Compute spread as (ask-bid)/mid × 100 if bid and ask are valid. Check policy.max_quote_age_s and max_spread_pct only in a simulated test. Flag delayed, stale, future, crossed, missing, invalid tick, mismatched source or unknown position; return WAIT and what evidence would resolve it. Never convert a last print into a guaranteed executable price.
