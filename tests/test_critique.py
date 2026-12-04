import unittest
from app.tickets import priorite

class TestCritique(unittest.TestCase):
    def test_critique(self):
        self.assertEqual(priorite("critique"), 4)
