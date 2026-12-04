import unittest
from app.tickets import priorite

class TestPriorite(unittest.TestCase):
    def test_haute(self):
        self.assertEqual(priorite("haute"), 1)

    def test_inconnue(self):
        self.assertEqual(priorite("xyz"), 0)

    def test_casse_et_espaces(self):
        self.assertEqual(priorite("  HAUTE "), 1)

if __name__ == "__main__":
    unittest.main()
