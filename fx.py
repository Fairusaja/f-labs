import streamlit as st
import streamlit.components.v1 as components

def pasang_tema_glassmorphism():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            scroll-behavior: smooth !important;
        }

        .stApp {
            background: radial-gradient(circle at 15% 15%, #1e1b4b 0%, #0f172a 45%, #020617 100%);
            background-attachment: fixed;
            color: #f8fafc;
            overflow-x: hidden;
        }

        .stApp::before {
            content: "";
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            background-image: 
                linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
                linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px);
            background-size: 36px 36px;
            pointer-events: none;
            z-index: 0;
        }

        #MainMenu, footer, header {visibility: hidden;}
        .block-container {
            padding-top: 1.3rem !important;
            padding-bottom: 5rem !important;
            max-width: 1220px !important;
            z-index: 1;
        }

        @keyframes fadeSlideUp {
            0% { opacity: 0; transform: translateY(26px) scale(0.98); filter: blur(4px); }
            100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
        }

        @keyframes floatSlow {
            0%, 100% { transform: translateY(0px) rotate(0deg); }
            50% { transform: translateY(-10px) rotate(2deg); }
        }

        @keyframes pulseGlow {
            0%, 100% { box-shadow: 0 0 24px rgba(56, 189, 248, 0.2); }
            50% { box-shadow: 0 0 42px rgba(168, 85, 247, 0.42); }
        }

        .hero-card {
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.72), rgba(15, 23, 42, 0.88));
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 28px;
            padding: 2.2rem 2rem;
            margin-bottom: 1.5rem;
            position: relative;
            overflow: hidden;
            animation: fadeSlideUp 0.7s cubic-bezier(0.16, 1, 0.3, 1) forwards, pulseGlow 6s infinite ease-in-out;
        }

        .hero-orb-1 {
            position: absolute; top: -40px; right: -40px; width: 200px; height: 200px;
            background: radial-gradient(circle, #facc15 0%, rgba(250, 204, 21, 0) 70%);
            opacity: 0.4; border-radius: 50%; animation: floatSlow 5s infinite ease-in-out; pointer-events: none;
        }

        .hero-orb-2 {
            position: absolute; bottom: -55px; right: 160px; width: 240px; height: 240px;
            background: radial-gradient(circle, #38bdf8 0%, rgba(56, 189, 248, 0) 70%);
            opacity: 0.32; border-radius: 50%; animation: floatSlow 7s infinite ease-in-out reverse; pointer-events: none;
        }

        .hero-badge {
            display: inline-block;
            background: rgba(56, 189, 248, 0.16);
            border: 1px solid rgba(56, 189, 248, 0.42);
            color: #7dd3fc;
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.6px;
            margin-bottom: 0.8rem;
        }

        .hero-title {
            font-size: clamp(2.3rem, 5vw, 3.7rem);
            font-weight: 800;
            line-height: 1.05;
            letter-spacing: -1px;
            background: linear-gradient(to right, #ffffff, #e2e8f0, #38bdf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0 0 0.6rem 0;
        }

        .hero-sub {
            color: #94a3b8;
            font-size: 1.02rem;
            max-width: 720px;
            line-height: 1.6;
            margin-bottom: 0.8rem;
        }

        .hero-highlight { color: #facc15; font-weight: 700; }

        .glass-panel {
            background: rgba(30, 41, 59, 0.55);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 22px;
            padding: 1.35rem;
            margin-bottom: 0.85rem;
            transition: all 0.32s cubic-bezier(0.22, 1, 0.36, 1);
            animation: fadeSlideUp 0.6s ease-out both;
        }

        .glass-panel:hover {
            transform: translateY(-5px) scale(1.01);
            border-color: rgba(56, 189, 248, 0.5);
            background: rgba(30, 41, 59, 0.78);
            box-shadow: 0 18px 36px -10px rgba(0, 0, 0, 0.65), 0 0 22px rgba(56, 189, 248, 0.18);
        }

        .cat-tag {
            font-size: 0.7rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            padding: 3px 10px;
            border-radius: 8px;
            display: inline-block;
            margin-bottom: 0.45rem;
        }

        div.stButton > button {
            width: 100%;
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(56, 189, 248, 0.35) !important;
            border-radius: 14px !important;
            padding: 0.72rem 1rem !important;
            font-weight: 700 !important;
            font-size: 0.9rem !important;
            transition: all 0.24s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
            box-shadow: 0 6px 14px rgba(0, 0, 0, 0.25) !important;
        }

        div.stButton > button:hover {
            transform: translateY(-2px) scale(1.015) !important;
            background: linear-gradient(135deg, #0284c7 0%, #4f46e5 100%) !important;
            border-color: #7dd3fc !important;
            box-shadow: 0 10px 22px rgba(56, 189, 248, 0.35) !important;
            color: #ffffff !important;
        }

        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #facc15 0%, #f59e0b 100%) !important;
            color: #090d16 !important;
            border: none !important;
            font-weight: 800 !important;
            box-shadow: 0 8px 20px rgba(250, 204, 21, 0.3) !important;
        }

        div.stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #fde047 0%, #fbbf24 100%) !important;
            box-shadow: 0 12px 26px rgba(250, 204, 21, 0.48) !important;
            color: #000000 !important;
        }

        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] > div {
            background-color: rgba(15, 23, 42, 0.85) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(148, 163, 184, 0.28) !important;
            border-radius: 14px !important;
        }

        .result-box {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.16), rgba(6, 182, 212, 0.16));
            border: 1px solid rgba(52, 211, 153, 0.48);
            border-radius: 18px;
            padding: 1.3rem;
            margin-top: 1rem;
            animation: fadeSlideUp 0.38s ease-out;
        }

        .result-value {
            font-family: 'JetBrains Mono', monospace;
            font-size: 1.75rem;
            font-weight: 700;
            color: #34d399;
            margin: 0.25rem 0;
            word-break: break-word;
        }

        .stat-pill {
            background: rgba(15, 23, 42, 0.82);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(250, 204, 21, 0.35);
            border-radius: 14px;
            padding: 0.7rem 1.15rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.8rem;
        }
    </style>
    """, unsafe_allow_html=True)

def pasang_efek_suara_dan_scroll(musik_on: bool):
    musik_flag = "true" if musik_on else "false"
    components.html(f"""
    <script>
    const parentWin = window.parent;
    const parentDoc = parentWin.document;

    if (!parentWin.flabsAudioCtx) {{
        const AudioContext = parentWin.AudioContext || parentWin.webkitAudioContext;
        parentWin.flabsAudioCtx = new AudioContext();
    }}
    const ctx = parentWin.flabsAudioCtx;

    function mainkanEfekKlik() {{
        if (ctx.state === 'suspended') ctx.resume();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(560, ctx.currentTime);
        osc.frequency.exponentialRampToValueAtTime(940, ctx.currentTime + 0.08);
        gain.gain.setValueAtTime(0.11, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.09);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.09);
    }}

    if (!parentWin.klikListenerTerpasang) {{
        parentDoc.addEventListener('click', function(e) {{
            if (e.target.closest('button')) mainkanEfekKlik();
        }});
        parentWin.klikListenerTerpasang = true;
    }}

    const musikAktif = {musik_flag};
    if (musikAktif) {{
        if (!parentWin.bgInterval) {{
            const nada = [261.63, 329.63, 392.00, 493.88, 392.00, 329.63];
            let idx = 0;
            parentWin.bgInterval = setInterval(() => {{
                if (ctx.state === 'suspended') return;
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'triangle';
                osc.frequency.setValueAtTime(nada[idx % nada.length], ctx.currentTime);
                gain.gain.setValueAtTime(0.001, ctx.currentTime);
                gain.gain.linearRampToValueAtTime(0.022, ctx.currentTime + 0.4);
                gain.gain.exponentialRampToValueAtTime(0.0008, ctx.currentTime + 2.2);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start();
                osc.stop(ctx.currentTime + 2.3);
                idx++;
            }}, 2400);
        }}
    }} else {{
        if (parentWin.bgInterval) {{
            clearInterval(parentWin.bgInterval);
            parentWin.bgInterval = null;
        }}
    }}
    </script>
    """, height=0, width=0)
