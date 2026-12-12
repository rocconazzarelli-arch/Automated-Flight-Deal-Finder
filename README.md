<picture><source media="(prefers-color-scheme: dark)" srcset="docs/cover-dark.svg"><img src="docs/cover-light.svg" alt="A globe with six routes leaving São Paulo, and the lowest fare found for each: Salvador 145 euros, Manaus 196, Cancún 329, Mexico City 362, Guatemala City 635, Liberia 1,051" width="100%"></picture>

# Automated Flight Deal Finder

It searches the same round trips again and again, remembers every fare it sees, and sends a message to your phone
when a price is low *for that route*, not just low.

Between April and May 2026 it collected **319,754 fares** on six routes from São Paulo. Everything on this page comes
from those searches, which are in [`results/`](results).

| Route | Fares seen | Days covered | Lowest round trip |
|---|---:|---:|---:|
| Salvador (SSA) | 10,337 | 4 | **€145** |
| Manaus (MAO) | 48,236 | 17 | **€196** |
| Cancún (CUN) | 107,114 | 27 | **€329** |
| Mexico City (MEX) | 107,447 | 27 | **€362** |
| Guatemala City (GUA) | 43,104 | 24 | **€635** |
| Liberia, Costa Rica (LIR) | 3,516 | 3 | **€1,051** |

## Moving by one day changes the price

Each square is a pair of dates for the same trip. The bot moves the departure and the return around the dates you
ask for, and finds the cheap corner by itself.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/fares-dark.svg"><img src="docs/fares-light.svg" alt="Lowest fare from São Paulo to Cancún for every pair of departure and return dates; the cheapest is 329 euros, out on 30 July and back on 6 August" width="100%"></picture>

## How it works

1. **Search.** Selenium opens the results page for each pair of dates, waits for the fares to load and reads them. If the
   site asks to prove you are human, the bot stops and waits for you.
2. **Filter.** Flights that take too long are dropped, and the others get a score that weighs price against duration.
3. **Remember.** Every fare goes into an Excel file per route, with a summary and a
   [price chart](results/price_chart_roundtrip_GRU-MEX.png).
4. **Judge.** A fare triggers an alert when it is in the cheapest 10% of the route's history, and either at
   least 6% below the average or a new minimum.
5. **Estimate.** A linear regression on the days left before the flight, blended with the recent prices, gives an
   estimate for 30, 14 and 7 days before departure, with a confidence level.

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python flight_deal_finder.py
```

Set up to three routes in `MANUAL_ROUTES`, at the top of `flight_deal_finder.py`. Phone notifications use
[Pushover](https://pushover.net) and are optional: copy `.env.example` and add your keys. `search_ui.py` is a small
window to look up airports and pick dates.

| File | Contents |
|---|---|
| `flight_deal_finder.py` | Search, filters, history, forecast, alerts and Excel reports |
| `flight_utils.py`, `notifications.py` | Dates, browser helpers and messages |
| `search_ui.py` | Window with airport search and calendar |
| `results/` | The collected fares and charts |

## Notes

The bot reads a website built for people, so it may need small fixes when that site changes. Automated access must respect
the terms of the site you use. The forecast is an experiment on the collected prices and does not guarantee future
fares.

An independent educational project, not affiliated with Kayak or any airline or travel provider.
