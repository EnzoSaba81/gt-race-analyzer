# GT Race Analyzer

Python and SQL project that analyzes race pace in GT endurance racing, using real lap data.

> **Status:** work in progress.

## Features

- Explores the available championships, classes and events (`explore.py`).
- Compares best lap and average race pace for every driver in a race (`compare.py`).

The current analysis covers the LMGT3 class at the 2025 WEC round in Interlagos.

## How Race Pace Is Calculated

A plain average is misleading, because it includes pit stops and slow laps. Only these laps are used:

- Laps under green flag.
- Laps without a pit stop.
- Laps within 107% of the driver's own best lap.

## Setup

```bash
git clone https://github.com/EnzoSaba81/gt-race-analyzer.git
cd gt-race-analyzer
python -m venv .venv
source .venv/bin/activate
pip install duckdb
```

Download the database (about 190 MB). It is not included in this repository:

```bash
mkdir data
curl -L -o data/imsa.duckdb https://huggingface.co/datasets/tobil/imsa/resolve/main/imsa.duckdb
```

## Usage

```bash
python compare.py
```

Example output (first rows):

```text
Driver                    Car   Laps  Best lap   Avg lap
Dudu Barrichello          #10     82  1:34.463  1:36.174
Jose Maria Lopez          #87     75  1:34.725  1:35.962
Ben Tuck                  #77     59  1:34.829  1:36.520
```

## Data Source

Lap data comes from the [tobil/imsa](https://huggingface.co/datasets/tobil/imsa) dataset on Hugging Face (MIT license).

## Roadmap

- [ ] Compare two drivers by sector
- [ ] Analyze pit stops and tire age
- [ ] Build an API with FastAPI
- [ ] Add automated tests

## Author

**Enzo Saba**, Computer Science student at Universidad de la República (Udelar).

- GitHub: [@EnzoSaba81](https://github.com/EnzoSaba81)