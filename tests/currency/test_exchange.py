#Standart Library
import unittest

#3rd Party Library

#Project Library
from src.currency.exchange import BadCurrencyExchange,CurrencyExchange

#--------------------------------------------------------------
class TestBadExchange(unittest.TestCase):
    """Test cases for exchange."""
    def test_dollar2bath(self):
        
        #Arrange
        exchange_rate = 33.5
        d2b = BadCurrencyExchange(exchange_rate)
        dollars = 100
        expected = dollars * exchange_rate

        #Act
        result = d2b.convert(dollars)

        #Assert
        self.assertAlmostEqual(result,expected)

#--------------------------------------------------------------
class RateRetrieverStub():
    """The stub for currency rate retriever."""
    def __init__(self,exchange_rate):
        self.exchange_rate = exchange_rate
    def get(self):
        return self.exchange_rate
    
class TestExchange(unittest.TestCase):
    """Test cases for exchange."""
    def test_dollar2bath(self):
        
        #Arrange
        exchange_rate = 33.5
        rate_retriever = RateRetrieverStub(exchange_rate)
        d2b = CurrencyExchange(rate_retriever)
        dollars = 100
        expected = dollars * exchange_rate

        #Act
        result = d2b.convert(dollars)

        #Assert
        self.assertAlmostEqual(result,expected)
        