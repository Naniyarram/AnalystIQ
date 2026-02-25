"""
🧠 AI Data Analyst Pro - v8.0 ULTRA
====================================
Next-gen data analysis with multi-agent AI
"""

import os
import io
import json
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
from dotenv import load_dotenv
import plotly.express as px
import plotly.graph_objects as go
import time
import random
import traceback

load_dotenv()

from utils.data_processor import DataProcessor
from utils.visualizer import DataVisualizer

# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="DataMind AI",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# 🎨 ULTRA MODERN CSS v8 - GLASSMORPHISM + NEON + LIQUID DESIGN
# ============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');
    
    :root {
        --bg-void: #030014;
        --bg-depth: #070420;
        --surface-1: rgba(12, 10, 40, 0.65);
        --surface-2: rgba(18, 14, 55, 0.55);
        --neon-violet: #8b5cf6;
        --neon-blue: #6366f1;
        --neon-cyan: #22d3ee;
        --neon-emerald: #34d399;
        --neon-rose: #fb7185;
        --neon-amber: #fbbf24;
        --neon-fuchsia: #e879f9;
        --neon-sky: #38bdf8;
        --text-primary: #f1f5f9;
        --text-secondary: #94a3b8;
        --text-dim: #475569;
        --border-glow: rgba(139, 92, 246, 0.15);
        --border-subtle: rgba(255, 255, 255, 0.06);
    }
    
    *, *::before, *::after { box-sizing: border-box; scroll-behavior: smooth; }
    
    #MainMenu, footer, header, .stDeployButton { display: none !important; }
    
    .stApp {
        font-family: 'Inter', -apple-system, sans-serif;
        background: var(--bg-void);
        color: var(--text-primary);
        min-height: 100vh;
    }
    
    /* === COSMIC BACKGROUND === */
    .void-bg {
        position: fixed; inset: 0; z-index: -10;
        background: 
            radial-gradient(ellipse 120% 80% at 10% 0%, rgba(99, 102, 241, 0.18) 0%, transparent 60%),
            radial-gradient(ellipse 80% 100% at 95% 90%, rgba(34, 211, 238, 0.12) 0%, transparent 55%),
            radial-gradient(ellipse 60% 60% at 50% 50%, rgba(139, 92, 246, 0.06) 0%, transparent 70%),
            var(--bg-void);
    }
    
    .noise-overlay {
        position: fixed; inset: 0; z-index: -9;
        opacity: 0.025;
        background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
        background-repeat: repeat;
        mix-blend-mode: overlay;
    }
    
    .orb-container {
        position: fixed; inset: 0; z-index: -8;
        overflow: hidden; filter: blur(80px); opacity: 0.35;
        animation: orbShift 30s ease-in-out infinite alternate;
    }
    
    @keyframes orbShift {
        0% { filter: blur(80px) hue-rotate(0deg); }
        100% { filter: blur(80px) hue-rotate(25deg); }
    }
    
    .orb {
        position: absolute; border-radius: 50%;
        animation: orbDrift 20s ease-in-out infinite alternate;
    }
    
    .orb-1 {
        width: 500px; height: 500px;
        background: radial-gradient(circle, var(--neon-violet), transparent 70%);
        top: -15%; left: -5%;
    }
    .orb-2 {
        width: 450px; height: 450px;
        background: radial-gradient(circle, var(--neon-cyan), transparent 70%);
        bottom: -10%; right: -5%;
        animation-delay: -10s; animation-duration: 25s;
    }
    .orb-3 {
        width: 350px; height: 350px;
        background: radial-gradient(circle, var(--neon-fuchsia), transparent 70%);
        top: 40%; left: 45%;
        animation-delay: -5s; animation-duration: 22s;
    }
    
    @keyframes orbDrift {
        0% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(40px, -30px) scale(1.1); }
        66% { transform: translate(-20px, 40px) scale(0.95); }
        100% { transform: translate(10px, -10px) scale(1.05); }
    }
    
    .dot-grid {
        position: fixed; inset: 0; z-index: -7;
        background-image: radial-gradient(rgba(139, 92, 246, 0.08) 1px, transparent 1px);
        background-size: 32px 32px;
        mask-image: radial-gradient(ellipse 70% 60% at 50% 50%, black 30%, transparent 100%);
    }
    
    .scan-line {
        position: fixed; left: 0; right: 0; z-index: -6;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(139, 92, 246, 0.15), rgba(34, 211, 238, 0.1), transparent);
        animation: scanDown 8s linear infinite;
    }
    
    @keyframes scanDown {
        0% { top: -5%; }
        100% { top: 105%; }
    }
    
    /* === HERO SECTION === */
    .hero-section {
        position: relative;
        padding: 3rem 2.5rem;
        margin-bottom: 2.5rem;
        border-radius: 24px;
        background: linear-gradient(145deg, var(--surface-1), rgba(6, 4, 30, 0.8));
        border: 1px solid var(--border-subtle);
        overflow: hidden;
        animation: fadeUp 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(24px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .hero-section::before {
        content: '';
        position: absolute; top: 0; left: 0; right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent 5%, var(--neon-violet), var(--neon-cyan), transparent 95%);
        opacity: 0.8;
    }
    
    .hero-section::after {
        content: '';
        position: absolute; inset: 0;
        background: radial-gradient(ellipse 50% 80% at 80% 0%, rgba(139, 92, 246, 0.08), transparent);
        pointer-events: none;
    }
    
    .hero-icon {
        display: inline-flex; align-items: center; justify-content: center;
        width: 64px; height: 64px;
        border-radius: 18px;
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.2), rgba(34, 211, 238, 0.1));
        border: 1px solid rgba(139, 92, 246, 0.25);
        font-size: 1.75rem;
        margin-bottom: 1.25rem;
        animation: iconPulse 4s ease-in-out infinite;
    }
    
    @keyframes iconPulse {
        0%, 100% { box-shadow: 0 0 0 0 rgba(139, 92, 246, 0.2); }
        50% { box-shadow: 0 0 20px 4px rgba(139, 92, 246, 0.15); }
    }
    
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.5rem; font-weight: 700;
        color: white; margin: 0;
        letter-spacing: -1.5px; line-height: 1.15;
    }
    
    .hero-title .gradient-text {
        background: linear-gradient(135deg, var(--neon-violet), var(--neon-cyan));
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    
    .hero-desc {
        color: var(--text-secondary); margin: 0.75rem 0 0 0;
        font-size: 1rem; line-height: 1.6; max-width: 600px;
    }
    
    /* === METRIC CARDS === */
    .metric-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem; margin: 1.5rem 0; }
    
    .metric-card {
        position: relative;
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 18px;
        padding: 1.5rem 1.25rem;
        text-align: center;
        transition: all 0.35s ease;
        overflow: hidden;
        animation: metricPop 0.5s cubic-bezier(0.34, 1.56, 0.64, 1) backwards;
    }
    
    .metric-card:nth-child(1) { animation-delay: 0.05s; }
    .metric-card:nth-child(2) { animation-delay: 0.1s; }
    .metric-card:nth-child(3) { animation-delay: 0.15s; }
    .metric-card:nth-child(4) { animation-delay: 0.2s; }
    .metric-card:nth-child(5) { animation-delay: 0.25s; }
    
    @keyframes metricPop {
        from { opacity: 0; transform: scale(0.85) translateY(16px); }
        to { opacity: 1; transform: scale(1) translateY(0); }
    }
    
    .metric-card::before {
        content: '';
        position: absolute; top: 0; left: 50%; transform: translateX(-50%);
        width: 60%; height: 2px;
        background: var(--accent, var(--neon-violet));
        border-radius: 2px;
        opacity: 0; transition: opacity 0.3s, width 0.3s;
    }
    
    .metric-card:hover::before { opacity: 1; width: 90%; }
    
    .metric-card:hover {
        transform: translateY(-6px);
        border-color: rgba(139, 92, 246, 0.25);
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.2), 0 0 30px rgba(139, 92, 246, 0.08);
    }
    
    .metric-icon {
        width: 44px; height: 44px;
        border-radius: 12px;
        display: inline-flex; align-items: center; justify-content: center;
        font-size: 1.4rem;
        background: rgba(139, 92, 246, 0.1);
        margin-bottom: 0.75rem;
    }
    
    .metric-value {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2rem; font-weight: 700;
        color: white; margin: 0;
        letter-spacing: -0.5px;
    }
    
    .metric-label {
        font-size: 0.7rem; font-weight: 500;
        color: var(--text-dim);
        text-transform: uppercase; letter-spacing: 1.5px;
        margin-top: 0.35rem;
    }
    
    /* === SECTION DIVIDER === */
    .section-header {
        display: flex; align-items: center; gap: 1rem;
        margin: 2.5rem 0 1.5rem 0;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-12px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .section-header h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.15rem; font-weight: 600;
        color: var(--text-primary); margin: 0;
        white-space: nowrap;
    }
    
    .section-header::after {
        content: ''; flex: 1; height: 1px;
        background: linear-gradient(90deg, var(--border-glow), transparent);
    }
    
    /* === FEATURE CARDS === */
    .feature-card {
        position: relative;
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 20px;
        padding: 2rem 1.5rem;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        overflow: hidden;
        animation: cardSlideUp 0.6s ease-out backwards;
    }
    
    .feature-card:nth-child(1) { animation-delay: 0.08s; }
    .feature-card:nth-child(2) { animation-delay: 0.16s; }
    .feature-card:nth-child(3) { animation-delay: 0.24s; }
    .feature-card:nth-child(4) { animation-delay: 0.32s; }
    
    @keyframes cardSlideUp {
        from { opacity: 0; transform: translateY(32px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .feature-card::after {
        content: '';
        position: absolute; inset: 0;
        border-radius: 20px;
        background: radial-gradient(ellipse at 50% 0%, var(--card-glow, rgba(139, 92, 246, 0.06)), transparent 70%);
        opacity: 0; transition: opacity 0.4s;
        pointer-events: none;
    }
    
    .feature-card:hover::after { opacity: 1; }
    
    .feature-card:hover {
        transform: translateY(-10px);
        border-color: var(--card-border, rgba(139, 92, 246, 0.3));
        box-shadow: 0 24px 48px rgba(0, 0, 0, 0.25);
    }
    
    .feature-icon {
        width: 56px; height: 56px;
        border-radius: 16px;
        display: inline-flex; align-items: center; justify-content: center;
        font-size: 1.5rem;
        background: var(--icon-bg, rgba(139, 92, 246, 0.12));
        border: 1px solid var(--icon-border, rgba(139, 92, 246, 0.2));
        margin-bottom: 1rem;
        transition: transform 0.4s;
    }
    
    .feature-card:hover .feature-icon { transform: scale(1.1) rotate(-3deg); }
    
    .feature-name {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.05rem; font-weight: 600;
        color: white; margin: 0 0 0.3rem 0;
    }
    
    .feature-desc { font-size: 0.85rem; color: var(--text-secondary); margin: 0; line-height: 1.5; }
    
    .feature-badge {
        display: inline-block;
        padding: 4px 12px; margin-top: 1rem;
        border-radius: 100px;
        font-size: 0.65rem; font-weight: 600;
        letter-spacing: 0.5px;
        background: rgba(52, 211, 153, 0.1);
        color: var(--neon-emerald);
        border: 1px solid rgba(52, 211, 153, 0.2);
    }
    
    .feature-badge::before {
        content: ''; display: inline-block;
        width: 6px; height: 6px; border-radius: 50%;
        background: currentColor; margin-right: 6px;
        animation: badgePulse 2s ease-in-out infinite;
    }
    
    @keyframes badgePulse {
        0%, 100% { opacity: 1; } 50% { opacity: 0.4; }
    }
    
    /* === SIDEBAR === */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, var(--bg-void) 0%, var(--bg-depth) 100%);
        border-right: 1px solid var(--border-subtle);
    }
    
    section[data-testid="stSidebar"] > div { padding-top: 1.5rem; }
    
    .sidebar-logo {
        text-align: center;
        padding: 1.5rem 1rem 1.75rem;
        border-bottom: 1px solid var(--border-subtle);
        margin-bottom: 1.5rem;
    }
    
    .logo-mark {
        display: inline-flex; align-items: center; justify-content: center;
        width: 52px; height: 52px;
        border-radius: 16px;
        background: linear-gradient(135deg, var(--neon-violet), var(--neon-blue));
        font-size: 1.5rem; margin-bottom: 0.75rem;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.3);
        animation: logoGlow 3s ease-in-out infinite;
    }
    
    @keyframes logoGlow {
        0%, 100% { box-shadow: 0 8px 24px rgba(139, 92, 246, 0.3); }
        50% { box-shadow: 0 8px 32px rgba(139, 92, 246, 0.5); }
    }
    
    .logo-text {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.25rem; font-weight: 700;
        color: white; margin: 0;
    }
    
    .logo-version {
        font-size: 0.6rem; font-weight: 500;
        color: var(--text-dim);
        letter-spacing: 2px; text-transform: uppercase;
        margin: 0.25rem 0 0 0;
    }
    
    .nav-section-label {
        font-size: 0.55rem; font-weight: 600;
        color: var(--text-dim);
        text-transform: uppercase; letter-spacing: 2px;
        margin-bottom: 0.5rem; padding-left: 0.5rem;
    }
    
    .status-card {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 14px;
        padding: 0.85rem 1.15rem;
        margin-bottom: 0.5rem;
        display: flex; align-items: center; gap: 0.75rem;
        transition: all 0.3s ease;
    }
    
    .status-card:hover {
        background: rgba(139, 92, 246, 0.06);
        border-color: var(--border-glow);
        transform: translateX(4px);
    }
    
    .status-indicator {
        width: 8px; height: 8px; border-radius: 50%;
        flex-shrink: 0;
    }
    
    .status-indicator.active {
        background: var(--neon-emerald);
        box-shadow: 0 0 8px var(--neon-emerald);
        animation: indicatorPing 2.5s ease-in-out infinite;
    }
    
    @keyframes indicatorPing {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.6; transform: scale(1.3); }
    }
    
    .status-indicator.inactive { background: var(--text-dim); }
    
    .status-label { font-size: 0.8rem; color: var(--text-secondary); font-weight: 500; }
    
    /* === BUTTONS === */
    .stButton > button {
        background: linear-gradient(135deg, var(--neon-violet), var(--neon-blue));
        color: white; border: none;
        padding: 0.9rem 2rem; border-radius: 14px;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600; font-size: 0.95rem;
        transition: all 0.35s ease;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.35);
        letter-spacing: 0.2px;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 32px rgba(139, 92, 246, 0.5);
    }
    
    .stButton > button:active { transform: translateY(-1px); }
    
    /* === GLASS PANELS === */
    .glass-panel {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 20px;
        padding: 1.75rem;
        backdrop-filter: blur(12px);
        transition: all 0.35s ease;
        animation: panelReveal 0.5s ease-out;
    }
    
    @keyframes panelReveal {
        from { opacity: 0; transform: translateY(16px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .glass-panel:hover {
        border-color: var(--border-glow);
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* === SUCCESS / WARNING / ERROR === */
    .toast-success {
        background: linear-gradient(135deg, rgba(52, 211, 153, 0.08), rgba(34, 211, 238, 0.04));
        border: 1px solid rgba(52, 211, 153, 0.25);
        border-radius: 16px;
        padding: 1.25rem 1.5rem;
        display: flex; align-items: center; gap: 1rem;
        animation: toastIn 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    
    @keyframes toastIn {
        0% { opacity: 0; transform: translateY(12px) scale(0.95); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }
    
    .toast-icon {
        width: 40px; height: 40px; border-radius: 12px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.2rem; flex-shrink: 0;
    }
    
    .toast-success .toast-icon { background: rgba(52, 211, 153, 0.15); }
    .toast-text { font-weight: 500; font-size: 0.95rem; color: var(--neon-emerald); }
    
    .alert-box {
        background: var(--surface-1);
        border: 1px solid rgba(251, 191, 36, 0.25);
        border-radius: 20px;
        padding: 2.5rem;
        text-align: center;
    }
    
    .alert-icon {
        width: 64px; height: 64px; border-radius: 18px;
        display: inline-flex; align-items: center; justify-content: center;
        font-size: 1.75rem; margin-bottom: 1.25rem;
        background: rgba(251, 191, 36, 0.1);
        border: 1px solid rgba(251, 191, 36, 0.2);
    }
    
    .alert-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.3rem; font-weight: 700;
        color: var(--neon-amber); margin: 0 0 0.5rem 0;
    }
    
    .alert-desc { font-size: 0.95rem; color: var(--text-secondary); margin: 0; }
    
    .error-card {
        background: linear-gradient(135deg, rgba(251, 113, 133, 0.06), rgba(251, 113, 133, 0.02));
        border: 1px solid rgba(251, 113, 133, 0.25);
        border-radius: 18px;
        padding: 1.5rem 2rem;
    }
    
    .error-title { font-family: 'Space Grotesk', sans-serif; font-size: 1.1rem; font-weight: 700; color: var(--neon-rose); margin: 0 0 0.5rem 0; }
    .error-text { font-size: 0.9rem; color: var(--text-secondary); margin: 0; }
    
    /* === TABS === */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 6px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600; font-size: 0.85rem;
        color: var(--text-secondary);
        background: transparent;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover { background: rgba(139, 92, 246, 0.08); color: white; }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--neon-violet), var(--neon-blue)) !important;
        color: white !important;
        box-shadow: 0 4px 16px rgba(139, 92, 246, 0.35);
    }
    
    /* === INPUTS === */
    .stSelectbox [data-baseweb="select"],
    .stMultiSelect [data-baseweb="select"] {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox [data-baseweb="select"]:hover,
    .stMultiSelect [data-baseweb="select"]:hover {
        border-color: rgba(139, 92, 246, 0.35);
    }
    
    /* === FILE UPLOADER === */
    [data-testid="stFileUploader"] {
        background: var(--surface-1);
        border: 2px dashed rgba(139, 92, 246, 0.3);
        border-radius: 20px;
        padding: 2.5rem;
        transition: all 0.4s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: var(--neon-violet);
        background: rgba(139, 92, 246, 0.04);
        box-shadow: 0 0 40px rgba(139, 92, 246, 0.12);
    }
    
    /* === PROGRESS BAR === */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--neon-violet), var(--neon-cyan));
        border-radius: 8px;
    }
    
    /* === DATAFRAME === */
    .stDataFrame { border-radius: 16px; overflow: hidden; }
    
    .stDataFrame [data-testid="stDataFrameResizable"] {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
    }
    
    /* === RADIO === */
    .stRadio > div { gap: 2px; }
    
    .stRadio [data-testid="stMarkdownContainer"] p {
        font-family: 'Inter', sans-serif;
        font-size: 0.92rem; font-weight: 500;
        padding: 0.85rem 1.25rem;
        border-radius: 12px;
        border: 1px solid transparent;
        transition: all 0.25s ease;
        margin: 2px 0;
    }
    
    .stRadio [data-testid="stMarkdownContainer"] p:hover {
        background: rgba(139, 92, 246, 0.08);
        border-color: rgba(139, 92, 246, 0.2);
    }
    
    /* === EXPANDER === */
    .streamlit-expanderHeader {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 14px;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(139, 92, 246, 0.06);
        border-color: var(--border-glow);
    }
    
    /* === SCROLLBAR === */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb {
        background: rgba(139, 92, 246, 0.3);
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover { background: rgba(139, 92, 246, 0.5); }
    
    /* === DOWNLOAD === */
    .dl-card {
        background: var(--surface-1);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.35s ease;
    }
    
    .dl-card:hover {
        border-color: var(--border-glow);
        transform: translateY(-4px);
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.15);
    }
    
    .dl-icon { font-size: 2rem; display: block; margin-bottom: 0.5rem; }
    .dl-title { font-family: 'Space Grotesk', sans-serif; font-weight: 600; color: white; font-size: 0.95rem; margin: 0; }
    .dl-desc { font-size: 0.75rem; color: var(--text-dim); margin-top: 0.2rem; }
    
    /* === MISC === */
    .divider { height: 1px; background: var(--border-subtle); margin: 2rem 0; }
    
    .chip {
        display: inline-flex; align-items: center; gap: 6px;
        padding: 6px 14px; border-radius: 100px;
        font-size: 0.7rem; font-weight: 600;
        background: rgba(139, 92, 246, 0.1);
        color: var(--neon-violet);
        border: 1px solid rgba(139, 92, 246, 0.2);
    }
