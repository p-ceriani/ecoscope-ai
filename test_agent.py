import unittest
from agent import load_data,score,coverage,rank,WEIGHTS,baseline_draft,validate_draft,validate_qualification,CFG
class TestEcoscope(unittest.TestCase):
    def setUp(self):self.rows=load_data()
    def test_population(self):
        self.assertGreaterEqual(len(self.rows),100)
        self.assertEqual(len({r['id'] for r in self.rows}),len(self.rows))
    def test_weight_100(self):
        self.assertTrue(all(sum(w.values())==100 for w in WEIGHTS.values()))
    def test_rank_bounds(self):
        for goal in WEIGHTS:
            ranked=rank(self.rows,goal)
            self.assertEqual([x['score'] for x in ranked],sorted([x['score'] for x in ranked],reverse=True))
            self.assertTrue(all(0<=x['score']<=100 and 0<=x['coverage']<=100 for x in ranked))
    def test_goal_difference(self):
        self.assertTrue(any(score(r,'speaker')!=score(r,'sponsor') for r in self.rows))
    def test_scope_and_category(self):
        self.assertTrue(all(r['scope']=='Greater Stockholm' and r['category']=='Pharma' for r in rank(self.rows,'sponsor','Pharma','Greater Stockholm')))
    def test_unknown_not_fabricated(self):
        row=next(r for r in self.rows if r['id']=='pfizer')
        self.assertIsNone(row['signals']['activation'])
        self.assertIsNone(row['signals']['relationship'])
        self.assertLess(coverage(row,'sponsor'),100)
    def test_public_relationship(self):
        row=next(r for r in self.rows if r['id']=='chiesi-nordic')
        self.assertIn('pleasure having your organisation represented',baseline_draft(row,'sponsor')['message'])
    def test_unverified_relationship(self):
        row=next(r for r in self.rows if r['id']=='novartis-sweden')
        self.assertNotIn('pleasure having your organisation represented',baseline_draft(row,'sponsor')['message'])
        self.assertIn('Beyond discussion',baseline_draft(row,'sponsor')['message'])
    def test_pharma_compliance(self):
        row=next(r for r in self.rows if r['id']=='chiesi-nordic')
        self.assertIn('non-promotional',baseline_draft(row,'sponsor')['message'])
    def test_rejects_bad_evidence(self):
        row=self.rows[0];draft={k:v for k,v in baseline_draft(row,'sponsor').items() if k!='mode'}
        self.assertEqual(validate_draft(draft,row),draft)
        draft['evidence_ids']=['made-up']
        with self.assertRaises(ValueError):validate_draft(draft,row)
    def test_qualification_requires_grounded_non_null_score(self):
        row=self.rows[0]
        result={"ratings":[{"criterion":k,"rating":None,"rationale":"Unknown","evidence_ids":[]} for k in CFG["labels"]]}
        self.assertEqual(validate_qualification(result,row),result)
        result["ratings"][0]["rating"]=5
        with self.assertRaises(ValueError):validate_qualification(result,row)
if __name__=='__main__':unittest.main()
