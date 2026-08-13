import unittest

from src.englishUnit.distance import mile2yard

class TestDistance(unittest.TestCase):
    """Test cases for distance"""
    def test_1mile_to_1760yard(self):
        """Convert 1 mile to 1760 yard"""
        # Arrange
        src_distance = 1    
        expected = 1760
        # Act
        result = mile2yard(src_distance)
        #Assert
        self.assertEqual(result, expected)