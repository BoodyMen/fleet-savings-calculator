import streamlit as st

import brand as B
from config import COUNTRIES, FLEET_BAND_LABELS, CONSUMPTION_BANDS
from i18n import LANGS, t
from simulator import simulate, next_tier, discount_grid

st.set_page_config(page_title="Powerdot Fleet Savings", page_icon="⚡", layout="centered")
st.markdown(B.CSS, unsafe_allow_html=True)


def money(sym, v, dp=2):
    return f"{sym}{v:,.{dp}f}"


with st.sidebar:
    st.markdown(
        """
        <div class="pd-sidebar-brand">
          <span class="pd-mark"></span>
          <span class="pd-wordmark">powerdot</span>
        </div>
        <div class="pd-sidebar-kicker">FLEET ENERGY</div>
        """,
        unsafe_allow_html=True,
    )
    lang = st.selectbox("Language / Idioma / Langue", list(LANGS), format_func=lambda k: LANGS[k])

st.markdown(
    """
    <div class="pd-header">
      <div class="pd-brand-lockup">
        <span class="pd-mark"></span>
        <span class="pd-wordmark">powerdot</span>
      </div>
      <div class="pd-header-tag">B2B CHARGING</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.title(t(lang, "title"))
st.caption(t(lang, "intro"))

with st.container(border=True):
    st.markdown("<div class='pd-section-label'>YOUR FLEET</div>", unsafe_allow_html=True)
    control_cols = st.columns(4)
    with control_cols[0]:
        country = st.selectbox(
            t(lang, "market"), list(COUNTRIES), index=0,
            format_func=lambda k: COUNTRIES[k]["name"],
        )
    with control_cols[1]:
        vehicles = st.slider(t(lang, "fleet_size"), 1, 8000, 250, step=1)
    with control_cols[2]:
        kwh = st.slider(t(lang, "kwh_user"), 0, 800, 350, step=10)
    with control_cols[3]:
        months = st.slider(t(lang, "months"), 0, 36, 12)

c = COUNTRIES[country]
sym = c["symbol"]
r = simulate(country, vehicles, kwh, months)

# Hero
st.markdown(
    f"""
    <div class="pd-hero">
      <div class="lbl">{t(lang,'savings_label')}</div>
      <div class="big">{money(sym, r['savings_month'], 0)}</div>
      <div class="sub">{t(lang,'vs_public')} &middot; {t(lang,'per_month')}</div>
      <div class="pd-chip">{r['discount']:.0%}{t(lang,'cheaper')}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Comparison rows
st.markdown(
    f"""
    <div class="pd-row">
      <div class="left">{t(lang,'you_pay_public')}</div>
      <div class="right">
        <div class="amt">{money(sym, r['cost_public'], 0)}</div>
        <div class="unit">{money(sym, r['public_tariff'], 2)}/kWh</div>
      </div>
    </div>
    <div class="pd-row pd-row-cyan">
      <div class="left">{t(lang,'you_pay_pd')}</div>
      <div class="right">
        <div class="amt">{money(sym, r['cost_powerdot'], 0)}</div>
        <div class="unit">{money(sym, r['your_rate'], 2)}/kWh</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Stats
a, b, d = st.columns(3)
a.markdown(
    f"<div class='pd-stat'><div class='k'>{t(lang,'per_year')}</div>"
    f"<div class='v lime'>{money(sym, r['savings_year'], 0)}</div></div>",
    unsafe_allow_html=True,
)
b.markdown(
    f"<div class='pd-stat'><div class='k'>{t(lang,'per_vehicle')}</div>"
    f"<div class='v'>{money(sym, r['savings_per_vehicle'], 0)}</div></div>",
    unsafe_allow_html=True,
)
d.markdown(
    f"<div class='pd-stat'><div class='k'>{t(lang,'total_kwh')}</div>"
    f"<div class='v cyan'>{r['total_kwh']:,.0f}</div></div>",
    unsafe_allow_html=True,
)

# Status notes
if r["status"] == "entry":
    st.info(t(lang, "below_floor_entry"))
elif r["status"] == "public":
    st.warning(t(lang, "below_floor_after"))
else:
    nt = next_tier(country, vehicles, kwh, months)
    if nt:
        disc_txt = f"{nt['discount']:.0%}"
        amt_txt = money(sym, nt["extra_savings"], 0)
        msg = t(lang, "next_tier_msg", kwh=nt["target_kwh"], disc=disc_txt, amount=amt_txt)
        st.markdown(f"<div class='pd-note'>{msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='pd-note'>{t(lang,'top_tier')}</div>", unsafe_allow_html=True)

# Grid
st.markdown("---")
st.subheader(t(lang, "grid_title"))
st.caption(t(lang, "grid_caption"))

g = discount_grid(country)
cols = t(lang, "cols")
bands = t(lang, "fleet_bands")
fi, ki = r["fleet_band"], r["consumption_band"]

html = "<table class='pd-grid'><tr><th></th>"
for cl in cols:
    html += f"<th>{cl}</th>"
html += "</tr>"
for i, row in enumerate(g):
    html += f"<tr><td class='rowlbl'>{bands[i]}</td>"
    for j, val in enumerate(row):
        cls = ""
        if ki is not None:
            if i == fi and j == ki:
                cls = " class='hit'"
            elif i == fi or j == ki:
                cls = " class='near'"
        html += f"<td{cls}>{val:.0%}</td>"
    html += "</tr>"
html += "</table>"
st.markdown(html, unsafe_allow_html=True)

x, y = st.columns(2)
x.markdown(
    f"<div class='pd-stat'><div class='k'>{t(lang,'public_tariff')}</div>"
    f"<div class='v'>{money(sym, c['public_tariff'], 2)}</div></div>",
    unsafe_allow_html=True,
)
y.markdown(
    f"<div class='pd-stat'><div class='k'>{t(lang,'entry_discount')}</div>"
    f"<div class='v cyan'>{c['entry_discount']:.0%}</div></div>",
    unsafe_allow_html=True,
)

st.markdown(f"<div class='pd-foot'>{t(lang,'footer')}</div>", unsafe_allow_html=True)