</style>

<!-- Cosmic Background -->
<div class="void-bg"></div>
<div class="noise-overlay"></div>
<div class="orb-container">
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="orb orb-3"></div>
</div>
<div class="dot-grid"></div>
<div class="scan-line"></div>
""", unsafe_allow_html=True)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def show_success(message):
    st.markdown(f"""
    <div class="toast-success">
        <div class="toast-icon">✓</div>
        <span class="toast-text">{message}</span>
    </div>
    """, unsafe_allow_html=True)


def show_warning_upload():
    st.markdown("""
    <div class="alert-box">
        <div class="alert-icon">📂</div>
        <h3 class="alert-title">No Data Loaded</h3>
        <p class="alert-desc">Upload a dataset to unlock this feature</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("↗ Go to Upload", use_container_width=True):
        st.session_state.nav_page = "upload"
        st.rerun()


def show_error(title, message, details=None):
    st.markdown(f"""
    <div class="error-card">
        <h3 class="error-title">⚠ {title}</h3>
        <p class="error-text">{message}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if details:
        with st.expander("Details"):
            st.code(details)


def get_chart_layout():
    """Return consistent chart layout."""
    return dict(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        font_family='Plus Jakarta Sans',
        title_font_size=18,
        title_font_color='white',
        legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='white')),
        margin=dict(l=40, r=40, t=60, b=40)
    )


def generate_pdf_content(report_text):
    """Generate PDF-like content (simplified as text for download)."""
    content = f"""
================================================================================
                         AI DATA ANALYST PRO - REPORT
================================================================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
--------------------------------------------------------------------------------

{report_text}

================================================================================
                              END OF REPORT
================================================================================
    """
    return content


def generate_json_report(results, df_info=None):
    """Generate JSON report from analysis results."""
    report = {
        "generated_at": datetime.now().isoformat(),
        "tool": "AI Data Analyst Pro v7",
        "analysis": results.get("analysis", ""),
        "report": results.get("report", ""),
        "visualization_code": results.get("visualization", ""),
    }
    
    if df_info:
        report["data_info"] = df_info
    
    return json.dumps(report, indent=2, default=str)


# ============================================================================
# SESSION STATE
# ============================================================================
def init_session():
    defaults = {
        'df': None,
        'df_cleaned': None,
        'processor': None,
        'profile': None,
        'analysis_results': None,
        'charts': [],
        'page': 'home',
        'nav_page': None
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


# ============================================================================
# SIDEBAR
# ============================================================================
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-logo">
            <div class="logo-mark">⬡</div>
            <h1 class="logo-text">DataMind</h1>
            <p class="logo-version">v8.0 · Ultra</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<p class="nav-section-label">Navigation</p>', unsafe_allow_html=True)
        
        pages = {
            "⬡  Dashboard": "home",
            "↑  Upload": "upload",
            "◎  Profile": "profile",
            "◫  Analytics": "analysis",
            "△  Visualize": "viz",
            "◇  AI Engine": "ai"
        }
        
        if st.session_state.nav_page:
            target = st.session_state.nav_page
            st.session_state.nav_page = None
            for label, val in pages.items():
                if val == target:
                    return val
        
        page = st.radio("Menu", list(pages.keys()), label_visibility="collapsed")
        
        st.markdown("---")
        st.markdown('<p class="nav-section-label">Status</p>', unsafe_allow_html=True)
        
        groq_key = os.getenv("GROQ_API_KEY", "")
        if groq_key.startswith("gsk_"):
            st.markdown("""
            <div class="status-card">
                <div class="status-indicator active"></div>
                <span class="status-label">AI Engine Online</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-card">
                <div class="status-indicator inactive"></div>
                <span class="status-label">AI Not Configured</span>
            </div>
            """, unsafe_allow_html=True)
        
        if st.session_state.df is not None:
            r, c = st.session_state.df.shape
            st.markdown(f"""
            <div class="status-card">
                <div class="status-indicator active"></div>
                <span class="status-label">{r:,} rows · {c} cols</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-card">
                <div class="status-indicator inactive"></div>
                <span class="status-label">No dataset</span>
            </div>
            """, unsafe_allow_html=True)
        
        return pages[page]


# ============================================================================
# 🏠 HOME PAGE
# ============================================================================
def page_home():
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">⬡</div>
        <h1 class="hero-title">Welcome to <span class="gradient-text">DataMind</span></h1>
        <p class="hero-desc">
            Next-generation data intelligence platform. Upload your data, explore patterns,
            and let our AI agents uncover hidden insights automatically.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-header"><h3>AI Agents</h3></div>', unsafe_allow_html=True)
    
    cols = st.columns(4)
    agents = [
        ("⬡", "Engineer", "Data cleaning & validation", "rgba(139, 92, 246, 0.1)", "rgba(139, 92, 246, 0.25)"),
        ("◎", "Analyst", "Statistical deep-dives", "rgba(52, 211, 153, 0.1)", "rgba(52, 211, 153, 0.25)"),
        ("△", "Visualizer", "Chart generation", "rgba(251, 113, 133, 0.1)", "rgba(251, 113, 133, 0.25)"),
        ("◫", "Reporter", "Narrative insights", "rgba(251, 191, 36, 0.1)", "rgba(251, 191, 36, 0.25)")
    ]
    
    for col, (icon, name, role, bg, border) in zip(cols, agents):
        with col:
            st.markdown(f"""
            <div class="feature-card" style="--card-glow: {bg}; --card-border: {border};">
                <div class="feature-icon" style="--icon-bg: {bg}; --icon-border: {border};">{icon}</div>
                <h4 class="feature-name">{name}</h4>
                <p class="feature-desc">{role}</p>
                <div class="feature-badge">Ready</div>
            </div>
            """, unsafe_allow_html=True)
    
    if st.session_state.df is not None:
        st.markdown('<div class="section-header"><h3>Data Overview</h3></div>', unsafe_allow_html=True)
        
        df = st.session_state.df
        cols = st.columns(5)
        stats = [
            ("≡", df.shape[0], "Rows"),
            ("◫", df.shape[1], "Columns"),
            ("#", len(df.select_dtypes(include=['number']).columns), "Numeric"),
            ("A", len(df.select_dtypes(exclude=['number']).columns), "Text"),
            ("?", int(df.isnull().sum().sum()), "Missing")
        ]
        
        for col, (icon, val, label) in zip(cols, stats):
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-icon">{icon}</div>
                    <p class="metric-value">{val:,}</p>
                    <p class="metric-label">{label}</p>
                </div>
                """, unsafe_allow_html=True)


