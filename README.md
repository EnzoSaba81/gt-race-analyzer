# GT Race Analyzer

Command-line tool that analyzes GT endurance races using Python, SQL and real lap data.

Choose any available race from a menu and see who won, how fast each driver was and how much time each team spent in the pits.

> **Status:** work in progress.

## Features

- **Race selection:** choose the championship, class and event from a menu.
- **Race results:** final classification with gaps, calculated from lap data.
- **Race pace:** best lap and average pace for every driver.
- **Sector comparison:** time gained or lost by two drivers in each sector.
- **Pit stops:** number of stops, time spent in the pits and possible drive-through penalties.
- **Tire wear:** how lap times change as the tires get older.

It covers the GTD, GTD PRO and LMGT3 classes in IMSA, WEC and ELMS.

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
python main.py
```

Example: race results for the LMGT3 class at Interlagos, WEC 2025 (first rows):

```text
Pos Car   Team                         Laps        Gap
  1 #87   Akkodis ASP Team              216     +0.000
  2 #81   TF Sport                      216    +37.716
  3 #10   Racing Spirit of Leman        216    +42.565
```

## How It Works

- **Race pace** only uses green flag laps, without a pit stop, within 107% of the driver's own best lap. A plain average would include pit stops and slow laps.
- **Tire wear** also excludes the lap before each pit stop, because drivers slow down to enter the pits.
- **Drive-through penalties** are detected by comparing each stop with the fastest pass through the pit lane in that race.
- **Race results** are sorted by laps completed and then by finish time.

## Limitations

- Time penalties added after the race are not included in the results.
- Penalties are shown as *possible*: a very short stop could be marked by mistake.
- Tire age is estimated, and the tire compound is not available.
- Some events are missing from the dataset.

## Data Source

Lap data comes from the [tobil/imsa](https://huggingface.co/datasets/tobil/imsa) dataset on Hugging Face (MIT license).

## Roadmap

- [ ] Add automated tests

## Author

**Enzo Saba**, Computer Science student at Universidad de la República (Udelar).

- GitHub: [@EnzoSaba81](https://github.com/EnzoSaba81)