import unittest
from cal_res.mod import has_conflict
class T(unittest.TestCase):
    def test_c(self): self.assertTrue(has_conflict(9, 11, 10, 12)); self.assertFalse(has_conflict(9, 10, 10, 11))
