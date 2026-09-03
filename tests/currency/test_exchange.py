import unittest

from src.currency.exchange import CurrencyExchange
class TestExchange(unittest.TestCase):
    """Test cases for exchange."""
    def test_dollar2bath(self):
        
        #Arrange
        exchange_rate = 33.5
        d2b = CurrencyExchange(exchange_rate)
        dollars = 100
        expected = dollars * exchange_rate

        #Act
        result = d2b.convert(dollars)

        #Assert
        self.assertAlmostEqual(result,expected)