import unittest
from compile_candidates import compile_candidates, normalized


class ResearchBoundaryTest(unittest.TestCase):
    def test_existing_models_exactly_once(self):
        products = compile_candidates()['products']
        self.assertEqual(len(products), 50)
        self.assertEqual(len({p['asin'] for p in products}), 50)

    def test_source_matching_never_grants_publication(self):
        for p in compile_candidates()['products']:
            self.assertEqual(p['review_status'], 'needs_review')
            for fact in p['facts']:
                self.assertFalse(fact['publishable'])
                self.assertEqual(fact['review_status'], 'needs_review')
                self.assertEqual(fact['excerpt_match'], 'normalized_text_match')

    def test_different_model_numbers_are_not_equivalent(self):
        self.assertNotEqual(normalized('Saros 10R'), normalized('Saros 20'))
        self.assertNotEqual(normalized('M5 Pro 23,000 Pa'), normalized('M5 Max 25,000 Pa'))


if __name__ == '__main__':
    unittest.main()
