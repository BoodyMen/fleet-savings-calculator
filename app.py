import streamlit as st

import brand as B
from config import COUNTRIES, FLEET_BAND_LABELS, CONSUMPTION_BANDS
from hubspot import get_hubspot_form_config
from i18n import LANGS, t
from simulator import simulate, next_tier, discount_grid

st.set_page_config(page_title="Powerdot Fleet Savings", page_icon="\u26a1", layout="centered")
st.markdown(B.CSS, unsafe_allow_html=True)


def money(sym, v, dp=2):
    return f"{sym}{v:,.{dp}f}"


header_brand, header_language = st.columns([3, 1])
with header_brand:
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
with header_language:
    lang = st.selectbox(
        "Language / Idioma / Langue",
        list(LANGS),
        format_func=lambda k: LANGS[k],
        label_visibility="collapsed",
    )
st.title(t(lang, "title"))
st.caption(t(lang, "intro"))

with st.container(border=True):
    st.markdown(f"<div class='pd-section-label'>{t(lang, 'fleet_inputs')}</div>", unsafe_allow_html=True)
    control_cols = st.columns(3)
    with control_cols[0]:
        country = st.selectbox(
            t(lang, "market"), list(COUNTRIES), index=0,
            format_func=lambda k: COUNTRIES[k]["name"],
        )
    with control_cols[1]:
        fleet_options = {
            t(lang, "fleet_option_small"): 50,
            t(lang, "fleet_option_medium"): 500,
            t(lang, "fleet_option_large"): 2500,
            t(lang, "fleet_option_xlarge"): 6000,
        }
        vehicles = fleet_options[
            st.selectbox(t(lang, "fleet_size"), list(fleet_options))
        ]
    with control_cols[2]:
        usage_options = {
            t(lang, "usage_option_100"): 101,
            t(lang, "usage_option_200"): 201,
            t(lang, "usage_option_300"): 301,
            t(lang, "usage_option_400"): 401,
            t(lang, "usage_option_500"): 501,
        }
        kwh = usage_options[
            st.selectbox(t(lang, "kwh_user"), list(usage_options), index=2)
        ]

c = COUNTRIES[country]
sym = c["symbol"]
r = simulate(country, vehicles, kwh)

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

st.markdown(f"<div class='pd-foot'>{t(lang,'footer')}</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown(f"<div class='pd-section-label'>{t(lang, 'contact_title')}</div>", unsafe_allow_html=True)
st.caption(t(lang, 'contact_intro'))

hubspot = get_hubspot_form_config(lang)
form_html = f"""
<script src="https://js.hsforms.net/forms/embed/5796726.js" defer></script>
<div class="hs-form-frame"
     data-region="{hubspot['region']}"
     data-form-id="{hubspot['form_id']}"
     data-portal-id="{hubspot['portal_id']}"></div>
"""
st.components.v1.html(form_html, height=460, scrolling=True)
