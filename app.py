"""
Linear Algebra Interactive Web Application
Home + Menu 1: Vector Operations and Visualization + Menu 2: Geometric Transformations
Run locally:  streamlit run app.py
"""
import base64
import html
import io
import math
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(page_title="Linear Algebra Explorer", page_icon="📐", layout="wide")

# =============================================================================
# >>> EDIT THIS PART: your group information <<<
# =============================================================================
UNIVERSITY_NAME = "President University"
CAMPUS_PATH = "photos/campus.jpeg"   # campus photo for the Home banner (optional)
LOGO_PATH = "photos/logo.png"   # put the campus logo here (PNG). Optional.
COURSE_NAME = "Linear Algebra"
PROJECT_TITLE = "Linear Algebra Explorer"
PROJECT_SUBTITLE = "Development and Deployment of an Interactive Web Application"
GROUP_NUMBER = "Group 7"          # <- change this
MEMBERS = [                        # <- change names, IDs and photo file names
    {"name": "Catherine Nadia Kuwera",   "student_id": "004202500109", "photo": "photo/member1.jpeg"},
    {"name": "Keysha Anjani Hutajulu",   "student_id": "004292500074", "photo": "photo/member2.jpeg"},
    {"name": "Shofia Nur Fadliyah",  "student_id": "004202500021", "photo": "photo/member3.jpeg"},
]
# Put the photo files in the folder named "photos" (next to app.py).
# If a photo is missing, a colored circle with initials is shown instead.
# =============================================================================

# Colors for vectors (clear on the light theme)
BLUE, RED, GREEN, ORANGE, PURPLE = "#1F6FD1", "#D62F3A", "#1E9E6A", "#F08C00", "#7048E8"

PAGE_HOME = "Home"
PAGE_VEC = "Vector Operations"
PAGE_TRF = "Transformations"

# Each page has its own accent color, all built on the same navy base
THEMES = {
    PAGE_HOME: dict(accent="#26428B", deep="#1A2E66", soft="#EEF2FA", line="#D5E0F2", bg1="#E7EEFC", bg2="#FFF1EC"),
    PAGE_VEC:  dict(accent="#0FA3B1", deep="#0B6E87", soft="#E6F7F9", line="#BFE6EB", bg1="#DDF4F7", bg2="#E8EEFC"),
    PAGE_TRF:  dict(accent="#7B3FE4", deep="#4B2A9E", soft="#F2ECFE", line="#D9C9F8", bg1="#EDE4FD", bg2="#FDE8F1"),
}

