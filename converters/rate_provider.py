import requests


class RateProvider:
    """Получает курсы валют из внешнего API."""

    API_URL = "https://api.exchangerate-api.com/v4/latest/USD"

    def __init__(self):
        self._rates = self._fetch_rates()

    def _fetch_rates(self) -> dict:
        try:
            response = requests.get(self.API_URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data["rates"]
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Failed to fetch exchange rates: {e}") from e

    def get_rate(self, currency: str) -> float:
        currency = currency.upper()
        if currency not in self._rates:
            raise ValueError(f"Unknown currency: {currency}")
        return self._rates[currency]
