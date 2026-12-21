import unittest
from agent import load_data, score, rank, validate_draft, baseline_draft, WEIGHTS

class TestQualification(unittest.TestCase):
    def setUp(self):
        self.rows = load_data()

    def test_weights(self):
        for weights in WEIGHTS.values():
            self.assertEqual(sum(weights.values()), 100)

    def test_rank_is_sorted_and_bounded(self):
        for goal in WEIGHTS:
            ranked = rank(self.rows, goal)
            self.assertEqual(len(ranked), len(self.rows))
            self.assertEqual([x["score"] for x in ranked], sorted([x["score"] for x in ranked], reverse=True))
            self.assertTrue(all(0 <= x["score"] <= 100 for x in ranked))

    def test_objective_changes_scores(self):
        self.assertNotEqual(score(self.rows[0],"sponsor"), score(self.rows[0],"speaker"))

    def test_filter(self):
        self.assertTrue(all(x["category"]=="Pharma" for x in rank(self.rows,"sponsor","Pharma")))

    def test_template_has_evidence_and_uncertainty(self):
        row = self.rows[0]
        draft = baseline_draft(row,"partner")
        self.assertEqual(validate_draft({k:v for k,v in draft.items() if k != "mode"},row)["review_note"],row["unknown"])

    def test_rejects_made_up_source(self):
        row=self.rows[0]
        draft={k:v for k,v in baseline_draft(row,"sponsor").items() if k != "mode"}
        draft["evidence_ids"]=["made-up"]
        with self.assertRaises(ValueError):
            validate_draft(draft,row)

    def test_rejects_missing_sources(self):
        row=self.rows[0]
        with self.assertRaises(ValueError):
            validate_draft({"subject":"hello","message":"hi","evidence_ids":[],"review_note":"check"},row)

if __name__ == "__main__":
    unittest.main()
