import unittest
from predictor import load_model,classify

class PredictorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.model=load_model()
    def test_scores(self):
        r=classify(self.model,'I am buying another 20 shares tomorrow.')
        self.assertEqual(len(r['scores']),4)
        self.assertAlmostEqual(sum(x['score'] for x in r['scores']),1)
        self.assertEqual(r['code'],0)
    def test_empty(self):
        with self.assertRaises(ValueError):classify(self.model,'  ')
    def test_type(self):
        with self.assertRaises(ValueError):classify(self.model,12)
    def test_limits(self):
        for x in ['a'*5001,'word '*501]:
            with self.assertRaises(ValueError):classify(self.model,x)
    def test_warning(self):
        self.assertIsNotNone(classify(self.model,'word '*101)['warning'])

if __name__=='__main__':unittest.main()
