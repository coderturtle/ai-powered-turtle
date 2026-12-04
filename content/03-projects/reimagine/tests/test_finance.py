import unittest, json, copy
from pathlib import Path
from model.finance import calculate, compare

class FinanceTest(unittest.TestCase):
    def setUp(self): self.data=json.loads((Path(__file__).parents[1]/'model/synthetic.json').read_text())
    def test_five_and_baseline(self):
        r=compare(self.data); self.assertEqual(len(r),5); self.assertEqual(r[-1]['incremental_npv_m'],0); self.assertIsNone(r[-1]['incremental_roi'])
    def test_exit_zero_clients(self):
        r=compare(self.data)[0]; self.assertIsNone(r['rows'][0]['cost_per_client']); self.assertEqual(r['rows'][0]['net_m'],-20)
    def test_manual(self):
        r=calculate(self.data['options'][4],[2027,2028,2029,2030,2031],.1)
        self.assertAlmostEqual(r['rows'][0]['closing_clients'],216000); self.assertAlmostEqual(r['rows'][0]['net_m'],-2.4)
    def test_gate_independent(self):
        self.data['options'][3]['gate']='fail'; self.assertEqual(compare(self.data)[3]['gate'],'fail')
    def test_immutable(self):
        prior=copy.deepcopy(self.data); compare(self.data); self.assertEqual(prior,self.data)
    def test_missing_not_zero(self):
        del self.data['options'][0]['fixed_cost_m']; self.assertRaises(KeyError,compare,self.data)
    def test_invalid_churn(self):
        self.data['options'][0]['churn']=2; self.assertRaises(ValueError,compare,self.data)
    def test_discount(self):
        r=compare(self.data)[0]; self.assertAlmostEqual(r['npv_m'],sum(-v/1.1**(i+1) for i,v in enumerate([20,6,2,1,1])))
if __name__=='__main__': unittest.main()
