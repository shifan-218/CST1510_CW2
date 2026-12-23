"""Shared look for every page: a neon city at night."""
import base64
from datetime import datetime
from html import escape
from pathlib import Path

import streamlit as st

CYAN = "#22E6E6"
PINK = "#FF4FA3"
YELLOW = "#FFE14D"
EMERALD = "#34D399"
STEEL = "#94A3B8"
# Put your own picture here to use it as the wallpaper.
WALLPAPER = Path(__file__).parent.parent / "assets" / "background.jpg"

CSS = """
<style>
@import url(\'https://fonts.googleapis.com/css2?family=Rajdhani:wght=500;600&family=Open+Sans:wght=300;400;600&display=swap\');

.stApp {background: BACKGROUND; background-attachment: fixed;}
.stApp p, .stApp label, .stApp input {font-family: 'Open Sans', sans-serif;}
.stApp h1, .stApp h2, .stApp h3, .stApp button p {font-family: 'Rajdhani', sans-serif;}
header[data-testid="stHeader"] {background: transparent;}
section[data-testid="stSidebar"] {background: #050B12E6; border-right: 2px solid #22E6E6;}

.hero {border-left: 6px solid #FFE14D; padding-left: 1rem; margin-bottom: 1.5rem;}
.hero h1 {color: #22E6E6; text-shadow: 0 0 18px #22E6E688; font-size: 3rem; padding: 0; margin: 0;}
.hero p {color: #E8FBFF; margin: 0;}

.clock {color: #22E6E6; line-height: 1.1; margin-bottom: 1rem; text-shadow: 0 0 22px #22E6E677;}
.clock b {font: 300 clamp(4rem, 12vw, 7rem) 'Open Sans', sans-serif;}
.clock span {display: block; font-size: 1.4rem;}

div[data-testid="stForm"], div[data-testid="stMetric"], div[data-testid="stChatMessage"] {
    background: #07101AB8; backdrop-filter: blur(8px); border: 1px solid #22E6E666;
    border-top: 3px solid #FF4FA3; border-radius: 6px; padding: 1.1rem;}
div[data-testid="stMetricValue"] {color: #FFE14D;}
div[data-testid="stDataFrame"] {border: 1px solid #22E6E666; box-shadow: 0 0 18px #22E6E633;}

.stButton button, .stFormSubmitButton button {
    border: 1px solid #22E6E6; border-radius: 4px; background: #07101ACC; color: #22E6E6;}
.stButton button:hover:enabled, .stFormSubmitButton button:hover:enabled {
    background: #FFE14D; border-color: #FFE14D; color: #07101A;}
.stButton button:disabled {opacity: .4;}
</style>
"""


def _background():
    if WALLPAPER.exists():
        data = base64.b64encode(WALLPAPER.read_bytes()).decode()
        return ("linear-gradient(#07101A99, #07101AE6), "
                f"url(data:image/jpeg;base64,{data}) center / cover")
    # Built-in scene: neon glows over rows of lit windows.
    return ("radial-gradient(circle at 85% 15%, #FF4FA355, transparent 40%), "
            "radial-gradient(circle at 10% 90%, #22E6E644, transparent 45%), "
            "repeating-linear-gradient(90deg, transparent 0 34px, #07101A 34px 60px), "
            "repeating-linear-gradient(0deg, #FFE14D12 0 6px, transparent 6px 22px), "
            "#07101A")


def apply_theme():
    st.markdown(CSS.replace("BACKGROUND", _background()), unsafe_allow_html=True)


def hero(title, subtitle=""):
    st.markdown( 
        f'<div class="hero"><h1>{escape(title)}</h1><p>{escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def _draw_clock():
    st.components.v1.html(
        """
        <div style="
            color: #22E6E6;
            line-height: 1.1;
            margin-bottom: 1rem;
            text-shadow: 0 0 22px #22E6E677;
            font-family: 'Open Sans', sans-serif;
        ">
            <b id="time" style="
                font-size: clamp(4rem, 12vw, 7rem);
                font-weight: 300;
            ">Loading...</b>

            <span id="date" style="
                display: block;
                font-size: 1.4rem;
            "></span>
        </div>

        <script>
            function updateClock() {
                const now = new Date();

                document.getElementById("time").textContent =
                    now.toLocaleTimeString("en-US", {
                        hour: "2-digit",
                        minute: "2-digit",
                        hour12: true
                    });

                document.getElementById("date").textContent =
                    now.toLocaleDateString("en-US", {
                        weekday: "long",
                        month: "long",
                        day: "numeric"
                    });
            }

            updateClock();
            setInterval(updateClock, 1000);
        </script>
        """,
        height=160,
    )


def clock():
    """A large clock. It refreshes itself on newer Streamlit versions."""
    if hasattr(st, "fragment"):
        st.fragment(run_every="10s")(_draw_clock)()
    else:
        _draw_clock()
