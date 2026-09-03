# Standard Library
import unittest

# 3rd Party Library

# Project Library
from src.currency.exchange import BadCurrencyExchange, CurrencyExchange

# --------------------------------------------------------------
class TestBadExchange(unittest.TestCase):
    """Test cases for exchange."""

    def test_dollar2baht(self):
        # Arrange
        exchange_rate = 33.5
        d2b = BadCurrencyExchange(exchange_rate)
        dollars = 100
        expected = dollars * exchange_rate

        # Act
        result = d2b.convert(dollars)

        # Assert
        self.assertAlmostEqual(result, expected)


# --------------------------------------------------------------
class RateRetrieverStub:
    """The stub for currency rate retriever."""

    def __init__(self, exchange_rate):
        self.exchange_rate = exchange_rate

    def get(self):
        return self.exchange_rate


class RateRetrieverFake:
    """The fake for currency rate retriever."""

    def __init__(self, exchange_rate):
        with open("exchange_rate.txt", mode="w", encoding="utf-8") as outfile:
            outfile.write(str(exchange_rate))
        self.exchange_rate = exchange_rate

    def get(self):
        # FIXED: Changed mode to "r" and added () to infile.read()
        with open("exchange_rate.txt", mode="r", encoding="utf-8") as infile:
            self.exchange_rate = float(infile.read())
        return self.exchange_rate


class TestExchange(unittest.TestCase):
    """Test cases for exchange."""

    def test_dollar2baht_Stub(self):
        # Arrange
        exchange_rate = 33.5
        rate_retriever = RateRetrieverStub(exchange_rate)
        d2b = CurrencyExchange(rate_retriever)
        dollars = 100
        expected = dollars * exchange_rate

        # Act
        result = d2b.convert(dollars)

        # Assert
        self.assertAlmostEqual(result, expected)

    # FIXED: Corrected 4-space indentation for the class method
    def test_dollar2baht_Fake(self):
        # Arrange
        exchange_rate = 33.5
        rate_retriever = RateRetrieverFake(exchange_rate)
        d2b = CurrencyExchange(rate_retriever)
        dollars = 100
        expected = dollars * exchange_rate

        # Act
        result = d2b.convert(dollars)

        # Assert
        self.assertAlmostEqual(result, expected)