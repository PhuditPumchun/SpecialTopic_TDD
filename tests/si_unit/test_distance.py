"""Test module for si_unit.distance.py"""

# Standard Library
import unittest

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

    def test_1km_to_2000m(self):
        """Convert 2 km to 1000 m"""
        # Arrange
        src_distance = 2
        expected = 2000
        # Act
        result = km2m(src_distance)
        #Assert
        self.assertEqual(result, expected)



