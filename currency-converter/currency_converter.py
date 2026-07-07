"""
Converts between world currencies. It first tries to pull today's rates from a
free exchange-rate API; if you're offline or the service is down, it quietly
falls back to a bundled set of approximate rates so it never just breaks.

Needs the requests library:  pip install requests
"""
OFFLINE_RATES = {  # baseline USD rates, only used when the live API can't be reached
    "USD": 1.0, "EUR": 0.92, "GBP": 0.79, "INR": 83.5,
    "JPY": 156.0, "AUD": 1.5, "CAD": 1.37, "CNY": 7.25,
}


def fetch_rates(base="USD"):
    try:
        import requests
        response = requests.get(f"https://open.er-api.com/v6/latest/{base}", timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("result") == "success":
            return data["rates"], "live"
    except Exception:
        pass
    return OFFLINE_RATES, "offline (approximate)"


def convert(amount, source, target, rates):
    # rates are relative to USD/base; go through the base currency
    return amount / rates[source] * rates[target]


if __name__ == "__main__":
    rates, mode = fetch_rates()
    print(f"Currency Converter ({mode} rates)")
    print("Available:", ", ".join(sorted(rates)[:20]), "...")

    source = input("From currency (e.g. USD): ").strip().upper()
    target = input("To currency (e.g. INR): ").strip().upper()
    amount = float(input("Amount: "))

    if source not in rates or target not in rates:
        print("Unknown currency code.")
    else:
        result = convert(amount, source, target, rates)
        print(f"\n{amount:,.2f} {source} = {result:,.2f} {target}")
