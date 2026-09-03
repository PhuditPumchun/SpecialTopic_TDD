"""Exchange rate Conversion Module"""

class CurrencyExchange:
    def __init__(self,exchange_rate_retriever):
        """
        Construct a currency exchange object
        Args:
            exchange_rate_retriever : The exchange rate retriever
        """
        self.exchange_rate_retriever = exchange_rate_retriever

    def set_retriever(self,exchange_rate_retriever):
        self.exchange_rate_retriever = exchange_rate_retriever
    
    def convert(self,amount:float):
        """Convert amount to target currency"""
        return self.exchange_rate_retriever.get() * amount

        
class BadCurrencyExchange:
    """The currency exchange class."""
    def __init__(self,default_rate: float):
        """
        Construct a currency exchange object.
        Args:
            default_rate: The default exchange
        """

        self.exchange_rate = default_rate
    def convert(self,amount: float):
        """
        Convert amount to target currency
        """
        return amount * self.exchange_rate
