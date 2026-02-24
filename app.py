"""
🧠 AI Data Analyst Pro - v7 FIXED
=================================
Fixed: Profile, Analytics, Visualize, AI Insights
Added: PDF & JSON download options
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
    page_title="🧠 AI Data Analyst Pro",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# 🎨 ULTRA MODERN CSS - STUNNING VISUAL EFFECTS
# ============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Outfit:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap');
    
    :root {
        --bg-dark: #000212;
        --bg-card: rgba(5, 5, 30, 0.7);
        --purple-1: #7c3aed;
        --purple-2: #a855f7;
        --purple-3: #c084fc;
        --cyan: #06b6d4;
        --emerald: #10b981;
        --rose: #f43f5e;
        --amber: #f59e0b;
        --pink: #ec4899;
        --blue: #3b82f6;
        --text-white: #ffffff;
        --text-gray: #94a3b8;
        --text-muted: #64748b;
        --glass-border: rgba(255, 255, 255, 0.08);
    }
    
    * { scroll-behavior: smooth; box-sizing: border-box; }
    
    #MainMenu, footer, header, .stDeployButton { display: none !important; }
    
    .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background: var(--bg-dark);
        min-height: 100vh;
    }
    
    /* ===== ANIMATED BACKGROUNDS ===== */
    .gradient-bg {
        position: fixed;
        inset: 0;
        z-index: -5;
        background: linear-gradient(135deg, #000212 0%, #0a0a2e 50%, #000212 100%);
    }
    
    .mesh {
        position: fixed;
        inset: 0;
        z-index: -4;
        background: 
            radial-gradient(at 0% 0%, rgba(124, 58, 237, 0.25) 0, transparent 50%),
            radial-gradient(at 100% 0%, rgba(236, 72, 153, 0.15) 0, transparent 50%),
            radial-gradient(at 100% 100%, rgba(6, 182, 212, 0.2) 0, transparent 50%),
            radial-gradient(at 0% 100%, rgba(16, 185, 129, 0.15) 0, transparent 50%);
        animation: meshPulse 20s ease-in-out infinite;
    }
    
    @keyframes meshPulse {
        0%, 100% { filter: hue-rotate(0deg); transform: scale(1); }
        50% { filter: hue-rotate(15deg); transform: scale(1.02); }
    }
    
    .aurora {
        position: fixed;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        z-index: -3;
        background: conic-gradient(from 0deg at 50% 50%,
            transparent 0deg, rgba(124, 58, 237, 0.08) 60deg,
            transparent 120deg, rgba(6, 182, 212, 0.06) 180deg,
            transparent 240deg, rgba(236, 72, 153, 0.07) 300deg,
            transparent 360deg);
        animation: auroraRotate 60s linear infinite;
    }
    
    @keyframes auroraRotate { 100% { transform: rotate(360deg); } }
    
    .particles { position: fixed; inset: 0; z-index: -2; overflow: hidden; }
    
    .particle {
        position: absolute;
        width: 3px; height: 3px;
        background: rgba(255, 255, 255, 0.6);
        border-radius: 50%;
        box-shadow: 0 0 10px rgba(139, 92, 246, 0.5);
        animation: particleRise 20s linear infinite;
    }
    
    .particle:nth-child(1) { left: 5%; animation-duration: 25s; }
    .particle:nth-child(2) { left: 15%; animation-duration: 20s; animation-delay: -3s; }
    .particle:nth-child(3) { left: 25%; animation-duration: 28s; animation-delay: -5s; }
    .particle:nth-child(4) { left: 35%; animation-duration: 22s; animation-delay: -8s; }
    .particle:nth-child(5) { left: 45%; animation-duration: 30s; animation-delay: -10s; }
    .particle:nth-child(6) { left: 55%; animation-duration: 18s; animation-delay: -2s; }
    .particle:nth-child(7) { left: 65%; animation-duration: 26s; animation-delay: -7s; }
    .particle:nth-child(8) { left: 75%; animation-duration: 24s; animation-delay: -12s; }
    .particle:nth-child(9) { left: 85%; animation-duration: 21s; animation-delay: -4s; }
    .particle:nth-child(10) { left: 95%; animation-duration: 27s; animation-delay: -9s; }
    
    @keyframes particleRise {
        0% { transform: translateY(100vh) scale(0); opacity: 0; }
        10% { opacity: 1; transform: translateY(90vh) scale(1); }
        100% { transform: translateY(-100vh) scale(0.5); opacity: 0; }
    }
    
    .grid-lines {
        position: fixed;
        inset: 0;
        z-index: -1;
        background-image: 
            linear-gradient(rgba(124, 58, 237, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(124, 58, 237, 0.03) 1px, transparent 1px);
        background-size: 50px 50px;
        mask-image: radial-gradient(ellipse 80% 50% at 50% 50%, black, transparent);
        animation: gridPulse 5s ease-in-out infinite;
    }
    
    @keyframes gridPulse { 0%, 100% { opacity: 0.3; } 50% { opacity: 0.7; } }
    
    .blobs {
        position: fixed;
        inset: 0;
        z-index: -1;
        overflow: hidden;
        filter: blur(100px);
        opacity: 0.4;
    }
    
    .blob {
        position: absolute;
        border-radius: 50%;
        animation: blobFloat 25s ease-in-out infinite;
    }
    
    .blob:nth-child(1) {
        width: 600px; height: 600px;
        background: linear-gradient(135deg, var(--purple-1), var(--pink));
        top: -20%; left: -10%;
    }
    
    .blob:nth-child(2) {
        width: 500px; height: 500px;
        background: linear-gradient(135deg, var(--cyan), var(--emerald));
        bottom: -15%; right: -10%;
        animation-delay: -8s;
    }
    
    .blob:nth-child(3) {
        width: 400px; height: 400px;
        background: linear-gradient(135deg, var(--rose), var(--amber));
        top: 50%; left: 50%;
        transform: translate(-50%, -50%);
        animation-delay: -16s;
    }
    
    @keyframes blobFloat {
        0%, 100% { transform: translate(0, 0) scale(1); }
        50% { transform: translate(-30px, 50px) scale(0.9); }
    }
    
    /* ===== HERO ===== */
    .hero-container {
        position: relative;
        padding: 3.5rem 3rem;
        margin-bottom: 2rem;
        border-radius: 28px;
        background: linear-gradient(180deg, rgba(10, 10, 40, 0.8) 0%, rgba(5, 5, 25, 0.9) 100%);
        border: 1px solid var(--glass-border);
        backdrop-filter: blur(20px);
        overflow: hidden;
        animation: heroEnter 0.8s ease-out;
    }
    
    @keyframes heroEnter {
        from { opacity: 0; transform: translateY(40px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .hero-container::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--purple-1), var(--cyan), var(--pink), transparent);
        background-size: 200% 100%;
        animation: borderFlow 4s linear infinite;
    }
    
    @keyframes borderFlow {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }
    
    .hero-emoji { font-size: 4rem; display: block; margin-bottom: 1rem; animation: emojiFloat 3s ease-in-out infinite; }
    
    @keyframes emojiFloat {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    .hero-title {
        font-family: 'Outfit', sans-serif;
        font-size: 3rem;
        font-weight: 800;
        color: white;
        margin: 0;
        letter-spacing: -2px;
    }
    
    .hero-subtitle {
        color: var(--text-gray);
        margin: 0.75rem 0 0 0;
        font-size: 1.1rem;
    }
    
    /* ===== CARDS ===== */
    .glass-card {
        background: linear-gradient(180deg, rgba(15, 15, 45, 0.9) 0%, rgba(5, 5, 25, 0.95) 100%);
        border: 1px solid var(--glass-border);
        border-radius: 24px;
        padding: 2rem;
        backdrop-filter: blur(20px);
        transition: all 0.4s ease;
        animation: cardReveal 0.6s ease-out;
    }
    
    @keyframes cardReveal {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .glass-card:hover {
        transform: translateY(-8px);
        border-color: rgba(124, 58, 237, 0.4);
        box-shadow: 0 30px 60px rgba(0, 0, 0, 0.2), 0 0 60px rgba(124, 58, 237, 0.15);
    }
    
    /* ===== STAT CARDS ===== */
    .stat-card {
        background: linear-gradient(180deg, rgba(15, 15, 45, 0.9) 0%, rgba(5, 5, 25, 0.95) 100%);
        border: 1px solid var(--glass-border);
        border-radius: 20px;
        padding: 1.5rem 1.25rem;
        text-align: center;
        transition: all 0.4s ease;
        animation: statEnter 0.5s cubic-bezier(0.34, 1.56, 0.64, 1) backwards;
    }
    
    .stat-card:nth-child(1) { animation-delay: 0.1s; }
    .stat-card:nth-child(2) { animation-delay: 0.15s; }
    .stat-card:nth-child(3) { animation-delay: 0.2s; }
    .stat-card:nth-child(4) { animation-delay: 0.25s; }
    .stat-card:nth-child(5) { animation-delay: 0.3s; }
    
    @keyframes statEnter {
        from { opacity: 0; transform: scale(0.5) translateY(30px); }
        to { opacity: 1; transform: scale(1) translateY(0); }
    }
    
    .stat-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: var(--stat-accent, var(--purple-1));
        transform: scaleX(0);
        transition: transform 0.4s ease;
    }
    
    .stat-card:hover::before { transform: scaleX(1); }
    
    .stat-card:hover {
        transform: translateY(-10px) scale(1.03);
        border-color: var(--stat-accent, var(--purple-1));
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.2);
    }
    
    .stat-emoji { font-size: 2.5rem; display: block; margin-bottom: 0.75rem; animation: statFloat 3s ease-in-out infinite; }
    
    @keyframes statFloat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.1); }
    }
    
    .stat-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #fff, var(--stat-accent, var(--purple-2)));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }
    
    .stat-label {
        font-size: 0.65rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 0.5rem;
    }
    
    /* ===== SECTION HEADERS ===== */
    .section-header {
        display: flex;
        align-items: center;
        gap: 1.25rem;
        margin: 3rem 0 1.75rem 0;
        animation: sectionFade 0.6s ease-out;
    }
    
    @keyframes sectionFade {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .section-header h3 {
        font-family: 'Outfit', sans-serif;
        font-size: 1.4rem;
        font-weight: 700;
        color: var(--text-white);
        margin: 0;
    }
    
    .section-header::after {
        content: '';
        flex: 1;
        height: 2px;
        background: linear-gradient(90deg, rgba(124, 58, 237, 0.7) 0%, transparent 100%);
    }
    
    /* ===== AGENT CARDS ===== */
    .agent-card {
        background: linear-gradient(180deg, rgba(15, 15, 45, 0.9) 0%, rgba(5, 5, 25, 0.95) 100%);
        border: 1px solid var(--glass-border);
        border-radius: 28px;
        padding: 2.5rem 1.75rem;
        text-align: center;
        transition: all 0.5s ease;
        animation: agentEnter 0.7s ease-out backwards;
    }
    
    .agent-card:nth-child(1) { animation-delay: 0.1s; }
    .agent-card:nth-child(2) { animation-delay: 0.2s; }
    .agent-card:nth-child(3) { animation-delay: 0.3s; }
    .agent-card:nth-child(4) { animation-delay: 0.4s; }
    
    @keyframes agentEnter {
        from { opacity: 0; transform: translateY(50px) scale(0.9); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }
    
    .agent-card:hover {
        transform: translateY(-15px) scale(1.02);
        border-color: var(--agent-border, var(--purple-1));
        box-shadow: 0 40px 80px rgba(0, 0, 0, 0.25), 0 0 60px var(--agent-glow, rgba(124, 58, 237, 0.2));
    }
    
    .agent-emoji { font-size: 4rem; display: block; margin-bottom: 1.25rem; animation: agentHover 3s ease-in-out infinite; }
    
    @keyframes agentHover {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-12px); }
    }
    
    .agent-name {
        font-family: 'Outfit', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--text-white);
        margin: 0 0 0.4rem 0;
    }
    
    .agent-role {
        font-size: 0.95rem;
        color: var(--text-gray);
        margin: 0;
    }
    
    .agent-status {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        padding: 10px 20px;
        border-radius: 100px;
        font-size: 0.8rem;
        font-weight: 700;
        margin-top: 1.5rem;
        background: rgba(16, 185, 129, 0.15);
        color: var(--emerald);
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    
    .agent-status::before {
        content: '';
        width: 10px; height: 10px;
        border-radius: 50%;
        background: currentColor;
        animation: statusPing 2s ease-in-out infinite;
    }
    
    @keyframes statusPing {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.2); opacity: 0.6; }
    }
    
    /* ===== SIDEBAR ===== */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #000212 0%, #050520 50%, #000212 100%);
        border-right: 1px solid var(--glass-border);
    }
    
    section[data-testid="stSidebar"] > div { padding-top: 2rem; }
    
    .sidebar-brand {
        text-align: center;
        padding: 2rem 1.25rem;
        border-bottom: 1px solid var(--glass-border);
        margin-bottom: 1.5rem;
    }
    
    .brand-emoji {
        font-size: 4rem;
        display: block;
        margin-bottom: 1rem;
        animation: brandFloat 4s ease-in-out infinite;
    }
    
    @keyframes brandFloat {
        0%, 100% { transform: translateY(0) rotate(0deg); }
        50% { transform: translateY(-10px) rotate(-3deg); }
    }
    
    .brand-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #fff, var(--purple-2));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    
    .brand-subtitle {
        font-size: 0.6rem;
        color: var(--text-muted);
        margin: 0.5rem 0 0 0;
        letter-spacing: 3px;
        text-transform: uppercase;
    }
    
    .nav-label {
        font-size: 0.55rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.75rem;
        padding-left: 0.5rem;
    }
    
    .status-pill {
        background: rgba(10, 10, 35, 0.7);
        border: 1px solid var(--glass-border);
        border-radius: 16px;
        padding: 1rem 1.5rem;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 1rem;
        transition: all 0.3s ease;
    }
    
    .status-pill:hover {
        background: rgba(124, 58, 237, 0.1);
        border-color: rgba(124, 58, 237, 0.3);
        transform: translateX(6px);
    }
    
    .status-dot {
        width: 12px; height: 12px;
        border-radius: 50%;
    }
    
    .status-dot.on { 
        background: var(--emerald); 
        box-shadow: 0 0 20px var(--emerald);
        animation: dotPulse 2s ease-in-out infinite;
    }
    
    @keyframes dotPulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.2); }
    }
    
    .status-dot.off { background: var(--rose); box-shadow: 0 0 12px var(--rose); }
    
    .status-text { font-size: 0.9rem; color: var(--text-gray); font-weight: 500; }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, var(--purple-1), var(--pink));
        color: white;
        border: none;
        padding: 1.1rem 2.5rem;
        border-radius: 18px;
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 1rem;
        transition: all 0.4s ease;
        box-shadow: 0 12px 35px rgba(124, 58, 237, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 20px 50px rgba(124, 58, 237, 0.5);
    }
    
    /* ===== SUCCESS BOX ===== */
    .success-box {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(6, 182, 212, 0.08));
        border: 1px solid rgba(16, 185, 129, 0.4);
        border-radius: 20px;
        padding: 1.75rem 2rem;
        display: flex;
        align-items: center;
        gap: 1.25rem;
        animation: successBounce 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    
    @keyframes successBounce {
        0% { opacity: 0; transform: scale(0.5) translateY(20px); }
        100% { opacity: 1; transform: scale(1) translateY(0); }
    }
    
    .success-emoji { font-size: 2.5rem; }
    .success-text { font-family: 'Outfit', sans-serif; color: var(--emerald); font-weight: 600; font-size: 1.1rem; }
    
    /* ===== WARNING BOX ===== */
    .warning-box {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.12), rgba(245, 158, 11, 0.04));
        border: 1px solid rgba(245, 158, 11, 0.4);
        border-radius: 20px;
        padding: 2rem 2.5rem;
        text-align: center;
    }
    
    .warning-emoji { font-size: 3.5rem; display: block; margin-bottom: 1rem; animation: warningPulse 1.5s ease-in-out infinite; }
    
    @keyframes warningPulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.1); }
    }
    
    .warning-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.4rem;
        font-weight: 700;
        color: var(--amber);
        margin: 0 0 0.75rem 0;
    }
    
    .warning-text { font-size: 1rem; color: var(--text-gray); margin: 0 0 1.5rem 0; }
    
    /* ===== ERROR BOX ===== */
    .error-box {
        background: linear-gradient(135deg, rgba(244, 63, 94, 0.12), rgba(244, 63, 94, 0.04));
        border: 1px solid rgba(244, 63, 94, 0.4);
        border-radius: 20px;
        padding: 2rem 2.5rem;
    }
    
    .error-emoji { font-size: 3rem; display: block; margin-bottom: 1rem; }
    .error-title { font-family: 'Outfit', sans-serif; font-size: 1.3rem; font-weight: 700; color: var(--rose); margin: 0 0 0.75rem 0; }
    .error-text { font-size: 0.95rem; color: var(--text-gray); margin: 0; }
    
    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 5px;
        background: rgba(10, 10, 35, 0.8);
        border: 1px solid var(--glass-border);
        border-radius: 20px;
        padding: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 14px;
        padding: 1rem 2rem;
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        color: var(--text-gray);
        background: transparent;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover { background: rgba(124, 58, 237, 0.15); }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--purple-1), var(--pink));
        color: white;
        box-shadow: 0 8px 25px rgba(124, 58, 237, 0.4);
    }
    
    /* ===== DATA FRAME ===== */
    .stDataFrame {
        border-radius: 20px;
        overflow: hidden;
    }
    
    .stDataFrame [data-testid="stDataFrameResizable"] {
        background: rgba(10, 10, 35, 0.95);
        border: 1px solid var(--glass-border);
        border-radius: 20px;
    }
    
    /* ===== FILE UPLOADER ===== */
    [data-testid="stFileUploader"] {
        background: rgba(10, 10, 35, 0.6);
        border: 2px dashed rgba(124, 58, 237, 0.5);
        border-radius: 28px;
        padding: 3rem;
        transition: all 0.4s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: var(--purple-1);
        background: rgba(124, 58, 237, 0.08);
        box-shadow: 0 0 50px rgba(124, 58, 237, 0.25);
    }
    
    /* ===== PROGRESS ===== */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--purple-1), var(--cyan), var(--pink));
        background-size: 300% 100%;
        animation: progressRainbow 2s linear infinite;
        border-radius: 10px;
    }
    
    @keyframes progressRainbow {
        0% { background-position: 0% 0%; }
        100% { background-position: 300% 0%; }
    }
    
    /* ===== SELECTBOX ===== */
    .stSelectbox [data-baseweb="select"] {
        background: rgba(10, 10, 35, 0.95);
        border: 1px solid var(--glass-border);
        border-radius: 16px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox [data-baseweb="select"]:hover {
        border-color: rgba(124, 58, 237, 0.5);
        box-shadow: 0 0 25px rgba(124, 58, 237, 0.15);
    }
    
    /* ===== RADIO ===== */
    .stRadio > div { gap: 0.3rem; }
    
    .stRadio [data-testid="stMarkdownContainer"] p {
        font-family: 'Outfit', sans-serif;
        font-size: 1rem;
        padding: 1rem 1.5rem;
        border-radius: 14px;
        transition: all 0.3s ease;
        margin: 3px 0;
        border: 1px solid transparent;
    }
    
    .stRadio [data-testid="stMarkdownContainer"] p:hover {
        background: rgba(124, 58, 237, 0.12);
        border-color: rgba(124, 58, 237, 0.3);
    }
    
    /* ===== EXPANDER ===== */
    .streamlit-expanderHeader {
        background: rgba(10, 10, 35, 0.7);
        border: 1px solid var(--glass-border);
        border-radius: 18px;
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(124, 58, 237, 0.12);
        border-color: rgba(124, 58, 237, 0.3);
    }
    
    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: var(--bg-dark); }
    ::-webkit-scrollbar-thumb { 
        background: linear-gradient(180deg, var(--purple-1), var(--pink));
        border-radius: 8px;
    }
    
    /* ===== CHART CARD ===== */
    .chart-card {
        background: linear-gradient(180deg, rgba(15, 15, 45, 0.9) 0%, rgba(5, 5, 25, 0.95) 100%);
        border: 1px solid var(--glass-border);
        border-radius: 24px;
        padding: 1.5rem;
        margin: 1rem 0;
        transition: all 0.4s ease;
    }
    
    .chart-card:hover {
        border-color: rgba(124, 58, 237, 0.4);
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.2);
    }
    
    /* ===== VIZ PANEL ===== */
    .viz-panel {
        background: linear-gradient(180deg, rgba(10, 10, 35, 0.9) 0%, rgba(5, 5, 25, 0.95) 100%);
        border: 1px solid var(--glass-border);
        border-radius: 20px;
        padding: 1.5rem;
        animation: vizEnter 0.5s ease-out;
    }
    
    @keyframes vizEnter {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .viz-panel h4 {
        font-family: 'Outfit', sans-serif;
        color: white;
        margin: 0 0 1rem 0;
        font-size: 1.1rem;
    }
    
    /* ===== DOWNLOAD BUTTONS ===== */
    .download-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1rem;
        margin-top: 1.5rem;
    }
    
    .download-btn {
        background: rgba(15, 15, 45, 0.9);
        border: 1px solid var(--glass-border);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.4s ease;
    }
    
    .download-btn:hover {
        background: rgba(124, 58, 237, 0.15);
        border-color: var(--purple-1);
        transform: translateY(-5px);
    }
    
    .download-emoji { font-size: 2.5rem; display: block; margin-bottom: 0.75rem; }
    .download-title { font-family: 'Outfit', sans-serif; font-weight: 700; color: white; font-size: 1.1rem; }
    .download-desc { font-size: 0.85rem; color: var(--text-muted); margin-top: 0.25rem; }
</style>

<!-- Background Effects -->
<div class="gradient-bg"></div>
<div class="mesh"></div>
<div class="aurora"></div>
<div class="grid-lines"></div>
<div class="blobs">
    <div class="blob"></div>
    <div class="blob"></div>
    <div class="blob"></div>
</div>
<div class="particles">
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
    <div class="particle"></div>
</div>
""", unsafe_allow_html=True)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def show_success(message):
    st.markdown(f"""
    <div class="success-box">
        <span class="success-emoji">✅</span>
        <span class="success-text">{message}</span>
    </div>
    """, unsafe_allow_html=True)


