#!/usr/bin/env python3

# Stock market data from Yahoo Finance
import yfinance as yf

# Data frames
import pandas as pd

# Folders and file paths
import os

# Dates and times
import datetime as dt

# Plotting
import matplotlib.pyplot as plt

# Finding files
import glob

# Formatting the dates on the plot
import matplotlib.dates as mdates

# Ticker symbol and company names
COMPANIES = {
    "NVDA": "NVIDIA",
    "AVGO": "Broadcom",
    "ARM": "Arm",
    "AMD": "AMD",
    "IBM": "IBM",
}

def get_data():
    # Download all five companies as tested above
    data = yf.download(list(COMPANIES), period="5d", interval="1h", auto_adjust=True, progress=False, threads=False)

    # Stop if any company is missing (prevents partial files)
    if data.empty or any(ticker not in data["Close"].columns for ticker in COMPANIES):
        raise RuntimeError("Not all the companies were downloaded from Yahoo Finance.")
    
    # Make the data folder if it doesn't already exist
    os.makedirs("data", exist_ok=True)

    # File name with timestamp
    timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    path = os.path.join("data", f"{timestamp}.csv")

    data.to_csv(path)
    print(f"Saved {path}")
    return data

def plot_data():
    latest = sorted(glob.glob(os.path.join("data", "*.csv")))[-1]

    data = pd.read_csv(latest, header=[0, 1], index_col=0)
    close = data["Close"]

    close.index = pd.to_datetime(close.index, utc=True).tz_convert("America/New_York")

    change = (close - close.iloc[0]) / close.iloc[0] * 100

    fig, ax = plt.subplots(figsize=(10, 5))
    for ticker, company in COMPANIES.items():
        ax.plot(change.index, change[ticker], label=f"{company} ({ticker})")

    # Title with the dates the data covers
    
    first = change.index[0].strftime("%d %b %Y")
    last = change.index[-1].strftime("%d %b %Y")
    ax.set_title(f"Change in closing price since first observation, {first} to {last}")
    ax.set_xlabel("Date and time (New York)")
    ax.set_ylabel("Change in closing price (%)")
    ax.legend()

    # Show dates tilted so they don't overlap
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b %H:%M", tz=close.index.tz))
    fig.autofmt_xdate()
    fig.tight_layout()

    # Make the plots folder if needed, and save with the same name as the data file
    os.makedirs("plots", exist_ok=True)
    file_stem = os.path.splitext(os.path.basename(latest))[0]
    path = os.path.join("plots", f"{file_stem}.png")
    fig.savefig(path, dpi=150)
    print(f"Saved {path}")

# Only run the functions when the file is run directly
if __name__ == "__main__":
    get_data()
    plot_data()