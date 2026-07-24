"""Powerdot brand tokens, dark theme, matching the Uber x Powerdot calculator."""

CYAN = "#00C0F3"
CYAN_DARK = "#0099C2"
LIME = "#96FF46"
BG = "#0E0E10"
CARD = "#1A1A1D"
CARD_ALT = "#242428"
CARD_CYAN = "#13303B"
BORDER = "#2E2E33"
TEXT = "#FFFFFF"
MUTED = "#9E9E9E"

FONT = "'Roboto', -apple-system, BlinkMacSystemFont, sans-serif"
MONO = "'Roboto Mono', 'SF Mono', Menlo, monospace"

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&family=Roboto+Mono:wght@400;500;700&display=swap');

.stApp {{ background: {BG}; }}
html, body, [class*="css"], .stMarkdown, .stSlider, .stSelectbox, .stRadio {{
    font-family: {FONT};
    color: {TEXT};
}}
h1, h2, h3 {{ font-family: {FONT}; color: {TEXT}; font-weight: 400; }}
h1 {{ font-size: 2rem; letter-spacing: -0.01em; }}

section[data-testid="stSidebar"] {{
    background: {CARD};
    border-right: 1px solid {BORDER};
}}
section[data-testid="stSidebar"] * {{ color: {TEXT}; }}
section[data-testid="stSidebar"] label {{
    font-size: 0.85rem !important;
    font-weight: 400 !important;
    color: {TEXT} !important;
}}

/* Sliders */
div[data-testid="stSlider"] div[role="slider"] {{
    background-color: {CYAN} !important;
    border: 3px solid {BG} !important;
    box-shadow: 0 0 0 1px {CYAN} !important;
    height: 22px !important; width: 22px !important;
}}
div[data-testid="stSlider"] > div > div > div > div {{
    background: linear-gradient(90deg, {CYAN} 0%, {LIME} 100%) !important;
}}
div[data-testid="stSlider"] > div > div > div {{
    background-color: {BORDER} !important;
    height: 6px !important; border-radius: 3px !important;
}}
div[data-testid="stSlider"] div[data-testid="stTickBarMin"],
div[data-testid="stSlider"] div[data-testid="stTickBarMax"] {{
    font-family: {MONO}; font-size: 0.7rem; color: {MUTED};
}}
div[data-baseweb="tooltip"] {{
    background: {CYAN} !important; color: {BG} !important;
    font-family: {MONO} !important; font-weight: 700 !important;
}}

div[data-baseweb="select"] > div {{
    background: {CARD_ALT} !important;
    border-color: {BORDER} !important;
    color: {TEXT} !important;
}}

/* Hero */
.pd-hero {{
    background: {CARD}; border-radius: 14px;
    padding: 2.2rem 1.5rem; text-align: center; margin-bottom: 1rem;
}}
.pd-hero .lbl {{ color: {MUTED}; font-size: 0.95rem; margin-bottom: 0.4rem; }}
.pd-hero .big {{
    font-family: {MONO}; font-size: 4.2rem; font-weight: 700;
    color: {LIME}; line-height: 1; letter-spacing: -0.03em;
}}
.pd-hero .sub {{ color: {MUTED}; font-size: 0.9rem; margin-top: 0.5rem; }}
.pd-chip {{
    display: inline-block; background: {CARD_CYAN}; color: {CYAN};
    font-size: 1.15rem; font-weight: 700; padding: 0.55rem 1.5rem;
    border-radius: 999px; margin-top: 1.1rem;
}}

/* Comparison rows */
.pd-row {{
    background: {CARD_ALT}; border-radius: 10px;
    padding: 1rem 1.3rem; margin-bottom: 0.6rem;
    display: flex; justify-content: space-between; align-items: center;
}}
.pd-row.pd-row-cyan {{ background: {CARD_CYAN}; }}
.pd-row .left {{ color: {MUTED}; font-size: 0.95rem; }}
.pd-row .right {{ text-align: right; }}
.pd-row .amt {{ font-family: {MONO}; font-size: 1.25rem; font-weight: 700; color: {TEXT}; }}
.pd-row.pd-row-cyan .amt {{ color: {CYAN}; }}
.pd-row .unit {{ font-family: {MONO}; font-size: 0.78rem; color: {MUTED}; }}
.pd-row.pd-row-cyan .unit {{ color: {CYAN}; opacity: 0.8; }}

.pd-note {{
    background: {CARD}; border-radius: 10px; padding: 1.1rem 1.3rem;
    color: {MUTED}; font-size: 0.9rem; text-align: center; margin-top: 0.8rem;
}}
.pd-note b {{ color: {TEXT}; }}
.pd-foot {{ color: {MUTED}; font-size: 0.72rem; margin-top: 1.5rem; line-height: 1.5; }}

/* Stats */
.pd-stat {{
    background: {CARD}; border-radius: 10px; padding: 1rem 1.2rem; text-align: center;
}}
.pd-stat .k {{
    font-size: 0.68rem; letter-spacing: 0.1em; text-transform: uppercase;
    color: {MUTED}; font-weight: 500;
}}
.pd-stat .v {{
    font-family: {MONO}; font-size: 1.6rem; font-weight: 700; color: {TEXT}; margin-top: 0.3rem;
}}
.pd-stat .v.lime {{ color: {LIME}; }}
.pd-stat .v.cyan {{ color: {CYAN}; }}

/* Grid table */
.pd-grid {{ width: 100%; border-collapse: separate; border-spacing: 4px; font-family: {MONO}; }}
.pd-grid th {{
    background: transparent; color: {MUTED}; font-family: {FONT};
    font-size: 0.72rem; font-weight: 500; padding: 0.5rem 0.4rem; text-align: center;
}}
.pd-grid td {{
    background: {CARD_ALT}; color: {TEXT}; text-align: center;
    padding: 0.7rem 0.4rem; border-radius: 6px; font-size: 0.95rem; font-weight: 500;
}}
.pd-grid td.rowlbl {{
    background: transparent; color: {MUTED}; font-family: {FONT};
    font-size: 0.75rem; text-align: right; padding-right: 0.7rem;
}}
.pd-grid td.hit {{ background: {LIME}; color: {BG}; font-weight: 700; }}
.pd-grid td.near {{ background: {CARD_CYAN}; color: {CYAN}; }}

div[data-testid="stAlert"] {{ border-radius: 10px; background: {CARD}; }}
#MainMenu, footer, header {{ visibility: hidden; }}
</style>
"""
