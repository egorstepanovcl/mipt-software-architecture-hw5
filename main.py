from converters import RateProvider, CurrencyConverter

SUPPORTED_CURRENCIES = ["RUB", "EUR", "GBP", "CNY"]


def main():
    amount = int(input("Введите значение в USD: \n"))

    rate_provider = RateProvider()
    converter = CurrencyConverter(rate_provider)

    for currency in SUPPORTED_CURRENCIES:
        result = converter.convert(amount, currency)
        print(f"{amount} USD to {currency}: {result:.2f}")


if __name__ == "__main__":
    main()
