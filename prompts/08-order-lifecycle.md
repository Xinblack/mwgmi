# Order receipt reconciliation

Using supplied fictional events, model proposed -> pending -> partial -> filled/cancelled/rejected/unknown -> closed -> reconciled. Keep exact IDs, venue and event timestamp; duplicate same event is idempotent, conflicting duplicate halts proposals. A timeout means unknown, not no order. No duplicate submits or fabricated P&L. Separate fill and settlement; public resolution does not prove account credit. Return gaps, source conflict and review condition. Do not operate account controls.
