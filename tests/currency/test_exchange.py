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


class RateRetrieverMock:
    """The mock for currency rate retriever."""

    def __init__(self, exchange_rate):
        self.exchange_rate = exchange_rate
        self.get_is_called = False
    def get(self):
        self.get_is_called = True
        return self.exchange_rate


class RateRetrieverMockFake:
    """The fake for currency rate retriever."""

    def __init__(self, exchange_rate):
        with open("exchange_rate.txt", mode="w", encoding="utf-8") as outfile:
            outfile.write(str(exchange_rate))
        self.exchange_rate = exchange_rate
        self.get_is_called = False

    def get(self):
        self.get_is_called = True
        with open("exchange_rate.txt", mode="r", encoding="utf-8") as infile:
            self.exchange_rate = float(infile.read())
        return self.exchange_rate

class RateRetrieverMockSpy:
    """The mock for currency rate retriever."""

    def __init__(self, exchange_rate):
        self.exchange_rate = exchange_rate
        self.get_is_called = False
        with open("RateRetriever.log",mode="a",encoding="utf-8") as outfile:
            outfile.write("Construct Rate Retriever \n")
    
    def get(self):
        with open("RateRetriever.log",mode="a",encoding="utf-8") as outfile:
            outfile.write("Call RateRetriever.get() \n")
        self.get_is_called = True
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

    def test_dollar2baht_Mock(self):
        # Arrange
        exchange_rate = 33.5
        rate_retriever = RateRetrieverMock(exchange_rate)
        d2b = CurrencyExchange(rate_retriever)
        dollars = 100
        expected = dollars * exchange_rate

        # Act
        result = d2b.convert(dollars)

        # Assert
        self.assertAlmostEqual(result, expected)
        self.assertTrue(rate_retriever.get_is_called)

    def test_dollar2baht_MockFake(self):
        # Arrange
        exchange_rate = 33.5
        rate_retriever = RateRetrieverMockFake(exchange_rate)
        d2b = CurrencyExchange(rate_retriever)
        dollars = 100
        expected = dollars * exchange_rate

        # Act
        result = d2b.convert(dollars)

        # Assert
        self.assertAlmostEqual(result, expected)
        self.assertTrue(rate_retriever.get_is_called)

    def test_dollar2baht_MockSpy(self):
            # Arrange
            exchange_rate = 33.5
            rate_retriever = RateRetrieverMockSpy(exchange_rate)
            d2b = CurrencyExchange(rate_retriever)
            dollars = 100
            expected = dollars * exchange_rate
    
            # Act
            result = d2b.convert(dollars)
    
            # Assert
            self.assertAlmostEqual(result, expected)
            self.assertTrue(rate_retriever.get_is_called)
    
