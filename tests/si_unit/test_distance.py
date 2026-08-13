"""Test module for si_unit.distance.py"""

# Standard Library
import unittest
import json

# 3rd Party Library
# Project Library
from src.si_unit.distance import km2m

class TestDistance(unittest.TestCase):
    """Test cases for distance"""
# kilo -> meter
# input: km
# output: m
# example: 1km = 1000m
    def test_1km_to_1000m(self):
        """Convert 1 km to 1000 m"""
        # Arrange
        src_distance = 1
        expected = 1000
        # Act
        result = km2m(src_distance)
        #Assert
        self.assertEqual(result, expected)

    def test_2km_to_2000m(self):
        """Convert 2 km to 1000 m"""
        # Arrange
        src_distance = 2
        expected = 2000
        # Act
        result = km2m(src_distance)
        #Assert
        self.assertEqual(result, expected)

    def test_km2m(self):
        """Convert km to m"""
        test_data = [(2.68,2680),(3,3000),(3.14,3140),(3.141,3141),(3.14159,3141.59),(10.27,10270),(14.14,14140),(125.41,125410)]

        # Act & Assert
        for km,expected in test_data:
            with self.subTest(km = km):
                result = km2m(km)
                self.assertAlmostEqual(result, expected)

    def test_km2m_from_json(self):
            """Convert km to m"""
            # Arrange
            with open("./tests/si_unit/test_distance.json",mode="r") as file:
                test_data = json.load(file)
    
            # Act & Assert
            for km,expected in test_data:
                with self.subTest(km = km):
                    result = km2m(km)
                    self.assertAlmostEqual(result, expected)


