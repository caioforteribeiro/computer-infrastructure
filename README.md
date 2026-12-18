# Automating fetching and plotting stock data
**Author:** Caio Forte Ribeiro

This project downloads five days of hourly share prices for NVIDIA, Broadcom, Arm, AMD and IBM from Yahoo Finance, plots how each company's closing price has changed, and runs this automatically every Wednesday morning using GitHub Actions.

The work is done in four parts, all explained in the notebook [`problems.ipynb`](problems.ipynb):

1. **Downloading** the data with a function called `get_data()` and saving it in the folder `data/`.
2. **Plotting** the percentage change in closing price with a function called `plot_data()` and saving it in the folder `plots/`.
3. **An executable script**, `stocks.py`, that runs both functions from the terminal.
4. **A GitHub Actions workflow** that runs the script on a schedule.

## Quick start

You need Python 3.14 or later, git, and an internet connection, the script downloads live data.

```bash
git clone <https://github.com/caioforteribeiro/computer-infrastructure>
cd <computer-infrastructure>
pip install -r requirements.txt
jupyter notebook problems.ipynb
```

Run `jupyter notebook` from the root of the repository (the folder with `problems.ipynb` in it), because the notebook saves files in `data/` and `plots/` relative to where it is started. In the notebook, choose **Kernel > Restart & Run All** to run everything.

If you prefer to keep the packages separate from your other Python projects, create a virtual environment first, between `cd` and `pip install`:

```bash
python -m venv .venv
source .venv/bin/activate           # on Windows: .venv\Scripts\activate
```

## Running the script without the notebook

From the root of the repository:

```bash
python stocks.py        # any system, including Windows
./stocks.py             # Linux, macOS, WSL or Git Bash
```

Either way, it downloads the latest hourly data, saves it as `data/YYYYMMDD-HHmmss.csv`, and saves the plot as `plots/YYYYMMDD-HHmmss.png`. The timestamp is the time of the download, in the clock time of the machine it ran on.

`./stocks.py` needs the file to be marked as executable, which it is in this repository. Plain Windows (Command Prompt and PowerShell) doesn't support the `./` form, so use `python stocks.py` instead.

## What's in the repository

| Path | What it is |
|---|---|
| `problems.ipynb` | The notebook: code and explanations for all four problems |
| `stocks.py` | The script: `get_data()`, `plot_data()`, and the code that runs them |
| `.github/workflows/stocks.yml` | The GitHub Actions workflow |
| `requirements.txt` | The Python packages needed |
| `data/` | Downloaded data, one CSV per download, named `YYYYMMDD-HHmmss.csv` |
| `plots/` | Plots, one PNG per download, with the same name as its corresponding data file |

The `data` and `plots` folders are created by the code if they don't exist. Running the notebook or the script adds a new CSV and PNG each time.

## Automation with GitHub Actions

The workflow in `.github/workflows/stocks.yml`:

- runs `stocks.py` every **Wednesday at 08:00 UTC**;
- can also be started by hand from the repository's **Actions** tab with **Run workflow** (good if you want to test it!);
- checks out the repository, sets up Python, installs `requirements.txt`, runs the script, and then uploads the `data` and `plots` folders as an **artifact**.

To see the output of a run, open the run in the Actions tab and scroll to the **Artifacts** section at the bottom of its summary page. The files are an artifact because the machine that runs the workflow is deleted when the job ends, so anything the script creates there would otherwise be lost.

**Note:** Scheduled workflows only run from the repository's default branch. In a public repository, GitHub switches them off after 60 days with no activity, and they can be turned back on from the Actions tab.

## Troubleshooting

- **The download fails or returns nothing.** The data comes from Yahoo Finance through the [`yfinance`](https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html) package, which uses Yahoo's public data rather than an official API, so it can occasionally fail or change. The code raises an error and doesn't save an incomplete file. Check your connection and try again.
- **A broken CSV in `data/`.** `plot_data()` uses the most recent file in `data/`. If a bad or empty file is the newest, delete it and run the download again.
- **`ModuleNotFoundError` in the notebook.** The notebook is probably using a different Python from the one you installed the packages into. Start Jupyter from the same terminal (and virtual environment) where you ran `pip install`.
- **Hourly data has gaps.** The market is only open at certain hours, so the lines in the plot have straight stretches overnight and at weekends.

For any other issues or queries, please [send me a message](mailto:caio.forteribeiro@gmail.com).