def show_warning_upload():
    st.markdown("""
    <div class="warning-box">
        <span class="warning-emoji">📂</span>
        <h3 class="warning-title">No Data Loaded Yet!</h3>
        <p class="warning-text">Please upload your data first to unlock this feature</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("📤 Go to Upload Page", use_container_width=True):
        st.session_state.nav_page = "upload"
        st.rerun()


def show_error(title, message, details=None):
    st.markdown(f"""
    <div class="error-box">
        <span class="error-emoji">❌</span>
        <h3 class="error-title">{title}</h3>
        <p class="error-text">{message}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if details:
        with st.expander("🔍 Error Details"):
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
        <div class="sidebar-brand">
            <span class="brand-emoji">🧠</span>
            <h1 class="brand-title">AI Data Analyst</h1>
            <p class="brand-subtitle">Pro Edition v7 ✨</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<p class="nav-label">🎯 Navigation</p>', unsafe_allow_html=True)
        
        pages = {
            "🏠  Dashboard": "home",
            "📤  Upload Data": "upload",
            "🔍  Data Profile": "profile",
            "📊  Analytics": "analysis",
            "📈  Visualize": "viz",
            "🤖  AI Insights": "ai"
        }
        
        if st.session_state.nav_page:
            target = st.session_state.nav_page
            st.session_state.nav_page = None
            for label, val in pages.items():
                if val == target:
                    return val
        
        page = st.radio("Menu", list(pages.keys()), label_visibility="collapsed")
        
        st.markdown("---")
        st.markdown('<p class="nav-label">⚡ System Status</p>', unsafe_allow_html=True)
        
        groq_key = os.getenv("GROQ_API_KEY", "")
        if groq_key.startswith("gsk_"):
            st.markdown("""
            <div class="status-pill">
                <div class="status-dot on"></div>
                <span class="status-text">🟢 Groq AI Connected</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-pill">
                <div class="status-dot off"></div>
                <span class="status-text">🔴 API Key Required</span>
            </div>
            """, unsafe_allow_html=True)
        
        if st.session_state.df is not None:
            r, c = st.session_state.df.shape
            st.markdown(f"""
            <div class="status-pill">
                <div class="status-dot on"></div>
                <span class="status-text">📊 Data: {r:,} × {c}</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-pill">
                <div class="status-dot off"></div>
                <span class="status-text">📭 No Data Loaded</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; padding: 1.25rem 0; opacity: 0.7;">
            <p style="font-size: 0.65rem; color: var(--text-muted); margin: 0;">⚡ Powered by Groq LLM</p>
            <p style="font-size: 0.55rem; color: var(--text-muted); margin: 0.3rem 0 0 0;">v7.0 Fixed Edition 🚀</p>
        </div>
        """, unsafe_allow_html=True)
        
        return pages[page]


# ============================================================================
# 🏠 HOME PAGE
# ============================================================================
def page_home():
    st.markdown("""
    <div class="hero-container">
        <span class="hero-emoji">🧠</span>
        <h1 class="hero-title">AI Data Analyst Pro</h1>
        <p class="hero-subtitle">
            Transform your raw data into powerful insights with our multi-agent AI system ✨
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-header"><h3>🤖 AI Agent Squad</h3></div>', unsafe_allow_html=True)
    
    cols = st.columns(4)
    agents = [
        ("🔧", "Data Engineer", "Cleans & validates data", "rgba(124, 58, 237, 0.3)", "#7c3aed"),
        ("📊", "Data Analyst", "Statistical insights", "rgba(16, 185, 129, 0.3)", "#10b981"),
        ("📈", "Visualizer", "Beautiful charts", "rgba(244, 63, 94, 0.3)", "#f43f5e"),
        ("📝", "Report Writer", "AI-powered summaries", "rgba(245, 158, 11, 0.3)", "#f59e0b")
    ]
    
    for col, (emoji, name, role, glow, border) in zip(cols, agents):
        with col:
            st.markdown(f"""
            <div class="agent-card" style="--agent-glow: {glow}; --agent-border: {border}">
                <span class="agent-emoji">{emoji}</span>
                <h4 class="agent-name">{name}</h4>
                <p class="agent-role">{role}</p>
                <div class="agent-status">Online</div>
            </div>
            """, unsafe_allow_html=True)
    
    if st.session_state.df is not None:
        st.markdown('<div class="section-header"><h3>📊 Data Overview</h3></div>', unsafe_allow_html=True)
        
        df = st.session_state.df
        cols = st.columns(5)
        stats = [
            ("📊", df.shape[0], "Rows", "#7c3aed"),
            ("📋", df.shape[1], "Columns", "#06b6d4"),
            ("🔢", len(df.select_dtypes(include=['number']).columns), "Numeric", "#10b981"),
            ("📝", len(df.select_dtypes(exclude=['number']).columns), "Text", "#f43f5e"),
            ("❓", int(df.isnull().sum().sum()), "Missing", "#f59e0b")
        ]
        
        for col, (emoji, val, label, color) in zip(cols, stats):
            with col:
                st.markdown(f"""
                <div class="stat-card" style="--stat-accent: {color}">
                    <span class="stat-emoji">{emoji}</span>
                    <p class="stat-value">{val:,}</p>
                    <p class="stat-label">{label}</p>
                </div>
                """, unsafe_allow_html=True)


# ============================================================================
# 📤 UPLOAD PAGE
# ============================================================================
def page_upload():
    st.markdown("""
    <div class="hero-container">
        <span class="hero-emoji">📤</span>
        <h1 class="hero-title">Upload Your Data</h1>
        <p class="hero-subtitle">Drop your CSV or Excel file to get started with AI-powered analysis ✨</p>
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
        <div class="glass-card">
            <h4 style="font-family: 'Outfit', sans-serif; color: white; margin: 0 0 1.25rem 0; font-size: 1.2rem;">📌 Supported Formats</h4>
            <ul style="color: var(--text-gray); padding-left: 1.5rem; margin: 0; font-size: 1rem; line-height: 2;">
                <li>📄 CSV (.csv)</li>
                <li>📊 Excel (.xlsx, .xls)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("🎯 Load Sample Data", use_container_width=True):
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
    <div class="hero-container">
        <span class="hero-emoji">🔍</span>
        <h1 class="hero-title">Data Profile</h1>
        <p class="hero-subtitle">Comprehensive overview of your dataset structure & statistics 📊</p>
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
        ("📊", df.shape[0], "Rows", "#7c3aed"),
        ("📋", df.shape[1], "Columns", "#06b6d4"),
        ("🔢", len(num_cols), "Numeric", "#10b981"),
        ("📝", len(cat_cols), "Text", "#f43f5e"),
        ("❓", missing_count, "Missing", "#f59e0b")
    ]
    
    for col, (emoji, val, label, color) in zip(cols, stats):
        with col:
            st.markdown(f"""
            <div class="stat-card" style="--stat-accent: {color}">
                <span class="stat-emoji">{emoji}</span>
                <p class="stat-value">{val:,}</p>
                <p class="stat-label">{label}</p>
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
    <div class="hero-container">
        <span class="hero-emoji">📊</span>
        <h1 class="hero-title">Analytics Hub</h1>
        <p class="hero-subtitle">Discover patterns, correlations, and insights in your data 🔍</p>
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
                cat_summary.append({
                    'Column': col,
                    'Unique Values': df[col].nunique(),
                    'Most Common': df[col].mode().iloc[0] if len(df[col].mode()) > 0 else 'N/A',
                    'Most Common Count': df[col].value_counts().iloc[0] if len(df[col].value_counts()) > 0 else 0,
                    'Missing': df[col].isnull().sum()
                })
            st.dataframe(pd.DataFrame(cat_summary), use_container_width=True)
        else:
            st.info("No categorical columns.")


# ============================================================================
# 📈 VISUALIZATION PAGE - REDESIGNED
# ============================================================================
def page_viz():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-container">
        <span class="hero-emoji">📈</span>
        <h1 class="hero-title">Visualization Studio</h1>
        <p class="hero-subtitle">Create stunning interactive charts and dashboards ✨</p>
    </div>
    """, unsafe_allow_html=True)
    
    df = st.session_state.df_cleaned if st.session_state.df_cleaned is not None else st.session_state.df
    
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    cat_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    all_cols = df.columns.tolist()
    
    # Sidebar-like controls in column
    col_ctrl, col_chart = st.columns([1, 3])
    
    with col_ctrl:
        st.markdown("""
        <div class="viz-panel">
            <h4>🎨 Chart Builder</h4>
        </div>
        """, unsafe_allow_html=True)
        
        chart_type = st.selectbox(
            "📊 Chart Type",
            ["Histogram", "Scatter Plot", "Line Chart", "Bar Chart", "Pie Chart", "Box Plot", "Heatmap", "Violin Plot"],
            key="viz_chart_type"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Dynamic controls based on chart type
        if chart_type == "Histogram":
            if num_cols:
                x_col = st.selectbox("Column", num_cols, key="hist_col")
                bins = st.slider("Bins", 10, 100, 30, key="hist_bins")
                color_scheme = st.selectbox("Color", ["Purple", "Cyan", "Pink", "Green"], key="hist_color")
            else:
                st.warning("No numeric columns")
                x_col, bins, color_scheme = None, 30, "Purple"
        
        elif chart_type == "Scatter Plot":
            if len(num_cols) >= 2:
                x_col = st.selectbox("X Axis", num_cols, key="scatter_x")
                y_col = st.selectbox("Y Axis", num_cols, index=min(1, len(num_cols)-1), key="scatter_y")
                color_by = st.selectbox("Color by", ["None"] + cat_cols, key="scatter_color")
                show_trend = st.checkbox("Show Trendline", True, key="scatter_trend")
            else:
                st.warning("Need 2+ numeric columns")
                x_col, y_col, color_by, show_trend = None, None, "None", False
        
        elif chart_type == "Line Chart":
            if num_cols:
                x_col = st.selectbox("X Axis", all_cols, key="line_x")
                y_col = st.selectbox("Y Axis", num_cols, key="line_y")
            else:
                st.warning("No numeric columns")
                x_col, y_col = None, None
        
        elif chart_type == "Bar Chart":
            if cat_cols:
                x_col = st.selectbox("Category", cat_cols, key="bar_col")
                top_n = st.slider("Top N", 5, 20, 10, key="bar_top")
                if num_cols:
                    agg_col = st.selectbox("Aggregate", ["Count"] + num_cols, key="bar_agg")
                else:
                    agg_col = "Count"
            else:
                st.warning("No categorical columns")
                x_col, top_n, agg_col = None, 10, "Count"
        
        elif chart_type == "Pie Chart":
            if cat_cols:
                x_col = st.selectbox("Category", cat_cols, key="pie_col")
                top_n = st.slider("Show Top N", 3, 12, 6, key="pie_top")
            else:
                st.warning("No categorical columns")
                x_col, top_n = None, 6
        
        elif chart_type == "Box Plot":
            if num_cols:
                y_col = st.selectbox("Value", num_cols, key="box_val")
                group_by = st.selectbox("Group by", ["None"] + cat_cols, key="box_grp")
            else:
                st.warning("No numeric columns")
                y_col, group_by = None, "None"
        
        elif chart_type == "Heatmap":
            if len(num_cols) >= 2:
                selected_cols = st.multiselect("Select columns", num_cols, default=num_cols[:5], key="heat_cols")
            else:
                st.warning("Need 2+ numeric columns")
                selected_cols = []
        
        elif chart_type == "Violin Plot":
            if num_cols:
                y_col = st.selectbox("Value", num_cols, key="violin_val")
                group_by = st.selectbox("Group by", ["None"] + cat_cols, key="violin_grp")
            else:
                st.warning("No numeric columns")
                y_col, group_by = None, "None"
    
    with col_chart:
        layout = get_chart_layout()
        layout['height'] = 500
        
        color_map = {"Purple": "#7c3aed", "Cyan": "#06b6d4", "Pink": "#ec4899", "Green": "#10b981"}
        
        try:
            if chart_type == "Histogram" and num_cols and x_col:
                fig = px.histogram(
                    df, x=x_col, nbins=bins,
                    color_discrete_sequence=[color_map.get(color_scheme, "#7c3aed")],
                    title=f"📊 Distribution of {x_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Scatter Plot" and len(num_cols) >= 2 and x_col and y_col:
                fig = px.scatter(
                    df, x=x_col, y=y_col,
                    color=None if color_by == "None" else color_by,
                    trendline="ols" if show_trend else None,
                    title=f"📈 {y_col} vs {x_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Line Chart" and num_cols and x_col and y_col:
                df_sorted = df.sort_values(x_col)
                fig = px.line(
                    df_sorted, x=x_col, y=y_col,
                    color_discrete_sequence=['#7c3aed'],
                    title=f"📉 {y_col} over {x_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Bar Chart" and cat_cols and x_col:
                if agg_col == "Count":
                    vc = df[x_col].value_counts().head(top_n)
                    fig = px.bar(
                        x=vc.index, y=vc.values,
                        color=vc.values, color_continuous_scale='Viridis',
                        title=f"📊 Count of {x_col}"
                    )
                else:
                    agg_df = df.groupby(x_col)[agg_col].mean().sort_values(ascending=False).head(top_n)
                    fig = px.bar(
                        x=agg_df.index, y=agg_df.values,
                        color=agg_df.values, color_continuous_scale='Viridis',
                        title=f"📊 Average {agg_col} by {x_col}"
                    )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Pie Chart" and cat_cols and x_col:
                vc = df[x_col].value_counts().head(top_n)
                fig = px.pie(
                    values=vc.values, names=vc.index,
                    color_discrete_sequence=px.colors.qualitative.Set3,
                    title=f"🥧 Distribution of {x_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Box Plot" and num_cols and y_col:
                fig = px.box(
                    df, y=y_col,
                    x=None if group_by == "None" else group_by,
                    color=None if group_by == "None" else group_by,
                    title=f"📦 Box Plot of {y_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Heatmap" and selected_cols and len(selected_cols) >= 2:
                corr = df[selected_cols].corr()
                fig = px.imshow(
                    corr, text_auto='.2f',
                    color_continuous_scale='RdBu_r',
                    title="🔥 Correlation Heatmap"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Violin Plot" and num_cols and y_col:
                fig = px.violin(
                    df, y=y_col,
                    x=None if group_by == "None" else group_by,
                    color=None if group_by == "None" else group_by,
                    box=True, points="outliers",
                    title=f"🎻 Violin Plot of {y_col}"
                )
                fig.update_layout(**layout)
                st.plotly_chart(fig, use_container_width=True)
            
            else:
                st.info("👆 Configure the chart options on the left to generate a visualization.")
        
        except Exception as e:
            show_error("Chart Error", str(e), traceback.format_exc())
    
    # Auto-generate section
    st.markdown("---")
    st.markdown('<div class="section-header"><h3>✨ Auto-Generate Charts</h3></div>', unsafe_allow_html=True)
    
    if st.button("🚀 Generate All Charts Automatically", use_container_width=True):
        try:
            with st.spinner("Generating charts..."):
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


# ============================================================================
# 🤖 AI INSIGHTS PAGE - FIXED WITH PDF/JSON DOWNLOAD
# ============================================================================
def page_ai():
    if st.session_state.df is None:
        show_warning_upload()
        return
    
    st.markdown("""
    <div class="hero-container">
        <span class="hero-emoji">🤖</span>
        <h1 class="hero-title">AI Insights Engine</h1>
        <p class="hero-subtitle">Multi-agent AI analysis powered by Groq LLM ⚡</p>
    </div>
    """, unsafe_allow_html=True)
    
    groq_key = os.getenv("GROQ_API_KEY", "")
    
    if not groq_key.startswith("gsk_"):
        st.markdown("""
        <div class="warning-box">
            <span class="warning-emoji">🔑</span>
            <h3 class="warning-title">Groq API Key Required</h3>
            <p class="warning-text">Get your free API key to unlock AI-powered analysis</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <h4 style="font-family: 'Outfit', sans-serif; color: white; margin: 0 0 1rem;">🚀 Get Free Groq API Key</h4>
            <ol style="color: var(--text-gray); text-align: left; padding-left: 2rem; line-height: 2; font-size: 1rem;">
                <li>Visit <a href="https://console.groq.com" target="_blank" style="color: var(--purple-2);">console.groq.com</a></li>
                <li>Sign up (it's free!)</li>
                <li>Generate API key</li>
                <li>Add to .env: <code style="background: rgba(124,58,237,0.2); padding: 2px 8px; border-radius: 6px;">GROQ_API_KEY=gsk_...</code></li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Agent cards
    st.markdown('<div class="section-header"><h3>🤖 AI Agent Squad</h3></div>', unsafe_allow_html=True)
    
    cols = st.columns(4)
    agents = [
        ("🔧", "Data Engineer", "rgba(124, 58, 237, 0.3)", "#7c3aed"),
        ("📊", "Data Analyst", "rgba(16, 185, 129, 0.3)", "#10b981"),
        ("📈", "Visualizer", "rgba(244, 63, 94, 0.3)", "#f43f5e"),
        ("📝", "Report Writer", "rgba(245, 158, 11, 0.3)", "#f59e0b")
    ]
    
    for col, (emoji, name, glow, border) in zip(cols, agents):
        with col:
            st.markdown(f"""
            <div class="agent-card" style="--agent-glow: {glow}; --agent-border: {border}; padding: 2rem 1.5rem;">
                <span class="agent-emoji" style="font-size: 3rem;">{emoji}</span>
                <h4 class="agent-name" style="font-size: 1.1rem;">{name}</h4>
                <div class="agent-status">Online</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Run Analysis Button
    if st.button("🚀 Run Full AI Analysis", type="primary", use_container_width=True):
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
            
            progress = st.progress(0, "🚀 Initializing AI agents...")
            
            file_path = processor.file_path if processor and processor.file_path else "data"
            crew = DataAnalysisCrew(file_path)
            
            steps = [
                ("🔧 Running Data Engineer...", 20),
                ("📊 Running Data Analyst...", 45),
                ("📈 Running Visualizer...", 70),
                ("📝 Generating Report...", 90),
                ("✨ Finalizing...", 100)
            ]
            
            for text, pct in steps:
                progress.progress(pct, text)
                time.sleep(0.4)
            
            results = crew.run_full_analysis(profile)
            progress.progress(100, "✅ Analysis Complete!")
            
            st.session_state.analysis_results = results
            time.sleep(0.3)
            show_success("🎉 AI Analysis Complete! See results below")
            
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
    if st.session_state.analysis_results:
        st.markdown("---")
        st.markdown('<div class="section-header"><h3>📋 Analysis Results</h3></div>', unsafe_allow_html=True)
        
        results = st.session_state.analysis_results
        
        tabs = st.tabs(["📊 Analysis", "📝 Report", "💻 Viz Code", "📥 Download"])
        
        with tabs[0]:
            st.markdown("### 📊 AI Analysis")
            analysis_text = results.get("analysis", "No analysis results available.")
            st.markdown(analysis_text)
        
        with tabs[1]:
            st.markdown("### 📝 AI Report")
            report_text = results.get("report", "No report generated.")
            st.markdown(report_text)
        
        with tabs[2]:
            st.markdown("### 💻 Visualization Code")
            viz_code = results.get("visualization", "# No visualization code generated")
            st.code(viz_code, language="python")
        
        with tabs[3]:
            st.markdown("### 📥 Download Reports")
            
            report_text = results.get("report", "No report generated.")
            
            df = st.session_state.df
            df_info = {
                "rows": int(df.shape[0]),
                "columns": int(df.shape[1]),
                "column_names": df.columns.tolist(),
                "dtypes": df.dtypes.astype(str).to_dict()
            }
            
            c1, c2 = st.columns(2)
            
            with c1:
                st.markdown("""
                <div class="download-btn">
                    <span class="download-emoji">📄</span>
                    <p class="download-title">PDF Report</p>
                    <p class="download-desc">Formatted text report</p>
                </div>
                """, unsafe_allow_html=True)
                
                pdf_content = generate_pdf_content(report_text)
                st.download_button(
                    "⬇️ Download PDF Report",
                    pdf_content,
                    f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    "text/plain",
                    use_container_width=True
                )
            
            with c2:
                st.markdown("""
                <div class="download-btn">
                    <span class="download-emoji">📋</span>
                    <p class="download-title">JSON Export</p>
                    <p class="download-desc">Machine-readable format</p>
                </div>
                """, unsafe_allow_html=True)
                
                json_content = generate_json_report(results, df_info)
                st.download_button(
                    "⬇️ Download JSON Report",
                    json_content,
                    f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    "application/json",
                    use_container_width=True
                )
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Markdown download
            st.download_button(
                "📝 Download Markdown Report",
                report_text,
                f"ai_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                "text/markdown",
                use_container_width=True
            )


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
