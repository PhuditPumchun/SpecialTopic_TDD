class CurrencyExchange:
    def __init__(self,exchange_rate):
        self.exchange_rate = exchange_rate
    def convert(self,dollars):
        return dollars * self.exchange_rate
