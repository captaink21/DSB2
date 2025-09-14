import sys

COMPANIES = {
    'Apple': 'AAPL',
    'Microsoft': 'MSFT',
    'Netflix': 'NFLX',
    'Tesla': 'TSLA',
    'Nokia': 'NOK'
}

STOCKS = {
    'AAPL': 287.73,
    'MSFT': 173.79,
    'NFLX': 416.90,
    'TSLA': 724.88,
    'NOK': 3.37
}


def main():
    if len(sys.argv) != 2:
        return

    input_str = sys.argv[1]
    parts = [part.strip() for part in input_str.split(",")]

    if any(part == "" for part in parts):
        return

    for title in parts:
        ticker = title.upper()
        if ticker in STOCKS:
            company = None
            for name, symbol in COMPANIES.items():
                if symbol == ticker:
                    company = name
                    break
            print(f"{ticker} is a ticker symbol for {company}")
            continue

        company = title.capitalize()
        if company in COMPANIES:
            ticker = COMPANIES[company]
            price = STOCKS[ticker]
            print(f"{company} stock price is {price}")
            continue

        print(f"{title} is an unknown company or an unknown ticker symbol")


if __name__ == "__main__":
    main()
