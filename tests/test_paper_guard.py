import unittest
from paper_guard import review_quote,paper_quantity,trailing_replay,reconciliation
class GMI(unittest.TestCase):
    def setUp(self):
        self.q=dict(bid=100,ask=100.2,age_s=2,max_age_s=15,max_spread_pct=.5,same_instrument=True,reconciled=True,session_open=True)
    def gate(self,**d): return review_quote(**(self.q|d))
    def test_valid(self): self.assertTrue(self.gate().startswith('PAPER_CANDIDATE'))
    def test_stale(self): self.assertIn('stale',self.gate(age_s=20))
    def test_spread(self): self.assertIn('wide',self.gate(ask=102))
    def test_nan(self): self.assertIn('invalid',self.gate(bid=float('nan')))
    def test_crossed(self): self.assertIn('invalid',self.gate(ask=99))
    def test_missing(self): self.assertIn('invalid',self.gate(ask=None))
    def test_negative_age(self): self.assertIn('invalid',self.gate(age_s=-1))
    def test_mismatch(self): self.assertIn('mismatch',self.gate(same_instrument=False))
    def test_unreconciled(self): self.assertIn('unresolved',self.gate(reconciled=False))
    def test_closed(self): self.assertIn('closed',self.gate(session_open=False))
    def test_live(self): self.assertIn('paper-only',self.gate(paper_only=False))
    def test_qty(self): self.assertEqual(paper_quantity(budget=10,remaining_session_budget=9,entry=100,stop=98,fee_per_unit=.05,slippage_per_unit=.1,multiplier=1,exposure_cap=250),2)
    def test_zero_budget(self): self.assertEqual(paper_quantity(budget=0,remaining_session_budget=1,entry=100,stop=98,fee_per_unit=.05,slippage_per_unit=.1,exposure_cap=250),0)
    def test_invalid_stop(self): self.assertEqual(paper_quantity(budget=10,remaining_session_budget=9,entry=100,stop=101,fee_per_unit=.05,slippage_per_unit=.1,exposure_cap=250),0)
    def test_trail_long(self):
        rows=trailing_replay([100,102,105,104,103],2)
        self.assertEqual([r['stop'] for r in rows],[98,100,103,103,103]);self.assertTrue(rows[-1]['triggered'])
    def test_trail_short(self):
        rows=trailing_replay([100,98,96,97,99],2,'short')
        self.assertEqual([r['stop'] for r in rows],[102,100,98,98,98]);self.assertTrue(rows[-1]['triggered'])
    def test_gap(self):
        a=trailing_replay([100,106,99],2)[-1];self.assertEqual(a['stop'],104);self.assertEqual(a['illustrative_crossing_sample'],99)
    def test_invalid_trail(self):
        with self.assertRaises(ValueError):trailing_replay([100,102],0)
    def test_empty(self):self.assertIn('no evidence',reconciliation([]))
    def test_duplicate(self):
        a={'id':'a','market':'x','timestamp':1,'status':'filled'};self.assertTrue(reconciliation([a,a]).startswith('REVIEW'))
    def test_conflict(self):
        a={'id':'a','market':'x','timestamp':1,'status':'filled'};self.assertIn('conflict',reconciliation([a,a|{'status':'pending'}]))
    def test_out_of_order(self):
        a={'id':'a','market':'x','timestamp':2,'status':'filled'};self.assertIn('out-of-order',reconciliation([a,a|{'id':'b','timestamp':1}]))
    def test_wrong_market(self):
        a={'id':'a','market':'x','timestamp':1,'status':'filled'};self.assertIn('mismatch',reconciliation([a,a|{'id':'b','market':'y'}]))
    def test_missing_receipt(self):self.assertIn('incomplete',reconciliation([{'market':'x'}]))
    def test_false_strings(self):
        for k in ("paper_only","same_instrument","reconciled","session_open"):
            self.assertTrue(self.gate(**{k:"false"}).startswith("WAIT"))
    def test_huge_integer(self): self.assertIn("invalid",self.gate(bid=10**10000))
    def test_large_quote(self): self.assertIn("wide",self.gate(bid=1e308,ask=1.5e308))
    def test_overflow_qty(self): self.assertEqual(paper_quantity(budget=1e308,remaining_session_budget=1e308,entry=1e-300,stop=9e-301,fee_per_unit=0,slippage_per_unit=0,exposure_cap=1e308),0)
    def test_invalid_receipt(self):
        self.assertTrue(reconciliation([{"id":"","market":"","timestamp":"banana","status":"nonsense"}]).startswith("WAIT"))
    def test_mixed_timestamps(self):
        a={"id":"a","market":"x","timestamp":1,"status":"filled"}
        self.assertTrue(reconciliation([a,a|{"id":"b","timestamp":"2"}]).startswith("WAIT"))
    def test_non_mapping(self): self.assertTrue(reconciliation([3]).startswith("WAIT"))
if __name__=='__main__':unittest.main()
