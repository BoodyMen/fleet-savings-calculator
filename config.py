"""
Powerdot B2B Fleet Discount Grids - Q2 2026
Source: One_True_Pricing_Table_per_Country.pptx

Model: the public (B2C) tariff is the anchor. Everything below it is a discount %.

Grid logic:
  Rows    = EV fleet size band
  Columns = average kWh/month per user
  Value   = % discount off the public tariff

Entry discount applies for the first 3 months after B2B integration.
If after 3 months the fleet has not reached 100 kWh/month per user,
Powerdot reserves the right to reapply the public tariff (0% discount).

All 100 discount cells verified against the deck rates: 1 - (rate / public tariff).
"""

FLEET_BANDS = [(1, 100), (101, 1000), (1001, 5000), (5001, None)]
FLEET_BAND_LABELS = ["1-100", "101-1.000", "1.001-5.000", "+5.001"]

CONSUMPTION_BANDS = [100, 200, 300, 400, 500]

COUNTRIES = {
    "PT": {
        "name": "Portugal",
        "currency": "EUR",
        "symbol": "\u20ac",
        "public_tariff": 0.32,
        "entry_discount": 0.28,
        "discounts": [
            [0.28, 0.34, 0.41, 0.53, 0.63],
            [0.31, 0.38, 0.44, 0.59, 0.69],
            [0.38, 0.44, 0.50, 0.63, 0.72],
            [0.44, 0.50, 0.56, 0.69, 0.78],
        ],
    },
    "ES": {
        "name": "Spain",
        "currency": "EUR",
        "symbol": "\u20ac",
        "public_tariff": 0.48,
        "entry_discount": 0.25,
        "discounts": [
            [0.27, 0.40, 0.44, 0.46, 0.46],
            [0.29, 0.42, 0.44, 0.46, 0.46],
            [0.31, 0.44, 0.46, 0.46, 0.46],
            [0.33, 0.46, 0.46, 0.46, 0.46],
        ],
    },
    "FR": {
        "name": "France",
        "currency": "EUR",
        "symbol": "\u20ac",
        "public_tariff": 0.48,
        "entry_discount": 0.27,
        "discounts": [
            [0.27, 0.33, 0.42, 0.46, 0.50],
            [0.29, 0.35, 0.44, 0.48, 0.52],
            [0.31, 0.38, 0.46, 0.50, 0.54],
            [0.33, 0.40, 0.48, 0.52, 0.56],
        ],
    },
    "BE": {
        "name": "Belgium",
        "currency": "EUR",
        "symbol": "\u20ac",
        "public_tariff": 0.63,
        "entry_discount": 0.25,
        "discounts": [
            [0.33, 0.51, 0.57, 0.60, 0.62],
            [0.35, 0.52, 0.57, 0.60, 0.62],
            [0.35, 0.52, 0.59, 0.62, 0.63],
            [0.37, 0.54, 0.59, 0.62, 0.63],
        ],
    },
    "PL": {
        "name": "Poland",
        "currency": "PLN",
        "symbol": "PLN ",
        "public_tariff": 2.55,
        "entry_discount": 0.18,
        "discounts": [
            [0.20, 0.28, 0.31, 0.32, 0.33],
            [0.21, 0.29, 0.31, 0.33, 0.34],
            [0.22, 0.29, 0.32, 0.33, 0.34],
            [0.22, 0.30, 0.33, 0.34, 0.35],
        ],
    },
}
