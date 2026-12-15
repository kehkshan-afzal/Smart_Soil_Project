import os
import pickle
import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Smart Soil | Agriculture Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- THEME --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #103b2b;
    --forest-dark: #092f22;
    --green: #26764b;
    --lime: #d8f4a4;
    --cream: #f5f8f1;
    --muted: #68796e;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: var(--cream);
    color: #20382b;
}
.block-container {
    max-width: 1450px;
    padding: 1.35rem 2rem 3rem 2rem;
}
header[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d3828 0%, #123f2d 72%, #0a3022 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}
[data-testid="stSidebar"] * {
    color: #f6fbf5;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 12px;
    padding: 10px 12px;
    font-weight: 600;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255,255,255,.09);
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,.2);
}
.sidebar-brand {
    padding: 10px 8px 24px 8px;
}
.sidebar-brand .logo {
    font-size: 35px;
    line-height: 1.2;
}
.sidebar-brand .name {
    font-size: 27px;
    line-height: 1.1;
    font-weight: 800;
    letter-spacing: -.8px;
}
.sidebar-brand .sub {
    color: #c6dfc9;
    font-size: 12px;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-top: 7px;
}
.sidebar-footer {
    margin-top: 55px;
    padding: 22px 8px;
    border-top: 1px solid rgba(255,255,255,.18);
    color: #d8ead9;
    font-family: Georgia, serif;
    font-style: italic;
    text-align: center;
    line-height: 1.5;
}
.topbar {
    display: flex;
    justify-content: flex-end;
