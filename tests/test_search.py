import unittest

from arcloom_policy_basic import basic_search


class SearchTests(unittest.TestCase):
    def test_search_policy(self):
        self.assertIn("[returns#1]", basic_search("Can I return this?"))
        self.assertIsNone(basic_search("Pay by check?"))
        self.assertIsNone(basic_search("Can I get a refund?"))