st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1250px;}
.hero {display:flex; align-items:center; justify-content:space-between; gap:1.5rem;
       padding: 2.2rem 2.2rem; border-radius: 22px; color: white; margin-bottom: 1.4rem;
       background: linear-gradient(135deg, #1A2E66 0%, #26428B 55%, #4A6FC2 100%);
       box-shadow: 0 10px 28px rgba(38,66,139,.28); border-bottom: 6px solid #E31B23;}
.hero .badge {display:inline-block; padding:.25rem .8rem; border-radius:999px; font-size:.82rem;
              background: rgba(255,255,255,.2); margin-bottom:.8rem; letter-spacing:.03em;}
.hero .title {font-size: 2.6rem; font-weight: 800; line-height: 1.15; margin: 0;}
.hero .sub {font-size: 1.1rem; margin-top: .6rem; opacity: .95;}
.hero .logo {background:white; border-radius: 18px; padding: .8rem 1rem; display:flex; align-items:center;}
.hero .logo img {height: 110px; width:auto;}
.member {text-align:center; padding: 1.1rem .5rem; border-radius: 18px; background: #EEF4FB;
         border: 1px solid #D5E3F5;}
.member img.photo {border-radius: 50%; border: 3px solid #26428B;}
.member img.crest {height: 130px; width: auto;}
.member .name {font-weight: 700; margin-top: .6rem; font-size: 1.05rem; color:#10223F;}
.member .nid {color: #5B6B85; font-size: .88rem;}
.card-title {font-size: 1.25rem; font-weight: 700; margin-bottom: .3rem; color:#1A2E66;}
.chip {display:inline-block; padding:.18rem .7rem; margin: .15rem .2rem .15rem 0; border-radius: 999px;
       background: #E3EEFB; border: 1px solid #B9D3F2; color:#1A2E66; font-size: .85rem;}

/* ---- hide default Streamlit chrome -> website look ---- */
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], header[data-testid="stHeader"] {display: none !important;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display: none !important;}
.block-container {padding-top: 0 !important;}
/* ---- top navigation bar ---- */
.st-key-navbar {position: sticky; top: 0; z-index: 999; background: rgba(255,255,255,.96); backdrop-filter: blur(6px);
                border-bottom: 3px solid #E31B23; padding: .55rem 1rem; margin: 0 -1rem 1.6rem -1rem;
                box-shadow: 0 2px 14px rgba(16,34,63,.08);}
.brand {display:flex; align-items:center; gap:.7rem; height:100%;}
.brand img {height: 46px; width:auto;}
.brand .t1 {font-weight: 800; font-size: 1.15rem; color:#1A2E66; line-height: 1.1;}
.brand .t2 {font-size: .78rem; color:#5B6B85;}
.st-key-navbar div[role="radiogroup"] {justify-content: flex-end; gap: .35rem; flex-wrap: wrap;}
.st-key-navbar div[role="radiogroup"] label {padding: .45rem 1.1rem; border-radius: 999px; cursor: pointer; transition: .15s;}
.st-key-navbar div[role="radiogroup"] label:hover {background: #E3EAF8;}
.st-key-navbar div[role="radiogroup"] label > div:first-child {display: none;}
.st-key-navbar div[role="radiogroup"] label:has(input:checked) {background: var(--accent);}
.st-key-navbar div[role="radiogroup"] label:has(input:checked) p {color: white !important; font-weight: 600;}
/* ---- bigger hero, cards, footer ---- */
.hero {padding: 3.4rem 2.6rem !important; border-radius: 26px !important;}
.hero .title {font-size: 3.1rem !important;}
.feat {text-align:center; padding: 1.1rem .8rem; border-radius: 16px; background:#F4F7FD; border:1px solid #DCE6F6;}
.feat .ic {font-size: 1.8rem;} .feat .tt {font-weight:700; color:#1A2E66; margin-top:.2rem;}
.feat .dd {font-size:.88rem; color:#5B6B85;}
.footer {margin-top: 3rem; padding: 1.6rem 1rem; text-align: center; color: #5B6B85; font-size: .88rem;
         border-top: 1px solid #DCE6F6; background: #F4F7FD; border-radius: 16px 16px 0 0;}
.footer b {color: #1A2E66;}

:root {--accent:#26428B; --deep:#1A2E66; --soft:#EEF2FA; --line:#D5E0F2; --bg1:#E7EEFC; --bg2:#FFF1EC;}
.block-container h2, .block-container h3 {color: var(--deep) !important;}
/* ---- hero with blurred campus photo + shapes ---- */
.hero {position: relative !important; overflow: hidden; display: block !important; background: #1A2E66 !important;
       border-bottom: none !important; border-radius: 44px 44px 44px 8px !important;
       padding: 3.4rem 2.6rem 5.4rem 2.6rem !important;
       clip-path: polygon(0 0, 100% 0, 100% calc(100% - 19px), 97.5% calc(100% - 25px), 95% calc(100% - 31px), 92.5% calc(100% - 37px), 90% calc(100% - 43px), 87.5% calc(100% - 48px), 85% calc(100% - 53px), 82.5% calc(100% - 57px), 80% calc(100% - 59px), 77.5% calc(100% - 60px), 75% calc(100% - 60px), 72.5% calc(100% - 58px), 70% calc(100% - 55px), 67.5% calc(100% - 50px), 65% calc(100% - 45px), 62.5% calc(100% - 39px), 60% calc(100% - 33px), 57.5% calc(100% - 27px), 55% calc(100% - 22px), 52.5% calc(100% - 17px), 50% calc(100% - 13px), 47.5% calc(100% - 10px), 45% calc(100% - 8px), 42.5% calc(100% - 8px), 40% calc(100% - 10px), 37.5% calc(100% - 12px), 35% calc(100% - 16px), 32.5% calc(100% - 21px), 30% calc(100% - 27px), 27.5% calc(100% - 33px), 25% calc(100% - 39px), 22.5% calc(100% - 45px), 20% calc(100% - 50px), 17.5% calc(100% - 54px), 15% calc(100% - 57px), 12.5% calc(100% - 59px), 10% calc(100% - 60px), 7.5% calc(100% - 59px), 5% calc(100% - 57px), 2.5% calc(100% - 53px), 0% calc(100% - 49px));}
.hero-bg {position: absolute; inset: -24px; background-size: cover; background-position: center 30%;
          filter: blur(5px) saturate(1.15); opacity: .6; z-index: 0;}
.hero-wash {position: absolute; inset: 0; z-index: 1;
            background: linear-gradient(115deg, rgba(26,46,102,.93) 0%, rgba(38,66,139,.80) 45%, rgba(214,51,108,.45) 80%, rgba(245,184,46,.5) 100%);}
.hero .blob {position: absolute; border-radius: 50%; z-index: 1;}
.hero .b1 {width: 320px; height: 320px; right: -80px; top: -120px; background: rgba(245,184,46,.38);}
.hero .b2 {width: 190px; height: 190px; left: 38%; bottom: -110px; background: rgba(227,27,35,.40);}
.hero .b3 {width: 110px; height: 110px; right: 24%; top: 26px; border: 12px solid rgba(255,255,255,.22);}
.hero .b4 {width: 70px; height: 70px; left: 6%; bottom: 40px; background: rgba(15,163,177,.55);}
.hero .wave {position: absolute; bottom: -1px; left: 0; width: 100%; height: 64px; z-index: 2;}
.hero-in {position: relative; z-index: 3; display: flex; align-items: center; justify-content: space-between; gap: 1.5rem;}
/* ---- page banners (each page has its own accent) ---- */
.pbanner {position: relative; overflow: hidden; border-radius: 44px 12px 44px 12px; padding: 2rem 2.2rem; color: #fff;
          background: linear-gradient(120deg, #1A2E66 0%, #26428B 35%, var(--accent) 100%);
          margin-bottom: 1.4rem; box-shadow: 0 10px 26px rgba(16,34,63,.18);}
.pbanner .c {position: absolute; border-radius: 50%;}
.pbanner .c1 {width: 260px; height: 260px; right: -60px; top: -110px; background: rgba(255,255,255,.14);}
.pbanner .c2 {width: 120px; height: 120px; right: 160px; bottom: -60px; background: rgba(245,184,46,.5);}
.pbanner .c3 {width: 70px; height: 70px; right: 64px; bottom: 24px; border: 8px solid rgba(255,255,255,.35);}
.pb-text {position: relative; z-index: 2; display: flex; gap: 1.1rem; align-items: center;}
.pb-icon {font-size: 2.4rem; background: rgba(255,255,255,.2); width: 72px; height: 72px; flex: none;
          border-radius: 24px 24px 24px 6px; display: flex; align-items: center; justify-content: center;}
.pb-title {font-size: 1.9rem; font-weight: 800; line-height: 1.15;}
.pb-desc {opacity: .93; margin-top: .25rem;}
/* ---- boxes (colored per page) ---- */
[class*="st-key-box_"], .st-key-card_vec, .st-key-card_trf {
    border-radius: 24px 24px 24px 6px; border: 1px solid var(--line); border-top: 5px solid var(--accent);
    background: linear-gradient(180deg, #fff 0%, var(--soft) 100%); padding: 1rem 1.2rem; transition: box-shadow .2s;}
[class*="st-key-box_"]:hover, .st-key-card_vec:hover, .st-key-card_trf:hover {box-shadow: 0 10px 24px rgba(38,66,139,.15);}
.st-key-card_vec {--accent:#0FA3B1; --soft:#E6F7F9; --line:#BFE6EB; border-radius: 40px 10px 40px 10px;}
.st-key-card_trf {--accent:#7B3FE4; --soft:#F2ECFE; --line:#D9C9F8; border-radius: 10px 40px 10px 40px;}
.st-key-card_vec button {background:#0FA3B1 !important; border-color:#0FA3B1 !important; color:#fff !important; border-radius: 999px !important;}
.st-key-card_trf button {background:#7B3FE4 !important; border-color:#7B3FE4 !important; color:#fff !important; border-radius: 999px !important;}
.st-key-card_vec .card-title {color:#0B6E87;} .st-key-card_trf .card-title {color:#4B2A9E;}
.chip.t {background:#DDF3F5; border-color:#9ED8DF; color:#0B6E87;}
.chip.v {background:#EDE4FD; border-color:#CDB6F7; color:#4B2A9E;}
/* ---- varied feature and member cards ---- */
.feat.f0 {background: linear-gradient(160deg,#E8EEFB,#fff); border-color:#C9D7F3; border-radius: 30px 8px 30px 8px;}
.feat.f1 {background: linear-gradient(160deg,#DDF3F5,#fff); border-color:#9ED8DF; border-radius: 8px 30px 8px 30px;}
.feat.f2 {background: linear-gradient(160deg,#FFF1CC,#fff); border-color:#F2D582; border-radius: 30px 8px 30px 8px;}
.feat.f3 {background: linear-gradient(160deg,#EDE4FD,#fff); border-color:#CDB6F7; border-radius: 8px 30px 8px 30px;}
.feat.f0 .tt {color:#26428B;} .feat.f1 .tt {color:#0B6E87;} .feat.f2 .tt {color:#9A6B00;} .feat.f3 .tt {color:#4B2A9E;}
.member.v0 {background: linear-gradient(170deg,#E8EEFB,#fff); border-color:#C9D7F3; border-radius: 60px 14px 60px 14px;}
.member.v1 {background: linear-gradient(170deg,#FDE6E8,#fff); border-color:#F5B9BF; border-radius: 14px 60px 14px 60px;}
.member.v2 {background: linear-gradient(170deg,#DDF3F5,#fff); border-color:#9ED8DF; border-radius: 60px 14px 60px 14px;}
.member.v3 {background: linear-gradient(170deg,#FFF1CC,#fff); border-color:#F2D582; border-radius: 14px 60px 14px 60px;}

/* ---- colorful page background (changes per page) ---- */
[data-testid="stAppViewContainer"], [data-testid="stMain"], .main {background: transparent !important;}
.stApp {
  background:
    radial-gradient(rgba(38,66,139,.10) 1.6px, transparent 1.7px) 0 0 / 28px 28px,
    radial-gradient(circle at 6% 10%,  rgba(245,184,46,.30) 0, transparent 24%),
    radial-gradient(circle at 94% 6%,  rgba(227,27,35,.18) 0, transparent 26%),
    radial-gradient(circle at 90% 62%, color-mix(in srgb, var(--accent) 30%, transparent) 0, transparent 28%),
    radial-gradient(circle at 8% 88%,  rgba(15,163,177,.24) 0, transparent 28%),
    radial-gradient(circle at 55% 100%, rgba(214,51,108,.16) 0, transparent 30%),
    linear-gradient(160deg, var(--bg1) 0%, var(--bg2) 100%) !important;
  background-attachment: fixed !important;
}
.footer {background: rgba(255,255,255,.75) !important;}
/* ---- always readable text (even if the phone/browser is in dark mode) ---- */
.stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] h1, .stApp [data-testid="stMarkdownContainer"] h2,
.stApp [data-testid="stMarkdownContainer"] h3, .stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p, .stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricLabel"] p, .stApp .katex {color: #10223F !important;}
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] p {color: #4A5B78 !important;}
/* ---- phone layout ---- */
@media (max-width: 700px) {
  .block-container {padding-left: .7rem !important; padding-right: .7rem !important;}
  .st-key-navbar {margin: 0 -.7rem 1rem -.7rem !important; padding: .5rem .7rem !important;}
  .hero {padding: 2rem 1.3rem 4.2rem 1.3rem !important; border-radius: 30px 30px 30px 8px !important;}
  .hero .title {font-size: 2.1rem !important;}
  .hero .sub {font-size: .95rem;}
  .hero-in {flex-direction: column; align-items: flex-start;}
  .hero .logo img {height: 70px;}
  .pbanner {padding: 1.3rem 1.2rem; border-radius: 30px 10px 30px 10px;}
  .pb-icon {width: 54px; height: 54px; font-size: 1.8rem;}
  .pb-title {font-size: 1.35rem;}
  .st-key-card_vec, .st-key-card_trf, [class*="st-key-box_"] {padding: .8rem .8rem;}
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def g(x):
    """Format a number nicely (rounded, no '-0')."""
    return f"{round(float(x), 4) + 0.0:g}"


def vtex(v, dim=3):
    """Column vector in LaTeX."""
    return r"\begin{pmatrix}" + r"\\".join(g(x) for x in v[:dim]) + r"\end{pmatrix}"


def mtex(M):
    """Matrix in LaTeX."""
    rows = [" & ".join(g(x) for x in row) for row in M]
    return r"\begin{pmatrix}" + r"\\".join(rows) + r"\end{pmatrix}"


def hex_to_rgba(h, a):
    h = h.lstrip("#")
    r, gr, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{gr},{b},{a})"


def arrow(vec, name, color, origin=(0, 0, 0), dash=None, legend=True):
    return dict(vec=np.array(vec, float), origin=np.array(origin, float),
                name=name, color=color, dash=dash, legend=legend)


def arc_points(a, b, radius, n=30):
    """Points of an arc (in the plane of a and b) that shows the angle between them."""
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-9 or nb < 1e-9:
        return None
    ah, bh = a / na, b / nb
    perp = bh - (bh @ ah) * ah
    if np.linalg.norm(perp) < 1e-9:
        return None
    ch = perp / np.linalg.norm(perp)
    theta = math.acos(np.clip(ah @ bh, -1, 1))
    ts = np.linspace(0, theta, n)
    return np.array([radius * (math.cos(t) * ah + math.sin(t) * ch) for t in ts])


# ----------------------------------------------------------------------------
# Plotting (2D and 3D)
# ----------------------------------------------------------------------------
def build_fig(arrows, dim, polys=(), lines=()):
    fig = go.Figure()

    pts = [np.zeros(3)]
    for a in arrows:
        pts += [a["origin"], a["origin"] + a["vec"]]
    for p, _ in polys:
        pts += list(p)
    for l in lines:
        pts += list(l["points"])
    P = np.array(pts)[:, :dim]
    lo, hi = P.min(0), P.max(0)
    span = max(float((hi - lo).max()), 1.0)
    pad = 0.15 * span

    # --- filled polygons (e.g. parallelogram) ---
    for p, color in polys:
        p = np.array(p, float)
        if dim == 2:
            xs = list(p[:, 0]) + [p[0, 0]]
            ys = list(p[:, 1]) + [p[0, 1]]
            fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", fill="toself",
                                     fillcolor=hex_to_rgba(color, 0.18), line=dict(width=0),
                                     hoverinfo="skip", showlegend=False))
        else:
            fig.add_trace(go.Mesh3d(x=p[:, 0], y=p[:, 1], z=p[:, 2], i=[0, 0], j=[1, 2], k=[2, 3],
                                    color=color, opacity=0.25, hoverinfo="skip", showlegend=False))

    # --- helper polylines (arc, components, ...) ---
    for l in lines:
        q = np.array(l["points"], float)
        style = dict(color=l["color"], width=3, dash=l.get("dash", "dot"))
        if dim == 2:
            fig.add_trace(go.Scatter(x=q[:, 0], y=q[:, 1], mode="lines", line=style,
                                     name=l["name"], showlegend=l.get("legend", True)))
        else:
            style["width"] = 4
            fig.add_trace(go.Scatter3d(x=q[:, 0], y=q[:, 1], z=q[:, 2], mode="lines", line=style,
                                       name=l["name"], showlegend=l.get("legend", True)))

    # --- vectors ---
    total = float((hi.max() - lo.min()) + 2 * pad)
    cone = 0.09 * total
    for a in arrows:
        o, v = a["origin"], a["vec"]
        t = o + v
        show = a["legend"]
        dash = a["dash"] or "solid"
        if dim == 2:
            fig.add_trace(go.Scatter(x=[o[0], t[0]], y=[o[1], t[1]], mode="lines+markers",
                                     line=dict(color=a["color"], width=3, dash=dash),
                                     marker=dict(size=[0, 7], color=a["color"]),
                                     name=a["name"], showlegend=show))
            if np.linalg.norm(v[:2]) > 1e-9:
                fig.add_annotation(x=t[0], y=t[1], ax=o[0], ay=o[1], xref="x", yref="y",
                                   axref="x", ayref="y", showarrow=True, arrowhead=3,
                                   arrowsize=1.4, arrowwidth=3, arrowcolor=a["color"], text="")
        else:
            fig.add_trace(go.Scatter3d(x=[o[0], t[0]], y=[o[1], t[1]], z=[o[2], t[2]], mode="lines",
                                       line=dict(color=a["color"], width=7, dash=dash),
                                       name=a["name"], showlegend=show))
            n = np.linalg.norm(v)
            if n > 1e-9:
                d = v / n
                fig.add_trace(go.Cone(x=[t[0]], y=[t[1]], z=[t[2]], u=[d[0]], v=[d[1]], w=[d[2]],
                                      anchor="tip", sizemode="absolute", sizeref=cone,
                                      showscale=False, colorscale=[[0, a["color"]], [1, a["color"]]],
                                      hoverinfo="skip", showlegend=False))

    # --- layout ---
    if dim == 2:
        fig.update_xaxes(range=[lo[0] - pad, hi[0] + pad], zeroline=True, title="x")
        fig.update_yaxes(range=[lo[1] - pad, hi[1] + pad], zeroline=True, title="y",
                         scaleanchor="x", scaleratio=1)
        fig.update_layout(height=560)
    else:
        r = [float(lo.min() - pad), float(hi.max() + pad)]
        fig.update_layout(height=620, scene=dict(
            xaxis=dict(range=r, title="x"), yaxis=dict(range=r, title="y"),
            zaxis=dict(range=r, title="z"), aspectmode="cube"))
    fig.update_layout(template="plotly_white", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=10, r=10, t=30, b=10), legend=dict(orientation="h", y=1.05, x=0))
    if dim == 3:
        fig.update_layout(scene_bgcolor="rgba(0,0,0,0)")
    return fig


def vec_input(label, key, default, dim):
    st.markdown(f"**{label}**")
    cols = st.columns(dim)
    vals = []
    for i, axis in enumerate("xyz"[:dim]):
        vals.append(cols[i].number_input(axis, value=float(default[i]), step=0.5, key=f"{key}_{axis}"))
    vals += [0.0] * (3 - dim)
    return np.array(vals)


# ----------------------------------------------------------------------------
# MENU 1: Vector operations
# ----------------------------------------------------------------------------
OPS = [
    "Vector Addition (A + B)",
    "Vector Subtraction (A − B)",
    "Scalar Multiplication (k·A)",
    "Dot Product (A · B)",
    "Cross Product (A × B)",
    "Vector Magnitude (|A|)",
    "Angle Between Two Vectors",
    "Vector Projection (A onto B)",
]


def vector_page():
    page_banner("📐", "Vector Operations and Visualization", "Enter components, follow the calculation and rotate the 2D / 3D plot.")

    t1, t2 = st.columns([2, 1])
    with t1:
        op = st.selectbox("Choose an operation", OPS)
    with t2:
        if op == "Cross Product (A × B)":
            dim = 3
            st.markdown("**Dimension**")
            st.info("Cross product → always 3D")
        else:
            dim = 2 if st.radio("Dimension", ["2D", "3D"], horizontal=True) == "2D" else 3

    needs_b = op not in ("Scalar Multiplication (k·A)", "Vector Magnitude (|A|)")

    left, right = st.columns([1, 2])
    arrows, polys, lines, steps, notes = [], [], [], [], []

    with left:
        with st.container(key="box_in"):
            st.subheader("⚙️ Input")
            A = vec_input("Vector A", "A", (3, 2, 1), dim)
            B = vec_input("Vector B", "B", (1, 4, 2), dim) if needs_b else None
            k = st.slider("Scalar k", -5.0, 5.0, 2.0, 0.1) if op.startswith("Scalar") else None

            nA = np.linalg.norm(A)
            nB = np.linalg.norm(B) if B is not None else None

            # ---------------- operations ----------------
            if op.startswith("Vector Addition"):
                R = A + B
                arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED), arrow(R, "A + B", GREEN),
                          arrow(B, "B", RED, A, "dot", False), arrow(A, "A", BLUE, B, "dot", False)]
                polys = [(np.array([[0, 0, 0], A, A + B, B]), GREEN)]
                steps = [r"A+B=" + vtex(A, dim) + "+" + vtex(B, dim) + "=" + vtex(R, dim)]
                notes = ["Geometrically: place the tail of B at the tip of A (parallelogram rule)."]

            elif op.startswith("Vector Subtraction"):
                R = A - B
                arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED),
                          arrow(R, "A − B", GREEN, B), arrow(R, "A − B (from origin)", GREEN, (0, 0, 0), "dot")]
                steps = [r"A-B=" + vtex(A, dim) + "-" + vtex(B, dim) + "=" + vtex(R, dim)]
                notes = ["A − B is the vector that goes from the tip of B to the tip of A."]

            elif op.startswith("Scalar"):
                R = k * A
                arrows = [arrow(A, "A", BLUE), arrow(R, f"{g(k)}·A", GREEN)]
                steps = [g(k) + r"\cdot" + vtex(A, dim) + "=" + vtex(R, dim)]
                notes = ["k > 1 stretches, 0 < k < 1 shrinks, k < 0 flips the direction."]

            elif op.startswith("Dot"):
                d = float(A @ B)
                terms = " + ".join(f"({g(a)})({g(b)})" for a, b in zip(A[:dim], B[:dim]))
                steps = [r"A\cdot B=" + terms + "=" + g(d)]
                st.metric("A · B", g(d))
                if nA > 1e-9 and nB > 1e-9:
                    cos_t = np.clip(d / (nA * nB), -1, 1)
                    steps.append(r"A\cdot B=|A||B|\cos\theta=" + g(nA) + r"\cdot" + g(nB) + r"\cdot" + g(cos_t))
                notes = ["Positive → acute angle, zero → perpendicular, negative → obtuse angle."]
                arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED)]
                if nB > 1e-9:
                    p = (d / (B @ B)) * B
                    arrows += [arrow(p, "proj of A on B", GREEN)]
                    lines = [dict(points=[p, A], name="perpendicular part", color=ORANGE)]

            elif op.startswith("Cross"):
                R = np.cross(A, B)
                a1, a2, a3 = (g(x) for x in A)
                b1, b2, b3 = (g(x) for x in B)
                steps = [r"A\times B=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\" + f"{a1}&{a2}&{a3}\\\\{b1}&{b2}&{b3}"
                         + r"\end{vmatrix}=" + vtex(R, 3)]
                st.metric("Area of parallelogram = |A × B|", g(np.linalg.norm(R)))
                notes = [f"Check: (A×B)·A = {g(R @ A)} and (A×B)·B = {g(R @ B)} → the result is perpendicular to both A and B.",
                         "Direction follows the right-hand rule."]
                arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED), arrow(R, "A × B", GREEN)]
                polys = [(np.array([[0, 0, 0], A, A + B, B]), PURPLE)]

            elif op.startswith("Vector Magnitude"):
                sq = " + ".join(f"({g(x)})^2" for x in A[:dim])
                steps = [r"|A|=\sqrt{" + sq + r"}=" + g(nA)]
                st.metric("|A|", g(nA))
                arrows = [arrow(A, "A", BLUE)]
                pts = [[0, 0, 0], [A[0], 0, 0], [A[0], A[1], 0]]
                if dim == 3:
                    pts.append(list(A))
                lines = [dict(points=pts, name="components", color=ORANGE)]
                notes = ["Dashed path: the components of A along each axis (Pythagorean theorem)."]

            elif op.startswith("Angle"):
                if nA < 1e-9 or nB < 1e-9:
                    st.error("The angle is undefined if one of the vectors is the zero vector.")
                else:
                    d = float(A @ B)
                    cos_t = float(np.clip(d / (nA * nB), -1, 1))
                    th = math.acos(cos_t)
                    steps = [r"\cos\theta=\frac{A\cdot B}{|A||B|}=\frac{" + g(d) + "}{" + g(nA) + r"\cdot" + g(nB) + "}=" + g(cos_t),
                             r"\theta=\arccos(" + g(cos_t) + r")=" + g(math.degrees(th)) + r"^\circ"]
                    st.metric("θ", f"{math.degrees(th):.2f}°", f"{th:.4f} rad", delta_color="off")
                    arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED)]
                    arc = arc_points(A, B, 0.3 * min(nA, nB))
                    if arc is not None:
                        lines = [dict(points=arc, name=f"θ = {math.degrees(th):.1f}°", color=ORANGE, dash="solid")]

            elif op.startswith("Vector Projection"):
                if nB < 1e-9:
                    st.error("Cannot project onto the zero vector.")
                else:
                    d = float(A @ B)
                    p = (d / (B @ B)) * B
                    orth = A - p
                    steps = [r"\text{proj}_B A=\frac{A\cdot B}{B\cdot B}B=\frac{" + g(d) + "}{" + g(B @ B) + "}" + vtex(B, dim)
                             + "=" + vtex(p, dim),
                             r"A_\perp=A-\text{proj}_B A=" + vtex(orth, dim)]
                    st.metric("Scalar projection (A·B / |B|)", g(d / nB))
                    arrows = [arrow(A, "A", BLUE), arrow(B, "B", RED), arrow(p, "proj_B A", GREEN),
                              arrow(orth, "A⊥ (perpendicular part)", ORANGE, p, "dot")]
                    notes = ["A = proj_B A + A⊥, where A⊥ is perpendicular to B."]


    with right:
        with st.container(key="box_plot"):
            st.subheader(f"📊 {dim}D Visualization")
            if arrows:
                st.plotly_chart(build_fig(arrows, dim, polys, lines), width="stretch")
                if dim == 3:
                    st.caption("Tip: drag to rotate, scroll to zoom.")
        with st.container(key="box_calc"):
            st.subheader("🧮 Calculation")
            for s_ in steps:
                st.latex(s_)
            for n_ in notes:
                st.caption(n_)


# ----------------------------------------------------------------------------
# MENU 2: Geometric transformations
# ----------------------------------------------------------------------------
def sample_image():
    img = Image.new("RGB", (400, 300), (250, 250, 250))
    d = ImageDraw.Draw(img)
    for x in range(0, 400, 50):
        d.line([(x, 0), (x, 300)], fill=(225, 225, 225))
    for y in range(0, 300, 50):
        d.line([(0, y), (400, y)], fill=(225, 225, 225))
    d.rectangle([140, 60, 180, 240], fill=(31, 119, 180))
    d.rectangle([140, 60, 280, 100], fill=(31, 119, 180))
    d.rectangle([140, 130, 240, 165], fill=(214, 39, 40))
    d.ellipse([300, 30, 370, 100], fill=(44, 160, 44))
    d.rectangle([0, 0, 399, 299], outline=(0, 0, 0), width=4)
    return img


def homogeneous(L=None, t=(0, 0)):
    M = np.eye(3)
    if L is not None:
        M[:2, :2] = L
    M[:2, 2] = t
    return M


def transform_image(img, M, fit):
    """Apply a 3x3 homogeneous matrix M (math coordinates: origin at the image centre, y up)."""
    w, h = img.size
    corners = np.array([[-w / 2, -h / 2, 1], [w / 2, -h / 2, 1], [w / 2, h / 2, 1], [-w / 2, h / 2, 1]]).T
    new = M @ corners
    if fit:
        xs = np.concatenate([corners[0], new[0]])
        ys = np.concatenate([corners[1], new[1]])
        xmin, xmax, ymin, ymax = xs.min(), xs.max(), ys.min(), ys.max()
    else:
        xmin, xmax, ymin, ymax = -w / 2, w / 2, -h / 2, h / 2
    W = int(min(max(math.ceil(xmax - xmin), 1), 2500))
    H = int(min(max(math.ceil(ymax - ymin), 1), 2500))
    cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2

    S_out = np.array([[1, 0, -W / 2 + cx], [0, -1, H / 2 + cy], [0, 0, 1]])  # output pixel -> math
    S_in = np.array([[1, 0, -w / 2], [0, -1, h / 2], [0, 0, 1]])              # input pixel -> math
    T = np.linalg.inv(S_in) @ np.linalg.inv(M) @ S_out                         # output pixel -> input pixel
    coeffs = (T[0, 0], T[0, 1], T[0, 2], T[1, 0], T[1, 1], T[1, 2])
    return img.transform((W, H), Image.AFFINE, coeffs, resample=Image.BICUBIC, fillcolor=(255, 255, 255))


def transformation_page():
    page_banner("🔄", "Geometric Transformations", "Upload an image and watch matrices rotate, scale, reflect, shear and translate it.")
    st.write("Upload an image, choose a transformation and adjust its parameters. "
             "All transformations are applied around the **center of the image** "
             "(x to the right, y upward) using a 3×3 homogeneous transformation matrix.")

    left, right = st.columns([1, 2])
    with left, st.container(key="box_ctrl"):
        st.subheader("⚙️ Controls")
        up = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "webp"])
        if up is not None:
            img = Image.open(up).convert("RGB")
            img.thumbnail((500, 500))
        else:
            st.caption("No file uploaded → using a sample image.")
            img = sample_image()

        kind = st.selectbox("Transformation", ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"])
        fit = st.checkbox("Enlarge canvas to fit the result", value=True)

        params, L, t = [], None, (0, 0)
        if kind == "Rotation":
            ang = st.slider("Angle θ (degrees, counter-clockwise)", -180, 180, 45)
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            L = np.array([[c, -s], [s, c]])
            params = [f"θ = {ang}°"]
            formula = r"R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}"
        elif kind == "Scaling":
            sx = st.slider("Scale factor sx", 0.1, 3.0, 1.5, 0.1)
            sy = st.slider("Scale factor sy", 0.1, 3.0, 0.8, 0.1)
            L = np.diag([sx, sy])
            params = [f"sx = {sx}", f"sy = {sy}"]
            formula = r"S=\begin{pmatrix}s_x&0\\0&s_y\end{pmatrix}"
        elif kind == "Reflection":
            opt = st.selectbox("Reflect across", ["x-axis", "y-axis", "line y = x", "line y = −x",
                                                  "origin", "custom line through the origin"])
            if opt == "x-axis":
                L = np.array([[1, 0], [0, -1]])
            elif opt == "y-axis":
                L = np.array([[-1, 0], [0, 1]])
            elif opt == "line y = x":
                L = np.array([[0, 1], [1, 0]])
            elif opt == "line y = −x":
                L = np.array([[0, -1], [-1, 0]])
            elif opt == "origin":
                L = -np.eye(2)
            else:
                a = st.slider("Angle of the line (degrees)", 0, 180, 30)
                c2, s2 = math.cos(math.radians(2 * a)), math.sin(math.radians(2 * a))
                L = np.array([[c2, s2], [s2, -c2]])
                opt = f"line at {a}°"
            params = [f"Reflection across: {opt}"]
            formula = r"\text{Reflection matrix (depends on the chosen axis/line)}"
        elif kind == "Shearing":
            kx = st.slider("Shear factor in x (kx)", -2.0, 2.0, 0.5, 0.1)
            ky = st.slider("Shear factor in y (ky)", -2.0, 2.0, 0.0, 0.1)
            L = np.array([[1, kx], [ky, 1]])
            params = [f"kx = {kx}", f"ky = {ky}"]
            formula = r"H=\begin{pmatrix}1&k_x\\k_y&1\end{pmatrix}"
        else:
            tx = st.slider("Shift in x (pixels, → positive)", -img.width, img.width, 80)
            ty = st.slider("Shift in y (pixels, ↑ positive)", -img.height, img.height, 40)
            t = (tx, ty)
            params = [f"tx = {tx} px", f"ty = {ty} px"]
            formula = r"T=\begin{pmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{pmatrix}"

        M = homogeneous(L, t)

    with right:
        try:
            out = transform_image(img, M, fit)
        except np.linalg.LinAlgError:
            st.error("This matrix is not invertible, so the image cannot be transformed.")
            return
        c1, c2 = st.columns(2)
        c1.markdown("**Original image**")
        c1.image(img, width="stretch")
        c2.markdown("**Transformed image**")
        c2.image(out, width="stretch")

        st.subheader("Transformation parameters")
        for p in params:
            st.markdown(f"- {p}")

        st.subheader("Transformation matrix")
        st.latex(formula)
        st.markdown("Homogeneous form (applied to the point $(x, y)$ measured from the image center):")
        st.latex(r"\begin{pmatrix}x'\\y'\\1\end{pmatrix}=" + mtex(M) + r"\begin{pmatrix}x\\y\\1\end{pmatrix}")
        if kind != "Translation":
            st.markdown("2×2 linear part:")
            st.latex(mtex(M[:2, :2]))
            st.caption(f"det = {g(np.linalg.det(M[:2, :2]))}  (|det| = area scale factor; negative = orientation flipped)")


# ----------------------------------------------------------------------------
# HOME PAGE
# ----------------------------------------------------------------------------
def member_card_html(member, size=240, variant=0):
    base = Path(__file__).parent
    p = base / member["photo"]
    logo = base / LOGO_PATH
    caption = (f'<div class="name">{html.escape(member["name"])}</div>'
               f'<div class="nid">{html.escape(member["student_id"])}</div>')

    if p.exists():                       # 1) member photo (circle)
        im = Image.open(p).convert("RGB")
        w, h = im.size
        s = min(w, h)
        im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((size, size))
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode()
        return f'<div class="member v{variant}"><img class="photo" src="data:image/png;base64,{b64}" width="130">{caption}</div>'

    if logo.exists():                    # 2) no photo -> campus logo only
        b64 = base64.b64encode(logo.read_bytes()).decode()
        return f'<div class="member v{variant}"><img class="crest" src="data:image/png;base64,{b64}">{caption}</div>'

    im = Image.new("RGB", (size, size), (38, 66, 139))   # 3) no logo either -> initials
    d = ImageDraw.Draw(im)
    initials = "".join(w[0] for w in member["name"].split()[:2]).upper() or "?"
    try:
        font = ImageFont.load_default(size=size // 3)
        d.text((size / 2, size / 2), initials, fill="white", font=font, anchor="mm")
    except Exception:
        d.text((size / 2 - 10, size / 2 - 5), initials, fill="white")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f'<div class="member v{variant}"><img class="photo" src="data:image/png;base64,{b64}" width="130">{caption}</div>'


def logo_html():
    p = Path(__file__).parent / LOGO_PATH
    if not p.exists():
        return ""
    b64 = base64.b64encode(p.read_bytes()).decode()
    return f'<div class="logo"><img src="data:image/png;base64,{b64}"></div>'


def brand_html():
    p = Path(__file__).parent / LOGO_PATH
    img = ""
    if p.exists():
        img = f'<img src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}">'
    return (f'<div class="brand">{img}<div><div class="t1">{html.escape(PROJECT_TITLE)}</div>'
            f'<div class="t2">{html.escape(UNIVERSITY_NAME)} · {html.escape(GROUP_NUMBER)}</div></div></div>')


def campus_bg():
    p = Path(__file__).parent / CAMPUS_PATH
    if not p.exists():
        return ""
    b64 = base64.b64encode(p.read_bytes()).decode()
    return f'<div class="hero-bg" style="background-image:url(data:image/jpeg;base64,{b64})"></div>'


def page_banner(icon, title, desc):
    st.markdown(f"""
    <div class="pbanner"><div class="c c1"></div><div class="c c2"></div><div class="c c3"></div>
      <div class="pb-text"><div class="pb-icon">{icon}</div>
        <div><div class="pb-title">{title}</div><div class="pb-desc">{desc}</div></div></div>
    </div>""", unsafe_allow_html=True)


def go_to(page):
    st.session_state["menu"] = page


def home_page():
    st.markdown(f"""
    <div class="hero">
      {campus_bg()}
      <div class="hero-wash"></div>
      <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="blob b4"></div>
      <div class="hero-in">
        <div>
          <div class="badge">🎓 {html.escape(UNIVERSITY_NAME)} · {html.escape(COURSE_NAME)} · Final Project · {html.escape(GROUP_NUMBER)}</div>
          <div class="title">{html.escape(PROJECT_TITLE)}</div>
          <div class="sub">{html.escape(PROJECT_SUBTITLE)}</div>
        </div>
        {logo_html()}
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("This web application is our final project for the **" + COURSE_NAME + "** course. "
             "It connects mathematical concepts, computation, graphical visualization and web development: "
             "explore vector operations in 2D/3D and see how matrices transform an image.")

    feats = [("🎛️", "Interactive", "Type values, drag sliders"),
             ("📈", "2D & 3D plots", "Rotate and zoom the graphs"),
             ("🧮", "Step by step", "See every calculation in LaTeX"),
             ("🖼️", "Image matrices", "Transform your own pictures")]
    for n, (col, (ic, tt, dd)) in enumerate(zip(st.columns(4), feats)):
        col.markdown(f'<div class="feat f{n}"><div class="ic">{ic}</div><div class="tt">{tt}</div><div class="dd">{dd}</div></div>',
                     unsafe_allow_html=True)
    st.write("")

    st.subheader(f"👥 Our Team — {GROUP_NUMBER}")
    for i in range(0, len(MEMBERS), 4):
        chunk = MEMBERS[i:i + 4]
        cols = st.columns(4)
        for j, (col, member) in enumerate(zip(cols, chunk)):
            col.markdown(member_card_html(member, variant=(i + j) % 4), unsafe_allow_html=True)
    st.write("")

    st.subheader("🚀 Start exploring")
    c1, c2 = st.columns(2)
    with c1, st.container(key="card_vec"):
        st.markdown('<div class="card-title">📐 Vector Operations and Visualization</div>', unsafe_allow_html=True)
        st.write("Enter vector components, see the step-by-step calculation and the 2D / 3D plot.")
        st.markdown("".join(f'<span class="chip t">{c}</span>' for c in
                            ["Addition", "Subtraction", "Scalar ×", "Dot product", "Cross product (3D)",
                             "Magnitude", "Angle", "Projection"]), unsafe_allow_html=True)
        st.write("")
        st.button("Open vector menu →", key="b_vec", on_click=go_to, args=(PAGE_VEC,), type="primary")
    with c2, st.container(key="card_trf"):
        st.markdown('<div class="card-title">🔄 Geometric Transformations</div>', unsafe_allow_html=True)
        st.write("Upload an image, choose a transformation and see its matrix and the transformed image.")
        st.markdown("".join(f'<span class="chip v">{c}</span>' for c in
                            ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"]), unsafe_allow_html=True)
        st.write("")
        st.button("Open transformation menu →", key="b_trf", on_click=go_to, args=(PAGE_TRF,), type="primary")

    st.caption("Built with Python · Streamlit · NumPy · Plotly · Pillow · GitHub · Streamlit Community Cloud")


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
with st.container(key="navbar"):
    nav_l, nav_r = st.columns([2, 3], vertical_alignment="center")
    nav_l.markdown(brand_html(), unsafe_allow_html=True)
    with nav_r:
        menu = st.radio("Main menu", [PAGE_HOME, PAGE_VEC, PAGE_TRF], key="menu",
                        horizontal=True, label_visibility="collapsed")

th = THEMES[menu]
st.markdown(f"<style>:root{{--accent:{th['accent']};--deep:{th['deep']};--soft:{th['soft']};--line:{th['line']};--bg1:{th['bg1']};--bg2:{th['bg2']};}}</style>",
            unsafe_allow_html=True)

if menu == PAGE_HOME:
    home_page()
elif menu == PAGE_VEC:
    vector_page()
else:
    transformation_page()

st.markdown(f"""
<div class="footer">
  <b>{html.escape(PROJECT_TITLE)}</b> · {html.escape(UNIVERSITY_NAME)} · {html.escape(COURSE_NAME)} Final Project · {html.escape(GROUP_NUMBER)}<br>
  Built with Python, Streamlit, NumPy, Plotly and Pillow
</div>
""", unsafe_allow_html=True)