# ============================================================================
# 📤 UPLOAD PAGE
# ============================================================================
def page_upload():
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">↑</div>
        <h1 class="hero-title"><span class="gradient-text">Upload</span> Your Data</h1>
        <p class="hero-desc">Drop a CSV or Excel file to begin your analysis journey</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded = st.file_uploader("Upload", type=['csv', 'xlsx', 'xls'], label_visibility="collapsed")
        
        if uploaded:
            try:
                processor = DataProcessor()
                df = processor.load_from_uploaded_file(uploaded)
                st.session_state.df = df
                st.session_state.processor = processor
                
                show_success(f"🎉 Loaded {df.shape[0]:,} rows × {df.shape[1]} columns successfully!")
                
                st.markdown("<br>", unsafe_allow_html=True)
                st.dataframe(df.head(10), use_container_width=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                c1, c2, c3 = st.columns(3)
                with c1:
                    if st.button("🧹 Clean Data", use_container_width=True):
                        with st.spinner("Cleaning..."):
                            df_clean = processor.clean_data()
                            profile = processor.generate_profile_text()
                            st.session_state.df_cleaned = df_clean
                            st.session_state.profile = profile
                        show_success("✨ Data cleaned successfully!")
                
                with c2:
                    if st.button("📊 Quick Stats", use_container_width=True):
                        st.dataframe(df.describe(), use_container_width=True)
                
                with c3:
                    if st.button("📋 Column Info", use_container_width=True):
                        info = pd.DataFrame({
                            'Column': df.columns,
                            'Type': df.dtypes.astype(str),
                            'Non-Null': df.count(),
                            'Unique': [df[c].nunique() for c in df.columns]
                        })
                        st.dataframe(info, use_container_width=True)
                        
            except Exception as e:
                show_error("Upload Failed", str(e), traceback.format_exc())
    
    with col2:
        st.markdown("""
        <div class="glass-panel">
            <h4 style="font-family: 'Space Grotesk', sans-serif; color: white; margin: 0 0 1rem 0; font-size: 1.05rem;">Supported Formats</h4>
            <ul style="color: var(--text-secondary); padding-left: 1.25rem; margin: 0; font-size: 0.9rem; line-height: 2.2;">
                <li>CSV files (.csv)</li>
                <li>Excel files (.xlsx, .xls)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("▷ Load Sample Data", use_container_width=True):
            sample = {
                'ID': range(1, 101),
                'Name': [f'Person_{i}' for i in range(1, 101)],
                'Age': [random.randint(22, 65) for _ in range(100)],
                'Salary': [random.randint(40000, 150000) for _ in range(100)],
                'Department': random.choices(['Sales', 'Marketing', 'IT', 'HR', 'Finance'], k=100),
                'Rating': [round(random.uniform(2.5, 5.0), 1) for _ in range(100)],
                'Years': [random.randint(1, 20) for _ in range(100)]
            }
            df = pd.DataFrame(sample)
            processor = DataProcessor()
            processor.df = df
            processor.file_path = "sample.csv"
            st.session_state.df = df
            st.session_state.processor = processor
            st.rerun()


# ============================================================================
# 🔍 PROFILE PAGE - FIXED
# ============================================================================
def page_profile():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">◎</div>
        <h1 class="hero-title">Data <span class="gradient-text">Profile</span></h1>
        <p class="hero-desc">Comprehensive overview of your dataset structure and statistics</p>
    </div>
    """, unsafe_allow_html=True)
    
    processor = st.session_state.processor
    df = st.session_state.df_cleaned if st.session_state.df_cleaned is not None else st.session_state.df
    
    # Auto clean if needed
    if st.session_state.profile is None and processor:
        try:
            with st.spinner("Analyzing data..."):
                if st.session_state.df_cleaned is None:
                    processor.clean_data()
                    st.session_state.df_cleaned = processor.df_cleaned
                    df = processor.df_cleaned if processor.df_cleaned is not None else st.session_state.df
                st.session_state.profile = processor.generate_profile_text()
        except Exception as e:
            st.warning(f"Could not auto-analyze: {e}")
            df = st.session_state.df
    
    # Stats Cards
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    cat_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    missing_count = int(df.isnull().sum().sum())
    
    cols = st.columns(5)
    stats = [
        ("≡", df.shape[0], "Rows"),
        ("◫", df.shape[1], "Columns"),
        ("#", len(num_cols), "Numeric"),
        ("A", len(cat_cols), "Text"),
        ("?", missing_count, "Missing")
    ]
    
    for col, (icon, val, label) in zip(cols, stats):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <p class="metric-value">{val:,}</p>
                <p class="metric-label">{label}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tabs
    tabs = st.tabs(["📋 Data Preview", "📊 Column Info", "❓ Missing Values", "📈 Statistics", "🔤 Categorical"])
    
    with tabs[0]:
        st.markdown('<div class="section-header"><h3>📋 Data Preview (First 50 rows)</h3></div>', unsafe_allow_html=True)
        st.dataframe(df.head(50), use_container_width=True, height=400)
    
    with tabs[1]:
        st.markdown('<div class="section-header"><h3>📊 Column Information</h3></div>', unsafe_allow_html=True)
        info_df = pd.DataFrame({
            'Column': df.columns,
            'Type': df.dtypes.astype(str),
            'Non-Null': df.count().values,
            'Null Count': df.isnull().sum().values,
            'Null %': (df.isnull().sum() / len(df) * 100).round(2).values,
            'Unique': [df[c].nunique() for c in df.columns],
            'Sample Value': [str(df[c].dropna().iloc[0]) if len(df[c].dropna()) > 0 else 'N/A' for c in df.columns]
        })
        st.dataframe(info_df, use_container_width=True, height=400)
    
    with tabs[2]:
        st.markdown('<div class="section-header"><h3>❓ Missing Values Analysis</h3></div>', unsafe_allow_html=True)
        
        missing = df.isnull().sum()
        missing_pct = (missing / len(df) * 100).round(2)
        
        if missing.sum() > 0:
            missing_df = pd.DataFrame({
                'Column': missing.index,
                'Missing Count': missing.values,
                'Missing %': missing_pct.values
            }).sort_values('Missing Count', ascending=False)
            missing_df = missing_df[missing_df['Missing Count'] > 0]
            
            c1, c2 = st.columns([1, 1])
            with c1:
                st.dataframe(missing_df, use_container_width=True)
            with c2:
                fig = px.bar(
                    missing_df, 
                    x='Column', 
                    y='Missing %',
                    color='Missing %',
                    color_continuous_scale='Reds',
                    title="Missing Values by Column"
                )
                fig.update_layout(**get_chart_layout(), height=350)
                st.plotly_chart(fig, use_container_width=True)
        else:
            show_success("✨ No missing values found! Your data is complete.")
    
    with tabs[3]:
        st.markdown('<div class="section-header"><h3>📈 Numerical Statistics</h3></div>', unsafe_allow_html=True)
        
        if num_cols:
            stats_df = df[num_cols].describe().T
            stats_df['range'] = stats_df['max'] - stats_df['min']
            stats_df['cv'] = (stats_df['std'] / stats_df['mean'] * 100).round(2)
            stats_df = stats_df.round(2)
            st.dataframe(stats_df, use_container_width=True)
            
            # Distribution plot
            st.markdown('<div class="section-header"><h3>📊 Distribution Overview</h3></div>', unsafe_allow_html=True)
            selected_col = st.selectbox("Select column to visualize:", num_cols, key="profile_num_col")
            
            c1, c2 = st.columns(2)
            with c1:
                fig = px.histogram(df, x=selected_col, nbins=30, color_discrete_sequence=['#7c3aed'],
                                  title=f"Distribution of {selected_col}")
                fig.update_layout(**get_chart_layout(), height=350)
                st.plotly_chart(fig, use_container_width=True)
            with c2:
                fig = px.box(df, y=selected_col, color_discrete_sequence=['#06b6d4'],
                            title=f"Box Plot of {selected_col}")
                fig.update_layout(**get_chart_layout(), height=350)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No numerical columns found in the dataset.")
    
    with tabs[4]:
        st.markdown('<div class="section-header"><h3>🔤 Categorical Analysis</h3></div>', unsafe_allow_html=True)
        
        if cat_cols:
            selected_cat = st.selectbox("Select categorical column:", cat_cols, key="profile_cat_col")
            
            value_counts = df[selected_cat].value_counts().head(15)
            
            c1, c2 = st.columns([1, 1])
            with c1:
                vc_df = pd.DataFrame({
                    'Value': value_counts.index,
                    'Count': value_counts.values,
                    'Percentage': (value_counts.values / len(df) * 100).round(2)
                })
                st.dataframe(vc_df, use_container_width=True)
            with c2:
                fig = px.pie(
                    values=value_counts.values,
                    names=value_counts.index,
                    title=f"Distribution of {selected_cat}",
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig.update_layout(**get_chart_layout(), height=350)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No categorical columns found in the dataset.")
    
    # Profile Text
    with st.expander("📜 Full Profile Text (for AI)"):
        if st.session_state.profile:
            st.code(st.session_state.profile)
        else:
            st.info("Click 'Clean Data' on Upload page to generate profile.")


# ============================================================================
# 📊 ANALYTICS PAGE - FIXED
# ============================================================================
def page_analysis():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">◫</div>
        <h1 class="hero-title"><span class="gradient-text">Analytics</span> Hub</h1>
        <p class="hero-desc">Discover patterns, correlations, and statistical insights in your data</p>
    </div>
    """, unsafe_allow_html=True)
    
    df = st.session_state.df_cleaned if st.session_state.df_cleaned is not None else st.session_state.df
    processor = st.session_state.processor
    
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    cat_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    
    # Analytics tabs
    tabs = st.tabs(["🔗 Correlation", "📊 Segmentation", "📈 Distribution", "📋 Summary Stats"])
    
    with tabs[0]:
        st.markdown('<div class="section-header"><h3>🔗 Correlation Matrix</h3></div>', unsafe_allow_html=True)
        
        if len(num_cols) >= 2:
            corr = df[num_cols].corr()
            
            fig = px.imshow(
                corr, 
                text_auto='.2f', 
                color_continuous_scale='RdBu_r',
                aspect='auto',
                title="Correlation Heatmap"
            )
            fig.update_layout(**get_chart_layout(), height=500)
            st.plotly_chart(fig, use_container_width=True)
            
            # Find strong correlations
            st.markdown('<div class="section-header"><h3>🎯 Strong Correlations</h3></div>', unsafe_allow_html=True)
            
            strong_corrs = []
            for i in range(len(corr.columns)):
                for j in range(i+1, len(corr.columns)):
                    val = corr.iloc[i, j]
                    if abs(val) > 0.5:
                        strong_corrs.append({
                            'Variable 1': corr.columns[i],
                            'Variable 2': corr.columns[j],
                            'Correlation': round(val, 3),
                            'Strength': 'Strong' if abs(val) > 0.7 else 'Moderate'
                        })
            
            if strong_corrs:
                st.dataframe(pd.DataFrame(strong_corrs), use_container_width=True)
            else:
                st.info("No strong correlations (|r| > 0.5) found between numeric variables.")
        else:
            st.warning("⚠️ Need at least 2 numeric columns for correlation analysis.")
    
    with tabs[1]:
        st.markdown('<div class="section-header"><h3>📊 Segmentation Analysis</h3></div>', unsafe_allow_html=True)
        
        if cat_cols and num_cols:
            c1, c2 = st.columns(2)
            with c1:
                grp_col = st.selectbox("🏷️ Group by (categorical):", cat_cols, key="seg_grp")
            with c2:
                val_col = st.selectbox("🔢 Measure (numeric):", num_cols, key="seg_val")
            
            if grp_col and val_col:
                grouped = df.groupby(grp_col)[val_col].agg(['mean', 'median', 'std', 'min', 'max', 'count']).round(2)
                grouped = grouped.sort_values('mean', ascending=False)
                grouped.columns = ['Mean', 'Median', 'Std Dev', 'Min', 'Max', 'Count']
                
                c1, c2 = st.columns([1, 1])
                with c1:
                    st.dataframe(grouped, use_container_width=True)
                with c2:
                    fig = px.bar(
                        grouped.reset_index(), 
                        x=grp_col, 
                        y='Mean',
                        color='Mean',
                        color_continuous_scale='Viridis',
                        title=f"Average {val_col} by {grp_col}"
                    )
                    fig.update_layout(**get_chart_layout(), height=400)
                    st.plotly_chart(fig, use_container_width=True)
                
                # Box plot comparison
                st.markdown("<br>", unsafe_allow_html=True)
                fig = px.box(
                    df, 
                    x=grp_col, 
                    y=val_col,
                    color=grp_col,
                    title=f"Distribution of {val_col} by {grp_col}"
                )
                fig.update_layout(**get_chart_layout(), height=400)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("⚠️ Need both categorical and numeric columns for segmentation analysis.")
    
    with tabs[2]:
        st.markdown('<div class="section-header"><h3>📈 Distribution Analysis</h3></div>', unsafe_allow_html=True)
        
        if num_cols:
            dist_col = st.selectbox("📊 Select column:", num_cols, key="dist_col")
            
            c1, c2 = st.columns(2)
            with c1:
                fig = px.histogram(
                    df, 
                    x=dist_col, 
                    nbins=30, 
                    color_discrete_sequence=['#7c3aed'],
                    title=f"Histogram of {dist_col}"
                )
                fig.update_layout(**get_chart_layout(), height=380)
                st.plotly_chart(fig, use_container_width=True)
            
            with c2:
                fig = px.box(
                    df, 
                    y=dist_col, 
                    color_discrete_sequence=['#06b6d4'],
                    title=f"Box Plot of {dist_col}"
                )
                fig.update_layout(**get_chart_layout(), height=380)
                st.plotly_chart(fig, use_container_width=True)
            
            # Stats summary
            col_data = df[dist_col].dropna()
            stats_info = {
                'Mean': col_data.mean(),
                'Median': col_data.median(),
                'Std Dev': col_data.std(),
                'Min': col_data.min(),
                'Max': col_data.max(),
                'Range': col_data.max() - col_data.min(),
                'Skewness': col_data.skew(),
                'Kurtosis': col_data.kurtosis()
            }
            
            st.markdown('<div class="section-header"><h3>📋 Distribution Stats</h3></div>', unsafe_allow_html=True)
            stats_cols = st.columns(4)
            for i, (k, v) in enumerate(stats_info.items()):
                with stats_cols[i % 4]:
                    st.metric(k, f"{v:.2f}")
        else:
            st.warning("⚠️ No numeric columns found for distribution analysis.")
    
    with tabs[3]:
        st.markdown('<div class="section-header"><h3>📋 Summary Statistics</h3></div>', unsafe_allow_html=True)
        
        st.markdown("**Numerical Columns:**")
        if num_cols:
            st.dataframe(df[num_cols].describe().round(2), use_container_width=True)
        else:
            st.info("No numerical columns.")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Categorical Columns:**")
        if cat_cols:
            cat_summary = []
            for col in cat_cols:
                try:
                    mode_vals = df[col].mode()
                    most_common = mode_vals.iloc[0] if len(mode_vals) > 0 else 'N/A'
                    
                    val_counts = df[col].value_counts()
                    most_common_count = val_counts.iloc[0] if len(val_counts) > 0 else 0
                except Exception:
                    most_common = 'N/A'
                    most_common_count = 0
                
                cat_summary.append({
                    'Column': col,
                    'Unique Values': df[col].nunique(),
                    'Most Common': most_common,
                    'Most Common Count': most_common_count,
                    'Missing': df[col].isnull().sum()
                })
            st.dataframe(pd.DataFrame(cat_summary), use_container_width=True)
        else:
            st.info("No categorical columns.")


# ============================================================================
# 📈 VISUALIZATION PAGE - ULTRA MODERN REDESIGN
# ============================================================================
def page_viz():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">△</div>
        <h1 class="hero-title"><span class="gradient-text">Visualization</span> Studio</h1>
        <p class="hero-desc">Create stunning interactive charts with AI-powered insights</p>
    </div>
    """, unsafe_allow_html=True)
    
    df = st.session_state.df_cleaned if st.session_state.df_cleaned is not None else st.session_state.df
    
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    cat_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    all_cols = df.columns.tolist()
    
    # Modern Tab Interface
    viz_tabs = st.tabs(["🎨 Chart Builder", "✨ Auto-Generate", "📊 Gallery"])
    
    # TAB 1: Chart Builder
    with viz_tabs[0]:
        col_ctrl, col_chart = st.columns([1, 2])
        
        with col_ctrl:
            st.markdown('<div class="section-header"><h3>🎨 Chart Settings</h3></div>', unsafe_allow_html=True)
            
            chart_type = st.selectbox(
                "📊 Chart Type",
                ["📊 Histogram", "📈 Scatter Plot", "📉 Line Chart", "📊 Bar Chart", 
                 "🥧 Pie Chart", "📦 Box Plot", "🔥 Heatmap", "🎻 Violin Plot"],
                key="viz_chart_type"
            )
            
            st.markdown("---")
            
            # Dynamic controls based on chart type
            if "Histogram" in chart_type:
                if num_cols:
                    x_col = st.selectbox("📍 Column", num_cols, key="hist_col")
                    bins = st.slider("📏 Bins", 10, 100, 30, key="hist_bins")
                    color_scheme = st.selectbox("🎨 Color", ["Purple", "Cyan", "Pink", "Green", "Orange"], key="hist_color")
                else:
                    st.warning("⚠️ No numeric columns")
                    x_col, bins, color_scheme = None, 30, "Purple"
            
            elif "Scatter" in chart_type:
                if len(num_cols) >= 2:
                    x_col = st.selectbox("📍 X Axis", num_cols, key="scatter_x")
                    y_col = st.selectbox("📍 Y Axis", num_cols, index=min(1, len(num_cols)-1), key="scatter_y")
                    color_by = st.selectbox("🎨 Color by", ["None"] + cat_cols, key="scatter_color")
                    show_trend = st.checkbox("📈 Show Trendline", True, key="scatter_trend")
                    size_by = st.selectbox("📏 Size by", ["None"] + num_cols, key="scatter_size")
                else:
                    st.warning("⚠️ Need 2+ numeric columns")
                    x_col, y_col, color_by, show_trend, size_by = None, None, "None", False, "None"
            
            elif "Line" in chart_type:
                if num_cols:
                    x_col = st.selectbox("📍 X Axis", all_cols, key="line_x")
                    y_col = st.selectbox("📍 Y Axis", num_cols, key="line_y")
                    smooth = st.checkbox("✨ Smooth Line", False, key="line_smooth")
                else:
                    st.warning("⚠️ No numeric columns")
                    x_col, y_col, smooth = None, None, False
            
            elif "Bar" in chart_type:
                if cat_cols:
                    x_col = st.selectbox("📍 Category", cat_cols, key="bar_col")
                    top_n = st.slider("🔝 Show Top N", 5, 25, 10, key="bar_top")
                    if num_cols:
                        agg_col = st.selectbox("📊 Aggregate", ["Count"] + num_cols, key="bar_agg")
                    else:
                        agg_col = "Count"
                    horizontal = st.checkbox("↔️ Horizontal", False, key="bar_horiz")
                else:
                    st.warning("⚠️ No categorical columns")
                    x_col, top_n, agg_col, horizontal = None, 10, "Count", False
            
            elif "Pie" in chart_type:
                if cat_cols:
                    x_col = st.selectbox("📍 Category", cat_cols, key="pie_col")
                    top_n = st.slider("🔝 Show Top N", 3, 15, 6, key="pie_top")
                    donut = st.checkbox("🍩 Donut Style", False, key="pie_donut")
                else:
                    st.warning("⚠️ No categorical columns")
                    x_col, top_n, donut = None, 6, False
            
            elif "Box" in chart_type:
                if num_cols:
                    y_col = st.selectbox("📍 Value", num_cols, key="box_val")
                    group_by = st.selectbox("🏷️ Group by", ["None"] + cat_cols, key="box_grp")
                    show_points = st.checkbox("• Show Points", False, key="box_points")
                else:
                    st.warning("⚠️ No numeric columns")
                    y_col, group_by, show_points = None, "None", False
            
            elif "Heatmap" in chart_type:
                if len(num_cols) >= 2:
                    selected_cols = st.multiselect("📍 Select Columns", num_cols, default=num_cols[:min(8, len(num_cols))], key="heat_cols")
                    color_scale = st.selectbox("🎨 Color Scale", ["RdBu_r", "Viridis", "Plasma", "Cividis", "Turbo"], key="heat_color")
                else:
                    st.warning("⚠️ Need 2+ numeric columns")
                    selected_cols, color_scale = [], "RdBu_r"
            
            elif "Violin" in chart_type:
                if num_cols:
                    y_col = st.selectbox("📍 Value", num_cols, key="violin_val")
                    group_by = st.selectbox("🏷️ Group by", ["None"] + cat_cols, key="violin_grp")
                    show_box = st.checkbox("📦 Show Box Inside", True, key="violin_box")
                else:
                    st.warning("⚠️ No numeric columns")
                    y_col, group_by, show_box = None, "None", True
    
        
        with col_chart:
            st.markdown('<div class="section-header"><h3>🖼️ Chart Preview</h3></div>', unsafe_allow_html=True)
            
            layout = get_chart_layout()
            layout['height'] = 550
            
            color_map = {
                "Purple": "#7c3aed", "Cyan": "#06b6d4", "Pink": "#ec4899", 
                "Green": "#10b981", "Orange": "#f59e0b"
            }
            
            try:
                if "Histogram" in chart_type and num_cols and x_col:
                    fig = px.histogram(
                        df, x=x_col, nbins=bins,
                        color_discrete_sequence=[color_map.get(color_scheme, "#7c3aed")],
                        title=f"📊 Distribution of {x_col}"
                    )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Quick stats
                    col_data = df[x_col].dropna()
                    c1, c2, c3, c4 = st.columns(4)
                    c1.metric("Mean", f"{col_data.mean():.2f}")
                    c2.metric("Median", f"{col_data.median():.2f}")
                    c3.metric("Std Dev", f"{col_data.std():.2f}")
                    c4.metric("Range", f"{col_data.max() - col_data.min():.2f}")
                
                elif "Scatter" in chart_type and len(num_cols) >= 2 and x_col and y_col:
                    fig = px.scatter(
                        df, x=x_col, y=y_col,
                        color=None if color_by == "None" else color_by,
                        size=None if size_by == "None" else size_by,
                        trendline="ols" if show_trend else None,
                        title=f"📈 {y_col} vs {x_col}",
                        opacity=0.7
                    )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Correlation coefficient
                    corr = df[[x_col, y_col]].corr().iloc[0, 1]
                    c1, c2 = st.columns(2)
                    c1.metric("Correlation", f"{corr:.3f}")
                    c2.metric("R² (if linear)", f"{corr**2:.3f}")
                
                elif "Line" in chart_type and num_cols and x_col and y_col:
                    df_sorted = df.sort_values(x_col)
                    fig = px.line(
                        df_sorted, x=x_col, y=y_col,
                        color_discrete_sequence=['#7c3aed'],
                        title=f"📉 {y_col} over {x_col}"
                    )
                    if smooth:
                        fig.update_traces(line_shape='spline')
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Trend info
                    c1, c2 = st.columns(2)
                    c1.metric("Min", f"{df_sorted[y_col].min():.2f}")
                    c2.metric("Max", f"{df_sorted[y_col].max():.2f}")
                
                elif "Bar" in chart_type and cat_cols and x_col:
                    if agg_col == "Count":
                        vc = df[x_col].value_counts().head(top_n)
                        if horizontal:
                            fig = px.bar(
                                y=vc.index, x=vc.values,
                                color=vc.values, color_continuous_scale='Viridis',
                                title=f"📊 Count of {x_col}",
                                orientation='h'
                            )
                        else:
                            fig = px.bar(
                                x=vc.index, y=vc.values,
                                color=vc.values, color_continuous_scale='Viridis',
                                title=f"📊 Count of {x_col}"
                            )
                    else:
                        agg_df = df.groupby(x_col)[agg_col].mean().sort_values(ascending=False).head(top_n)
                        if horizontal:
                            fig = px.bar(
                                y=agg_df.index, x=agg_df.values,
                                color=agg_df.values, color_continuous_scale='Viridis',
                                title=f"📊 Average {agg_col} by {x_col}",
                                orientation='h'
                            )
                        else:
                            fig = px.bar(
                                x=agg_df.index, y=agg_df.values,
                                color=agg_df.values, color_continuous_scale='Viridis',
                                title=f"📊 Average {agg_col} by {x_col}"
                            )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                
                elif "Pie" in chart_type and cat_cols and x_col:
                    vc = df[x_col].value_counts().head(top_n)
                    fig = px.pie(
                        values=vc.values, names=vc.index,
                        color_discrete_sequence=px.colors.qualitative.Set3,
                        title=f"🥧 Distribution of {x_col}",
                        hole=0.4 if donut else 0
                    )
                    fig.update_layout(**layout)
                    fig.update_traces(textposition='inside', textinfo='percent+label')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif "Box" in chart_type and num_cols and y_col:
                    fig = px.box(
                        df, y=y_col,
                        x=None if group_by == "None" else group_by,
                        color=None if group_by == "None" else group_by,
                        points='all' if show_points else 'outliers',
                        title=f"📦 Box Plot of {y_col}"
                    )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                
                elif "Heatmap" in chart_type and selected_cols and len(selected_cols) >= 2:
                    corr = df[selected_cols].corr()
                    fig = px.imshow(
                        corr, text_auto='.2f',
                        color_continuous_scale=color_scale,
                        title="🔥 Correlation Heatmap",
                        aspect='auto'
                    )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Strong correlations
                    st.markdown("**🔍 Strong Correlations:**")
                    strong = []
                    for i in range(len(corr.columns)):
                        for j in range(i+1, len(corr.columns)):
                            val = corr.iloc[i, j]
                            if abs(val) > 0.6:
                                strong.append(f"{corr.columns[i]} ↔ {corr.columns[j]}: {val:.3f}")
                    if strong:
                        for s in strong[:5]:
                            st.text(s)
                    else:
                        st.info("No strong correlations found (|r| > 0.6)")
                
                elif "Violin" in chart_type and num_cols and y_col:
                    fig = px.violin(
                        df, y=y_col,
                        x=None if group_by == "None" else group_by,
                        color=None if group_by == "None" else group_by,
                        box=show_box, points="outliers",
                        title=f"🎻 Violin Plot of {y_col}"
                    )
                    fig.update_layout(**layout)
                    st.plotly_chart(fig, use_container_width=True)
                
                else:
                    st.info("👆 Configure the chart options on the left to generate a visualization.")
            
            except Exception as e:
                show_error("Chart Error", str(e), traceback.format_exc())
    
    # TAB 2: Auto-Generate
    with viz_tabs[1]:
        st.markdown('<div class="section-header"><h3>✨ Auto-Generate All Charts</h3></div>', unsafe_allow_html=True)
        st.markdown("🤖 Let AI automatically create the best visualizations for your dataset")
        st.markdown("---")
        
        if st.button("🚀 Generate All Charts Automatically", type="primary", use_container_width=True):
            try:
                with st.spinner("🎨 Creating beautiful visualizations..."):
                    viz = DataVisualizer(df)
                    figs = viz.auto_generate_charts()
                    
                    layout = get_chart_layout()
                    layout['height'] = 400
                    
                    for i in range(0, len(figs), 2):
                        cols = st.columns(2)
                        for j, col in enumerate(cols):
                            if i + j < len(figs):
                                figs[i + j].update_layout(**layout)
                                col.plotly_chart(figs[i + j], use_container_width=True)
                    
                    show_success(f"🎉 Generated {len(figs)} charts automatically!")
            except Exception as e:
                show_error("Auto-Generate Error", str(e), traceback.format_exc())
    
    # TAB 3: Gallery
    with viz_tabs[2]:
        st.markdown('<div class="section-header"><h3>📊 Chart Gallery</h3></div>', unsafe_allow_html=True)
        st.info("🚧 Gallery feature coming soon! This will showcase your saved visualizations.")
        
        # Placeholder for saved charts
        st.markdown("""
        **Upcoming Features:**
        - 💾 Save favorite charts
        - 🗂️ Organize charts into collections
        - 📥 Export charts as PNG/SVG/PDF
        - 🔗 Share chart permalinks
        """)


# ============================================================================
# AI ENGINE PAGE
# ============================================================================
def page_ai():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-section">
        <div class="hero-icon">◇</div>
        <h1 class="hero-title"><span class="gradient-text">AI Engine</span></h1>
        <p class="hero-desc">Multi-agent intelligence for deep data analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    groq_key = os.getenv("GROQ_API_KEY", "")
    
    if not groq_key.startswith("gsk_"):
        st.markdown("""
        <div class="alert-box">
            <div class="alert-icon">◇</div>
            <h3 class="alert-title">Configuration Required</h3>
            <p class="alert-desc">An API key is needed to activate the AI engine</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-panel" style="text-align: center;">
            <h4 style="font-family: 'Space Grotesk', sans-serif; color: white; margin: 0 0 1rem;">Setup Guide</h4>
            <ol style="color: var(--text-secondary); text-align: left; padding-left: 2rem; line-height: 2.2; font-size: 0.9rem;">
                <li>Visit <a href="https://console.groq.com" target="_blank" style="color: var(--neon-violet);">console.groq.com</a></li>
                <li>Create a free account</li>
                <li>Generate an API key</li>
                <li>Add to your <code style="background: rgba(139,92,246,0.15); padding: 2px 8px; border-radius: 6px;">.env</code> file</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Agent cards
    st.markdown('<div class="section-header"><h3>Agent Pipeline</h3></div>', unsafe_allow_html=True)
    
    cols = st.columns(4)
    agents = [
        ("⬡", "Engineer", "Clean & validate", "rgba(139, 92, 246, 0.1)", "rgba(139, 92, 246, 0.25)"),
        ("◎", "Analyst", "Statistical analysis", "rgba(52, 211, 153, 0.1)", "rgba(52, 211, 153, 0.25)"),
        ("△", "Visualizer", "Chart generation", "rgba(251, 113, 133, 0.1)", "rgba(251, 113, 133, 0.25)"),
        ("▫", "Reporter", "Narrative output", "rgba(251, 191, 36, 0.1)", "rgba(251, 191, 36, 0.25)")
    ]
    
    for col, (icon, name, desc, bg, border) in zip(cols, agents):
        with col:
            st.markdown(f"""
            <div class="feature-card" style="--card-glow: {bg}; --card-border: {border};">
                <div class="feature-icon" style="--icon-bg: {bg}; --icon-border: {border};">{icon}</div>
                <h4 class="feature-name">{name}</h4>
                <p class="feature-desc">{desc}</p>
                <div class="feature-badge">Ready</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Run Analysis Button
    if st.button("◇  Launch Analysis Pipeline", type="primary", use_container_width=True):
        try:
            from agents.crew_agents import DataAnalysisCrew
            
            processor = st.session_state.processor
            profile = st.session_state.profile
            
            # Ensure profile exists
            if profile is None:
                with st.spinner("Preparing data profile..."):
                    if processor is None:
                        processor = DataProcessor()
                        processor.df = st.session_state.df
                        processor.file_path = "data.csv"
                        st.session_state.processor = processor
                    
                    processor.clean_data()
                    profile = processor.generate_profile_text()
                    st.session_state.profile = profile
            
            progress = st.progress(0, "Initializing agent pipeline...")
            
            file_path = processor.file_path if processor and processor.file_path else "data"
            crew = DataAnalysisCrew(file_path)
            
            steps = [
                ("⬡ Engineering data...", 20),
                ("◎ Running analysis...", 45),
                ("△ Generating visuals...", 70),
                ("▫ Writing report...", 90),
                ("◇ Finalizing...", 100)
            ]
            
            for text, pct in steps:
                progress.progress(pct, text)
                time.sleep(0.4)
            
            results = crew.run_full_analysis(profile)
            progress.progress(100, "◇ Analysis Complete")
            
            # Check if results contain errors
            if results and isinstance(results, dict):
                # Check for error indicators in results
                has_error = False
                for key, value in results.items():
                    if isinstance(value, str) and "Error executing task" in value:
                        has_error = True
                        error_msg = value
                        break
                
                if has_error:
                    st.error("Analysis pipeline failed")
                    if "invalid_api_key" in error_msg or "Invalid API Key" in error_msg:
                        st.markdown("""
                        <div class="alert-box">
                            <div class="alert-icon">◇</div>
                            <h3 class="alert-title">Invalid API Key</h3>
                            <p class="alert-desc">Your API key appears to be invalid or expired. Please check your <code style="background: rgba(139,92,246,0.15); padding: 2px 8px; border-radius: 6px;">.env</code> configuration and restart the app.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error(error_msg)
                    
                    # Don't save failed results
                    st.session_state.analysis_results = None
                else:
                    st.session_state.analysis_results = results
                    time.sleep(0.3)
                    show_success("Analysis complete — results ready below")
            else:
                st.error("Analysis returned invalid results")
            
        except ImportError as e:
            show_error(
                "Import Error",
                f"Could not import AI agents: {e}",
                "Make sure agents/crew_agents.py exists and groq package is installed."
            )
        except Exception as e:
            show_error(
                "AI Analysis Error",
                str(e),
                traceback.format_exc()
            )
    
    # Display Results
    if st.session_state.analysis_results and isinstance(st.session_state.analysis_results, dict):
        st.markdown("---")
        st.markdown('<div class="section-header"><h3>Results</h3></div>', unsafe_allow_html=True)
        
        results = st.session_state.analysis_results
        
        tabs = st.tabs(["◇ Analysis", "▫ Report", "△ Code", "↓ Download"])
        
        with tabs[0]:
            st.markdown("### Analysis Output")
            try:
                analysis_text = results.get("analysis", "")
                if analysis_text and len(analysis_text.strip()) > 0 and "Error executing task" not in analysis_text:
                    st.markdown(analysis_text)
                else:
                    st.info("No analysis data available. The pipeline may not have completed successfully.")
            except Exception as e:
                st.error(f"Error displaying analysis: {str(e)}")
        
        with tabs[1]:
            st.markdown("### Generated Report")
            try:
                report_text = results.get("report", "")
                if report_text and len(report_text.strip()) > 0 and "Error executing task" not in report_text:
                    st.markdown(report_text)
                else:
                    st.info("No report available. The pipeline may not have completed successfully.")
            except Exception as e:
                st.error(f"Error displaying report: {str(e)}")
        
        with tabs[2]:
            st.markdown("### Visualization Code")
            try:
                viz_code = results.get("visualization", "")
                if viz_code and len(viz_code.strip()) > 0 and "Error executing task" not in viz_code:
                    st.code(viz_code, language="python")
                else:
                    st.info("No visualization code available. The pipeline may not have completed successfully.")
            except Exception as e:
                st.error(f"Error displaying code: {str(e)}")
        
        with tabs[3]:
            st.markdown("### Download Reports")
            
            # Get report text and df_info
            report_text = results.get("report", "")
            df_info = None
            
            # Check if report is valid
            if not report_text or len(report_text.strip()) == 0 or "Error executing task" in report_text:
                st.info("No valid report available for download. Run a successful analysis first.")
            else:
                # Prepare data info
                try:
                    if st.session_state.df is not None:
                        df = st.session_state.df
                        df_info = {
                            "rows": int(df.shape[0]),
                            "columns": int(df.shape[1]),
                            "column_names": df.columns.tolist(),
                            "dtypes": df.dtypes.astype(str).to_dict()
                        }
                    else:
                        st.warning("No data available for enhanced download.")
                except Exception as e:
                    st.error(f"Error preparing download: {str(e)}")
                    df_info = None
                
                # Download buttons
                c1, c2 = st.columns(2)
                
                with c1:
                    st.markdown("""
                    <div class="dl-card">
                        <div class="dl-icon">▫</div>
                        <p class="dl-title">PDF Report</p>
                        <p class="dl-desc">Formatted text report</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    try:
                        pdf_content = generate_pdf_content(report_text)
                        st.download_button(
                            "↓ Download PDF Report",
                            pdf_content,
                            f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            "text/plain",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"Error generating PDF: {str(e)}")
                
                with c2:
                    st.markdown("""
                    <div class="dl-card">
                        <div class="dl-icon">◇</div>
                        <p class="dl-title">JSON Export</p>
                        <p class="dl-desc">Machine-readable format</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if df_info:
                        try:
                            json_content = generate_json_report(results, df_info)
                            st.download_button(
                                "↓ Download JSON Report",
                                json_content,
                                f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                                "application/json",
                                use_container_width=True
                            )
                        except Exception as e:
                            st.error(f"Error generating JSON: {str(e)}")
                    else:
                        st.info("Data info not available for JSON export")
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Markdown download
                try:
                    st.download_button(
                        "↓ Download Markdown Report",
                        report_text,
                        f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                        "text/markdown",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"Error downloading markdown: {str(e)}")


# ============================================================================
# MAIN
# ============================================================================
def main():
    init_session()
    page = render_sidebar()
    
    pages = {
        "home": page_home,
        "upload": page_upload,
        "profile": page_profile,
        "analysis": page_analysis,
        "viz": page_viz,
        "ai": page_ai
    }
    
    pages.get(page, page_home)()


if __name__ == "__main__":
    main()
