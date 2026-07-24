"""Savings engine. Public tariff is the anchor, discounts come off it."""

from config import COUNTRIES, FLEET_BANDS, CONSUMPTION_BANDS


def fleet_band_index(vehicles):
    for i, (low, high) in enumerate(FLEET_BANDS):
        if vehicles >= low and (high is None or vehicles <= high):
            return i
    return len(FLEET_BANDS) - 1


def consumption_band_index(kwh_per_vehicle):
    idx = None
    for i, threshold in enumerate(CONSUMPTION_BANDS):
        if kwh_per_vehicle > threshold:
            idx = i
    return idx


def get_discount(country, vehicles, kwh_per_vehicle, months_live=12):
    """Return (discount, status) where status is one of grid/entry/public."""
    c = COUNTRIES[country]
    f = fleet_band_index(vehicles)
    k = consumption_band_index(kwh_per_vehicle)
    if k is None:
        if months_live < 3:
            return c["entry_discount"], "entry"
        return 0.0, "public"
    return c["discounts"][f][k], "grid"


def simulate(country, vehicles, kwh_per_vehicle, months_live=12):
    c = COUNTRIES[country]
    discount, status = get_discount(country, vehicles, kwh_per_vehicle, months_live)

    public = c["public_tariff"]
    rate = public * (1 - discount)
    total_kwh = vehicles * kwh_per_vehicle

    cost_public = total_kwh * public
    cost_pd = total_kwh * rate
    savings = cost_public - cost_pd

    return {
        "country": country,
        "country_name": c["name"],
        "currency": c["currency"],
        "symbol": c["symbol"],
        "vehicles": vehicles,
        "kwh_per_vehicle": kwh_per_vehicle,
        "total_kwh": total_kwh,
        "discount": discount,
        "status": status,
        "public_tariff": public,
        "your_rate": rate,
        "cost_public": cost_public,
        "cost_powerdot": cost_pd,
        "savings_month": savings,
        "savings_year": savings * 12,
        "savings_per_vehicle": savings / vehicles if vehicles else 0,
        "fleet_band": fleet_band_index(vehicles),
        "consumption_band": consumption_band_index(kwh_per_vehicle),
    }


def next_tier(country, vehicles, kwh_per_vehicle, months_live=12):
    """What the fleet gains by reaching the next consumption band."""
    k = consumption_band_index(kwh_per_vehicle)
    nxt = 0 if k is None else k + 1
    if nxt >= len(CONSUMPTION_BANDS):
        return None
    target = CONSUMPTION_BANDS[nxt] + 1
    now = simulate(country, vehicles, kwh_per_vehicle, months_live)
    then = simulate(country, vehicles, target, months_live)
    return {
        "target_kwh": target,
        "discount": then["discount"],
        "extra_savings": then["savings_month"] - now["savings_month"],
    }


def discount_grid(country):
    return COUNTRIES[country]["discounts"]
