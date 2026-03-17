from converters.rate_provider import RateProvider


class CurrencyConverter:
    """Конвертирует сумму из USD в целевую валюту."""

    def __init__(self, rate_provider: RateProvider):
        self._rate_provider = rate_provider

    def convert(self, amount: float, target_currency: str) -> float:
        rate = self._rate_provider.get_rate(target_currency)
        return amount * rate
