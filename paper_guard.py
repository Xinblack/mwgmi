"""Offline fictional educational helpers. Cannot submit orders or contact any network."""
from math import isfinite, floor
from decimal import Decimal, ROUND_HALF_UP

def valid_number(x):
    try: return isinstance(x,(int,float)) and not isinstance(x,bool) and isfinite(x)
    except (OverflowError,ValueError,TypeError): return False

def review_quote(*, bid, ask, age_s, max_age_s, max_spread_pct, same_instrument, reconciled, session_open, paper_only=True):
    if paper_only is not True: return "WAIT: paper-only"
    if same_instrument is not True: return "WAIT: instrument mismatch"
    if reconciled is not True: return "WAIT: unresolved account state"
    if session_open is not True: return "WAIT: session closed"
    if not all(valid_number(x) for x in (bid,ask,age_s,max_age_s,max_spread_pct)) or bid<=0 or ask<bid or age_s<0 or max_age_s<0 or max_spread_pct<0:
        return "WAIT: invalid quote or policy"
    if age_s>max_age_s: return "WAIT: stale quote"
    mid=bid/2+ask/2
    if not valid_number(mid) or mid<=0: return "WAIT: invalid derived quote"
    spread=((ask-bid)/mid)*100
    if not valid_number(spread): return "WAIT: invalid derived spread"
    if spread>max_spread_pct: return "WAIT: wide spread"
    return "PAPER_CANDIDATE: quote gate only"

def paper_quantity(*, budget, remaining_session_budget, entry, stop, fee_per_unit, slippage_per_unit, multiplier=1, exposure_cap):
    """Illustrative long fixed-unit instrument; fee/slippage per unit are estimated round-trip costs. Not a maximum possible loss. Excludes derivatives, leverage, events, shorts."""
    values=(budget,remaining_session_budget,entry,stop,fee_per_unit,slippage_per_unit,multiplier,exposure_cap)
    if not all(valid_number(x) for x in values) or min(budget,remaining_session_budget,entry,stop,multiplier,exposure_cap)<=0 or stop>=entry or fee_per_unit<0 or slippage_per_unit<0:
        return 0
    try:
        risk=(entry-stop)*multiplier+fee_per_unit+slippage_per_unit;notional=entry*multiplier
        if not all(valid_number(x) and x>0 for x in (risk,notional)):return 0
        risk_q=min(budget,remaining_session_budget)/risk;exposure_q=exposure_cap/notional
        if not all(valid_number(x) for x in (risk_q,exposure_q)):return 0
        return max(0,min(floor(risk_q),floor(exposure_q)))
    except (OverflowError,ValueError,TypeError,ZeroDivisionError):return 0

def trailing_replay(prices, trail, side="long"):
    """Discrete fictional stop-market approximation. Trigger != fill; fill is the crossing sample before costs."""
    if (not prices or not valid_number(trail) or trail<=0 or side not in ("long","short") or not all(valid_number(p) and p>0 for p in prices)):
        raise ValueError("invalid fictional replay")
    best=prices[0];rows=[];triggered=False
    for i,p in enumerate(prices):
        if triggered: break
        best=max(best,p) if side=="long" else min(best,p)
        stop=best-trail if side=="long" else best+trail
        if not valid_number(stop) or stop<=0: raise ValueError("stop must be finite and positive")
        triggered=(p<=stop if side=="long" else p>=stop)
        rows.append(dict(index=i,price=p,favorable_extreme=best,stop=stop,triggered=triggered,illustrative_crossing_sample=p if triggered else None))
    return rows

def reconciliation(events):
    """Evidence consistency demo, not full ledger/transition validation. Numeric timestamps use a common clock."""
    seen={};last_time=None
    if not isinstance(events,(tuple,list)):return "WAIT: incomplete/conflicting evidence"
    allowed={"pending","partial","filled","cancelled","rejected","closed","settled"}
    for e in events:
        if not isinstance(e,dict) or not all(isinstance(e.get(k),str) and e[k].strip() for k in ("id","market","status")) or not valid_number(e.get("timestamp")) or e.get("timestamp",0)<0 or e.get("status") not in allowed:
            return "WAIT: incomplete/conflicting evidence"
        canonical=(e["market"],e["timestamp"],e["status"])
        if e["id"] in seen and seen[e["id"]]!=canonical: return "WAIT: conflicting duplicate"
        if e["id"] in seen: continue
        if last_time is not None and e["timestamp"]<last_time: return "WAIT: out-of-order events"
        last_time=e["timestamp"];seen[e["id"]]=canonical
    if not seen: return "WAIT: no evidence"
    if len(set(x[0] for x in seen.values()))!=1: return "WAIT: market mismatch"
    return "REVIEW: consistent within supplied synthetic observations, not proof of settlement"
