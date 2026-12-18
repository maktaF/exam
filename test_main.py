import unittest
from main import handle_cen

class Tests(unittest.TestCase):
    def test_task1(self):
        a=[4,0,2,4]
        self.assertEqual(handle_cen())