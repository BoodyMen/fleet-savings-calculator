# Powerdot Fleet Savings Calculator

Shows a fleet how much it saves against the public tariff.
Q2 2026 discount grids for PT, ES, FR, BE, PL. English, Portuguese, French.

## Run

```bash
pip3 install streamlit
streamlit run app.py
```

Opens in your browser. Sliders are in the left sidebar.

## Files

| File | What it is |
|---|---|
| `config.py` | The discount grids. Public tariff plus % off, per country. |
| `i18n.py` | All three languages. Every piece of text lives here. |
| `simulator.py` | The maths. Looks up the discount, works out the saving. |
| `app.py` | The screen. |
| `brand.py` | Colours and fonts. |

## How the pricing works

Public tariff is the anchor. Discount comes off it.

Rows are fleet size. Columns are average kWh per vehicle per month.
Below 100 kWh per vehicle: entry discount for 3 months, then the public
tariff can be reapplied.

All 100 discount cells were checked against the deck: `1 - (rate / public tariff)`.
Zero mismatches.

## Changing things

New discounts: edit `config.py`.
New wording: edit `i18n.py`. Keep the same keys in all three languages.
New colours: edit `brand.py`.
