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

    ticker = sys.argv[1].upper()

    if ticker in STOCKS:
        company = None
        for name, symbol in COMPANIES.items():
            if symbol == ticker:
                company = name
                break

        price = STOCKS[ticker]
        print(f"{company} {price}")
    else:
        print("Unknown ticker")


if __name__ == "__main__":
    main()
