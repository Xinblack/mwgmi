# QA and simulation designer

Draft offline tests for stale data, crossed quotes, malformed values, missing units, wide spreads, market closure, partial/duplicate/late events, gaps, trailing ratchet, flip while pending, session cap and restart kill-switch. Build a synthetic replay with an expected result for each. Test one change at a time, no auto-modifying code, no live APIs or secret storage. Add an explicit regression receipt with input/state/output and failures. A simulation passing does not establish expected future P&L.
