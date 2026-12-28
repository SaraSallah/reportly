import requests

API_URL = "https://open.er-api.com/v6/latest/"


def get_currency_rates_for_base(base_code):
    try:
        response = requests.get(
            f"{API_URL}{base_code}",
            timeout=15,
        )
        response.raise_for_status()

        data = response.json()

        if data.get("result") != "success":
            raise ValueError("API request was unsuccessful")

        return data

    except requests.RequestException as e:
        print(f"Error fetching currency rates: {e}")
        return None


def get_daily_currency_rates():
    return get_currency_rates_for_base("USD")