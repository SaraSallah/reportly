import requests

URL = "https://open.er-api.com/v6/latest/{base}"


class ExchangeRateError(Exception):
    pass


def get_exchange_rate(base, target):
    response = requests.get(URL.format(base=base), timeout=10)
    response.raise_for_status()
    data = response.json()

    # The API answers 200 even for unknown currencies.
    if data.get("result") != "success":
        raise ExchangeRateError(
            f"Could not get rates for {base}: {data.get('error-type', 'unknown error')}"
        )
    if target not in data["rates"]:
        raise ExchangeRateError(f"Unsupported currency: {target}")
    return data["rates"][target]
