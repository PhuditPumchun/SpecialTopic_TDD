"""Test module for mass.py"""

# Standard Library
import unittest
import json

# 3rd Party Library
# Project Library
from src.englishUnit.mass import (
    kg2lb,
    lb2kg,
    g2oz,
    oz2g,
    kg2st,
    st2kg,
    kg2ton,
    ton2kg,
)


class TestMass(unittest.TestCase):
    """Test cases for mass unit conversions"""

    def setUp(self):
        """Load test data from JSON file"""
        with open("./tests/englishUnit/test_mass.json", mode="r", encoding="utf-8") as file:
            self.test_data = json.load(file)

    # 1. Kilogram <-> Pound
    def test_kg2lb_from_json(self):
        """Convert kg to lb"""
        for kg, expected in self.test_data["kg2lb"]:
            with self.subTest(kg=kg):
                result = kg2lb(kg)
                self.assertAlmostEqual(result, expected, places=5)

    def test_lb2kg_from_json(self):
        """Convert lb to kg"""
        for lb, expected in self.test_data["lb2kg"]:
            with self.subTest(lb=lb):
                result = lb2kg(lb)
                self.assertAlmostEqual(result, expected, places=5)

    # 2. Gram <-> Ounce
    def test_g2oz_from_json(self):
        """Convert g to oz"""
        for g, expected in self.test_data["g2oz"]:
            with self.subTest(g=g):
                result = g2oz(g)
                self.assertAlmostEqual(result, expected, places=5)

    def test_oz2g_from_json(self):
        """Convert oz to g"""
        for oz, expected in self.test_data["oz2g"]:
            with self.subTest(oz=oz):
                result = oz2g(oz)
                self.assertAlmostEqual(result, expected, places=5)

    # 3. Kilogram <-> Stone
    def test_kg2st_from_json(self):
        """Convert kg to st"""
        for kg, expected in self.test_data["kg2st"]:
            with self.subTest(kg=kg):
                result = kg2st(kg)
                self.assertAlmostEqual(result, expected, places=5)

    def test_st2kg_from_json(self):
        """Convert st to kg"""
        for st, expected in self.test_data["st2kg"]:
            with self.subTest(st=st):
                result = st2kg(st)
                self.assertAlmostEqual(result, expected, places=5)

    # 4. Kilogram <-> Short Ton
    def test_kg2ton_from_json(self):
        """Convert kg to short ton"""
        for kg, expected in self.test_data["kg2ton"]:
            with self.subTest(kg=kg):
                result = kg2ton(kg)
                self.assertAlmostEqual(result, expected, places=5)

    def test_ton2kg_from_json(self):
        """Convert short ton to kg"""
        for ton, expected in self.test_data["ton2kg"]:
            with self.subTest(ton=ton):
                result = ton2kg(ton)
                self.assertAlmostEqual(result, expected, places=5)


if __name__ == "__main__":
    unittest.main()