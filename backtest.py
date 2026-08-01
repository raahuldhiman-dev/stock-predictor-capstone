"""Walk-forward backtesting entrypoint (skeleton)."""
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", default="RELIANCE.NS")
    parser.add_argument("--model", choices=["lstm", "prophet", "xgboost"], default="lstm")
    args = parser.parse_args()
    print(f"Backtest {args.model} on {args.ticker}")


if __name__ == "__main__":
    main()