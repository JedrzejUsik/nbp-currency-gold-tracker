import requests

#DEFINITIONS

def fetch_currency_rates(currency: str, count: int) -> dict:

    if not isinstance(currency, str):
        raise TypeError("Currency must be a string")
    if not isinstance(count, int) or isinstance(count, bool):
        raise TypeError("Count must be a positive integer")
    if count <= 0:
        raise ValueError("Count must be a positive integer")

    currency = currency.strip()

    if not currency.isascii() or not currency.isalpha():
        raise ValueError("Currency must be an ASCII string")

    currency = currency.upper()
    if len(currency) != 3:
        raise ValueError("Currency must be a 3-character string")

    url = f"https://api.nbp.pl/api/exchangerates/rates/a/{currency}/last/{count}/?format=json"

    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()

# EXECUTE CODE