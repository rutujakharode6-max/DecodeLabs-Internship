# -*- coding: utf-8 -*-
"""
Password Generator – Browser Edition
Pure Python · No pip installs needed
Run:  python password_generator_web.py
Then open:  http://localhost:8080
"""

import random
import string
import json
import webbrowser
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from socketserver import ThreadingMixIn

class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    """Handle each request in a separate thread."""
    allow_reuse_address = True
    daemon_threads = True

PORT = 8080

# ── Password generation logic ─────────────────────────────────────────────────
def generate_password(length: int, use_upper: bool, use_lower: bool,
                      use_digits: bool, use_symbols: bool) -> str | None:
    pool, guaranteed = "", []
    if use_upper:   pool += string.ascii_uppercase; guaranteed.append(random.choice(string.ascii_uppercase))
    if use_lower:   pool += string.ascii_lowercase; guaranteed.append(random.choice(string.ascii_lowercase))
    if use_digits:  pool += string.digits;          guaranteed.append(random.choice(string.digits))
    if use_symbols: pool += string.punctuation;     guaranteed.append(random.choice(string.punctuation))
    if not pool:
        return None
    rest = [random.choice(pool) for _ in range(length - len(guaranteed))]
    combined = guaranteed + rest
    random.shuffle(combined)
    return "".join(combined)

# ── Embedded HTML page ────────────────────────────────────────────────────────
HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>PASS GEN v2.0 – Secure Password Generator</title>
<meta name="description" content="A secure, fast, and customizable password generator running locally in your browser."/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;700&family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet"/>
<style>
/* ── Reset & Tokens ─────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --bg:        #09090f;
  --surface:   #0f0f1a;
  --card:      #141425;
  --border:    #1e1e3a;
  --border-hi: #2e2e5a;
  --cyan:      #00e5ff;
  --cyan-dim:  #0099bb;
  --magenta:   #d946ef;
  --green:     #22c55e;
  --yellow:    #facc15;
  --red:       #f87171;
  --white:     #e2e8f0;
  --dim:       #475569;
  --font-mono: 'JetBrains Mono', monospace;
  --font-ui:   'Outfit', sans-serif;
  --radius:    12px;
  --glow-c:    0 0 24px #00e5ff33;
  --glow-m:    0 0 24px #d946ef33;
  --glow-g:    0 0 24px #22c55e44;
}
html { scroll-behavior: smooth; }
body {
  background: var(--bg);
  color: var(--white);
  font-family: var(--font-ui);
  min-height: 100vh;
  overflow-x: hidden;
}

/* ── Animated grid background ───────────────────────────── */
body::before {
  content: '';
  position: fixed; inset: 0; z-index: 0;
  background-image:
    linear-gradient(rgba(0,229,255,.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0,229,255,.03) 1px, transparent 1px);
  background-size: 40px 40px;
  pointer-events: none;
}

/* ── Glowing orbs ───────────────────────────────────────── */
.orb {
  position: fixed; border-radius: 50%;
  filter: blur(120px); opacity: .18; pointer-events: none; z-index: 0;
  animation: drift 14s ease-in-out infinite alternate;
}
.orb1 { width: 500px; height: 500px; background: #00e5ff; top: -120px; left: -120px; }
.orb2 { width: 400px; height: 400px; background: #d946ef; bottom: -100px; right: -100px; animation-delay: -7s; }
.orb3 { width: 300px; height: 300px; background: #22c55e; top: 40%; left: 60%; animation-delay: -4s; }
@keyframes drift { from { transform: translate(0,0) scale(1); } to { transform: translate(40px,30px) scale(1.08); } }

/* ── Layout ─────────────────────────────────────────────── */
.container {
  position: relative; z-index: 1;
  max-width: 860px; margin: 0 auto; padding: 40px 20px 80px;
}

/* ── Header / ASCII Banner ──────────────────────────────── */
.banner {
  text-align: center; margin-bottom: 48px;
}
.ascii-art {
  font-family: var(--font-mono);
  font-size: clamp(7px, 1.6vw, 13px);
  line-height: 1.2;
  white-space: pre;
  background: linear-gradient(135deg, var(--cyan), var(--magenta));
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  background-clip: text;
  display: inline-block;
  animation: fadeSlideDown .8s ease both;
  filter: drop-shadow(0 0 18px #00e5ff66);
}
.tagline {
  margin-top: 14px;
  font-family: var(--font-mono);
  font-size: .8rem;
  color: var(--dim);
  letter-spacing: .18em;
  animation: fadeSlideDown .8s .15s ease both;
}
.version-pill {
  display: inline-block; margin-top: 16px;
  padding: 4px 16px; border-radius: 999px;
  border: 1px solid var(--border-hi);
  background: #ffffff08;
  font-size: .7rem; font-family: var(--font-mono);
  color: var(--cyan); letter-spacing: .12em;
  animation: fadeSlideDown .8s .25s ease both;
}

/* ── Status bar ─────────────────────────────────────────── */
#status-bar {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 18px; border-radius: 8px;
  background: #0f0f1a; border: 1px solid var(--border);
  font-family: var(--font-mono); font-size: .78rem;
  margin-bottom: 32px;
  animation: fadeSlideDown .8s .35s ease both;
  min-height: 42px;
}
.status-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.dot-green  { background: var(--green); box-shadow: 0 0 8px var(--green); animation: pulse 2s infinite; }
.dot-yellow { background: var(--yellow); box-shadow: 0 0 8px var(--yellow); }
.dot-red    { background: var(--red); box-shadow: 0 0 8px var(--red); }
@keyframes pulse { 0%,100%{ opacity:1 } 50%{ opacity:.4 } }

/* ── Tab navigation ─────────────────────────────────────── */
.tabs {
  display: flex; gap: 8px; margin-bottom: 28px;
  animation: fadeSlideDown .8s .4s ease both;
}
.tab {
  flex: 1; padding: 12px 8px; border-radius: var(--radius);
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--dim); font-family: var(--font-mono);
  font-size: .8rem; cursor: pointer; text-align: center;
  transition: all .25s ease; user-select: none;
  display: flex; flex-direction: column; align-items: center; gap: 4px;
}
.tab:hover { border-color: var(--border-hi); color: var(--white); background: #1a1a2e; }
.tab.active {
  border-color: var(--cyan); color: var(--cyan);
  background: #00e5ff0d; box-shadow: var(--glow-c);
}
.tab-icon { font-size: 1.2rem; }

/* ── Panel ──────────────────────────────────────────────── */
.panel {
  display: none;
  animation: fadeIn .3s ease;
}
.panel.active { display: block; }
@keyframes fadeIn { from{ opacity:0; transform:translateY(8px) } to{ opacity:1; transform:translateY(0) } }

/* ── Card ───────────────────────────────────────────────── */
.card {
  background: var(--card); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 28px;
  margin-bottom: 20px;
}
.card-title {
  font-family: var(--font-mono); font-size: .7rem;
  letter-spacing: .15em; color: var(--dim);
  text-transform: uppercase; margin-bottom: 20px;
  display: flex; align-items: center; gap: 8px;
}
.card-title::before {
  content: ''; display: block; width: 3px; height: 14px;
  border-radius: 2px; background: var(--cyan);
}

/* ── Form elements ──────────────────────────────────────── */
.field { margin-bottom: 20px; }
.field label {
  display: block; font-size: .78rem; color: var(--dim);
  font-family: var(--font-mono); margin-bottom: 8px;
  letter-spacing: .06em;
}
.field label span { color: var(--cyan); }

/* Slider */
.slider-row { display: flex; align-items: center; gap: 14px; }
.slider-row input[type=range] {
  flex: 1; -webkit-appearance: none; height: 4px;
  background: var(--border); border-radius: 2px; outline: none;
  cursor: pointer;
}
.slider-row input[type=range]::-webkit-slider-thumb {
  -webkit-appearance: none; width: 18px; height: 18px;
  border-radius: 50%; background: var(--cyan);
  box-shadow: 0 0 8px var(--cyan); cursor: pointer;
  transition: transform .15s;
}
.slider-row input[type=range]::-webkit-slider-thumb:hover { transform: scale(1.2); }
.length-display {
  font-family: var(--font-mono); font-size: 1.2rem;
  font-weight: 700; color: var(--cyan); min-width: 36px;
  text-align: center;
}

/* Checkboxes ── character type grid */
.char-grid {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.char-option {
  display: flex; align-items: center; gap: 12px;
  padding: 12px 14px; border-radius: 8px;
  border: 1px solid var(--border);
  background: var(--surface); cursor: pointer;
  transition: all .2s; user-select: none;
}
.char-option:hover { border-color: var(--border-hi); }
.char-option.selected { border-color: var(--cyan); background: #00e5ff0a; }
.char-option input { display: none; }
.char-checkbox {
  width: 22px; height: 22px; border-radius: 6px;
  border: 2px solid var(--border-hi);
  display: flex; align-items: center; justify-content: center;
  font-size: .85rem; flex-shrink: 0; transition: all .2s;
}
.char-option.selected .char-checkbox {
  background: var(--cyan); border-color: var(--cyan); color: #000;
}
.char-option.unselected .char-checkbox { color: var(--red); border-color: var(--red); }
.char-info { flex: 1; }
.char-label { font-size: .82rem; font-weight: 600; color: var(--white); }
.char-example { font-family: var(--font-mono); font-size: .7rem; color: var(--dim); margin-top: 2px; }

/* Batch count */
.count-row { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.count-btn {
  width: 36px; height: 36px; border-radius: 8px;
  border: 1px solid var(--border); background: var(--surface);
  color: var(--white); font-size: 1.1rem; cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  transition: all .2s;
}
.count-btn:hover { border-color: var(--cyan); color: var(--cyan); }
#batch-count-display {
  font-family: var(--font-mono); font-size: 1.1rem;
  font-weight: 700; color: var(--cyan); min-width: 30px; text-align: center;
}

/* ── Generate Button ────────────────────────────────────── */
.btn-generate {
  width: 100%; padding: 15px;
  background: linear-gradient(135deg, #00e5ff22, #d946ef22);
  border: 1px solid var(--cyan);
  border-radius: var(--radius); color: var(--cyan);
  font-family: var(--font-mono); font-size: .95rem; font-weight: 700;
  letter-spacing: .1em; cursor: pointer;
  transition: all .25s ease;
  position: relative; overflow: hidden;
}
.btn-generate::before {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(135deg, #00e5ff44, #d946ef44);
  opacity: 0; transition: opacity .25s;
}
.btn-generate:hover::before { opacity: 1; }
.btn-generate:hover { box-shadow: var(--glow-c); transform: translateY(-1px); }
.btn-generate:active { transform: translateY(0); }
.btn-generate.loading { opacity: .7; pointer-events: none; }

/* ── Result box ─────────────────────────────────────────── */
#result-area { display: none; margin-top: 20px; }
#result-area.visible { display: block; animation: fadeIn .3s ease; }

.result-box {
  background: var(--surface); border: 1px solid var(--green);
  border-radius: var(--radius); overflow: hidden;
  box-shadow: var(--glow-g);
}
.result-header {
  padding: 10px 18px; background: #22c55e12;
  border-bottom: 1px solid var(--border);
  font-family: var(--font-mono); font-size: .7rem;
  color: var(--green); letter-spacing: .1em;
  display: flex; align-items: center; gap: 8px;
}
.result-password {
  padding: 20px 22px;
  font-family: var(--font-mono); font-size: clamp(.85rem, 2.5vw, 1.1rem);
  font-weight: 700; color: var(--white); word-break: break-all;
  letter-spacing: .06em; line-height: 1.6;
  cursor: pointer; transition: color .2s;
  position: relative;
}
.result-password:hover { color: var(--cyan); }
.result-footer {
  padding: 10px 18px; background: #00000022;
  border-top: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  gap: 12px; flex-wrap: wrap;
}
.copy-hint {
  font-family: var(--font-mono); font-size: .7rem;
  color: var(--dim);
}
.copy-btn {
  padding: 6px 14px; border-radius: 6px;
  border: 1px solid var(--border-hi); background: transparent;
  color: var(--white); font-family: var(--font-mono);
  font-size: .72rem; cursor: pointer; transition: all .2s;
}
.copy-btn:hover { border-color: var(--green); color: var(--green); box-shadow: var(--glow-g); }
.copy-btn.copied { border-color: var(--green); color: var(--green); }

/* ── Strength bar ───────────────────────────────────────── */
.strength-section { padding: 14px 18px; border-top: 1px solid var(--border); }
.strength-row { display: flex; align-items: center; gap: 12px; }
.strength-track {
  flex: 1; height: 6px; border-radius: 3px;
  background: var(--border); overflow: hidden;
}
.strength-fill {
  height: 100%; border-radius: 3px;
  transition: width .5s ease, background .5s ease;
}
.strength-label {
  font-family: var(--font-mono); font-size: .7rem;
  font-weight: 700; min-width: 80px; text-align: right;
}

/* ── Batch results list ─────────────────────────────────── */
.batch-list { display: flex; flex-direction: column; gap: 6px; }
.batch-item {
  display: flex; align-items: center; gap: 12px;
  padding: 10px 16px; border-radius: 8px;
  background: var(--surface); border: 1px solid var(--border);
  transition: border-color .2s; cursor: pointer;
}
.batch-item:hover { border-color: var(--cyan); }
.batch-num { font-family: var(--font-mono); color: var(--dim); font-size: .75rem; min-width: 28px; }
.batch-pw { font-family: var(--font-mono); font-size: .82rem; color: var(--white); flex: 1; word-break: break-all; }
.batch-copy { font-size: .75rem; color: var(--dim); flex-shrink: 0; padding: 4px 8px; border-radius: 4px; border: 1px solid var(--border); background: transparent; cursor: pointer; transition: all .2s; }
.batch-copy:hover { border-color: var(--cyan); color: var(--cyan); }

/* ── Toast notification ─────────────────────────────────── */
#toast {
  position: fixed; bottom: 30px; left: 50%; transform: translateX(-50%) translateY(80px);
  padding: 10px 22px; border-radius: 8px;
  background: #0f0f1a; border: 1px solid var(--green);
  color: var(--green); font-family: var(--font-mono); font-size: .8rem;
  box-shadow: 0 4px 24px #00000066; z-index: 999;
  transition: transform .35s cubic-bezier(.34,1.56,.64,1), opacity .35s;
  opacity: 0; white-space: nowrap;
}
#toast.show { transform: translateX(-50%) translateY(0); opacity: 1; }

/* ── Animations ─────────────────────────────────────────── */
@keyframes fadeSlideDown {
  from { opacity: 0; transform: translateY(-16px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* ── Scrollbar ──────────────────────────────────────────── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border-hi); border-radius: 3px; }

/* ── Responsive ─────────────────────────────────────────── */
@media (max-width: 540px) {
  .char-grid { grid-template-columns: 1fr; }
  .tabs { flex-wrap: wrap; }
}

/* ── Pool summary chips ─────────────────────────────────── */
.pool-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px; }
.pool-chip {
  padding: 3px 10px; border-radius: 999px; font-family: var(--font-mono);
  font-size: .68rem; letter-spacing: .06em;
}
.chip-on  { background: #22c55e1a; border: 1px solid var(--green); color: var(--green); }
.chip-off { background: #f871711a; border: 1px solid var(--red);   color: var(--red); }
</style>
</head>
<body>
<div class="orb orb1"></div>
<div class="orb orb2"></div>
<div class="orb orb3"></div>

<div class="container">

  <!-- Banner -->
  <div class="banner">
    <pre class="ascii-art">
 ██████╗  █████╗ ███████╗███████╗     ██████╗ ███████╗███╗   ██╗
 ██╔══██╗██╔══██╗██╔════╝██╔════╝    ██╔════╝ ██╔════╝████╗  ██║
 ██████╔╝███████║███████╗███████╗    ██║  ███╗█████╗  ██╔██╗ ██║
 ██╔═══╝ ██╔══██║╚════██║╚════██║    ██║   ██║██╔══╝  ██║╚██╗██║
 ██║     ██║  ██║███████║███████║    ╚██████╔╝███████╗██║ ╚████║
 ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═════╝ ╚══════╝╚═╝  ╚═══╝</pre>
    <div class="tagline">── Secure &nbsp;•&nbsp; Fast &nbsp;•&nbsp; Customizable ──</div>
    <div class="version-pill">v2.0 &nbsp;·&nbsp; Python Edition &nbsp;·&nbsp; localhost</div>
  </div>

  <!-- Status bar -->
  <div id="status-bar">
    <div class="status-dot dot-green"></div>
    <span id="status-text" style="font-family:var(--font-mono);font-size:.78rem;color:var(--dim)">
      ✓ &nbsp;Security module online &nbsp;·&nbsp; Entropy source: Python random &nbsp;·&nbsp; Server: localhost:8080
    </span>
  </div>

  <!-- Tabs -->
  <div class="tabs">
    <button class="tab active" id="tab-quick"  onclick="switchTab('quick')">
      <span class="tab-icon">⚡</span>Quick Generate
    </button>
    <button class="tab"        id="tab-custom" onclick="switchTab('custom')">
      <span class="tab-icon">⚙</span>Custom Generate
    </button>
    <button class="tab"        id="tab-batch"  onclick="switchTab('batch')">
      <span class="tab-icon">◈</span>Batch Generate
    </button>
  </div>

  <!-- ══ QUICK PANEL ══════════════════════════════════════════════ -->
  <div class="panel active" id="panel-quick">
    <div class="card">
      <div class="card-title">Quick Generate — default secure configuration</div>

      <div class="field">
        <label>Password Length: <span id="quick-len-val">16</span></label>
        <div class="slider-row">
          <input type="range" id="quick-length" min="8" max="128" value="16"
                 oninput="document.getElementById('quick-len-val').textContent=this.value"/>
          <div class="length-display" id="quick-len-big">16</div>
        </div>
      </div>

      <div class="field" style="margin-bottom:0">
        <label>Character pool &nbsp;<span style="color:var(--dim);font-size:.7rem">(all enabled)</span></label>
        <div class="pool-chips">
          <span class="pool-chip chip-on">✓ A-Z uppercase</span>
          <span class="pool-chip chip-on">✓ a-z lowercase</span>
          <span class="pool-chip chip-on">✓ 0-9 digits</span>
          <span class="pool-chip chip-on">✓ !@#$ symbols</span>
        </div>
      </div>
    </div>

    <button class="btn-generate" id="btn-quick" onclick="quickGenerate()">
      ⚡ &nbsp; GENERATE PASSWORD
    </button>

    <div id="result-area" class="visible" style="display:none">
      <div class="result-box" id="quick-result-box">
        <div class="result-header">✓ &nbsp;GENERATED PASSWORD</div>
        <div class="result-password" id="quick-pw" onclick="copyText('quick-pw', 'copy-quick')">
          &nbsp;
        </div>
        <div class="strength-section">
          <div class="strength-row">
            <span style="font-family:var(--font-mono);font-size:.7rem;color:var(--dim);min-width:62px">Strength</span>
            <div class="strength-track"><div class="strength-fill" id="quick-sfill"></div></div>
            <div class="strength-label" id="quick-slabel"></div>
          </div>
        </div>
        <div class="result-footer">
          <span class="copy-hint">ℹ &nbsp;Click password or button to copy</span>
          <button class="copy-btn" id="copy-quick" onclick="copyText('quick-pw', 'copy-quick')">⎘ Copy</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ══ CUSTOM PANEL ═════════════════════════════════════════════ -->
  <div class="panel" id="panel-custom">
    <div class="card">
      <div class="card-title">Custom Generate — fine-grained control</div>

      <div class="field">
        <label>Password Length: <span id="custom-len-val">20</span></label>
        <div class="slider-row">
          <input type="range" id="custom-length" min="8" max="128" value="20"
                 oninput="document.getElementById('custom-len-val').textContent=this.value"/>
          <div class="length-display">20</div>
        </div>
      </div>

      <div class="field" style="margin-bottom:0">
        <label>Character Types</label>
        <div class="char-grid">
          <label class="char-option selected" id="opt-upper" onclick="toggleChar(this, 'upper')">
            <input type="checkbox" checked/>
            <div class="char-checkbox">✓</div>
            <div class="char-info">
              <div class="char-label">Uppercase</div>
              <div class="char-example">A B C … X Y Z</div>
            </div>
          </label>
          <label class="char-option selected" id="opt-lower" onclick="toggleChar(this, 'lower')">
            <input type="checkbox" checked/>
            <div class="char-checkbox">✓</div>
            <div class="char-info">
              <div class="char-label">Lowercase</div>
              <div class="char-example">a b c … x y z</div>
            </div>
          </label>
          <label class="char-option selected" id="opt-digits" onclick="toggleChar(this, 'digits')">
            <input type="checkbox" checked/>
            <div class="char-checkbox">✓</div>
            <div class="char-info">
              <div class="char-label">Digits</div>
              <div class="char-example">0 1 2 … 7 8 9</div>
            </div>
          </label>
          <label class="char-option selected" id="opt-symbols" onclick="toggleChar(this, 'symbols')">
            <input type="checkbox" checked/>
            <div class="char-checkbox">✓</div>
            <div class="char-info">
              <div class="char-label">Symbols</div>
              <div class="char-example">! @ # $ % ^ &amp; *</div>
            </div>
          </label>
        </div>
      </div>
    </div>

    <button class="btn-generate" id="btn-custom" onclick="customGenerate()">
      ⚙ &nbsp; GENERATE PASSWORD
    </button>

    <div id="custom-result-area" style="display:none; margin-top:20px; animation:fadeIn .3s ease">
      <div class="result-box">
        <div class="result-header">✓ &nbsp;GENERATED PASSWORD</div>
        <div class="result-password" id="custom-pw" onclick="copyText('custom-pw','copy-custom')">&nbsp;</div>
        <div class="strength-section">
          <div class="strength-row">
            <span style="font-family:var(--font-mono);font-size:.7rem;color:var(--dim);min-width:62px">Strength</span>
            <div class="strength-track"><div class="strength-fill" id="custom-sfill"></div></div>
            <div class="strength-label" id="custom-slabel"></div>
          </div>
        </div>
        <div class="result-footer">
          <span class="copy-hint">ℹ &nbsp;Click password or button to copy</span>
          <button class="copy-btn" id="copy-custom" onclick="copyText('custom-pw','copy-custom')">⎘ Copy</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ══ BATCH PANEL ══════════════════════════════════════════════ -->
  <div class="panel" id="panel-batch">
    <div class="card">
      <div class="card-title">Batch Generate — multiple passwords at once</div>

      <div class="field">
        <label>Password Length: <span id="batch-len-val">16</span></label>
        <div class="slider-row">
          <input type="range" id="batch-length" min="8" max="128" value="16"
                 oninput="document.getElementById('batch-len-val').textContent=this.value"/>
          <div class="length-display">16</div>
        </div>
      </div>

      <div class="field" style="margin-bottom:0">
        <label>Number of Passwords</label>
        <div class="count-row">
          <button class="count-btn" onclick="adjustCount(-1)">−</button>
          <div id="batch-count-display">5</div>
          <button class="count-btn" onclick="adjustCount(1)">+</button>
          <span style="font-family:var(--font-mono);font-size:.7rem;color:var(--dim)">(max 20)</span>
        </div>
      </div>
    </div>

    <button class="btn-generate" id="btn-batch" onclick="batchGenerate()">
      ◈ &nbsp; GENERATE BATCH
    </button>

    <div id="batch-result-area" style="display:none;margin-top:20px;animation:fadeIn .3s ease">
      <div class="card" style="padding:16px 20px">
        <div class="card-title" id="batch-count-title">Generated Passwords</div>
        <div class="batch-list" id="batch-list"></div>
        <div style="margin-top:14px;text-align:right">
          <button class="copy-btn" onclick="copyAllBatch()" style="padding:8px 18px">⎘ Copy All</button>
        </div>
      </div>
    </div>
  </div>

</div><!-- /container -->

<!-- Toast -->
<div id="toast">✓ &nbsp;Copied to clipboard!</div>

<script>
// ── State ─────────────────────────────────────────────────────────
const charState = { upper: true, lower: true, digits: true, symbols: true };
let batchCount  = 5;
let batchPasswords = [];

// ── Tab switching ─────────────────────────────────────────────────
function switchTab(name) {
  ['quick','custom','batch'].forEach(t => {
    document.getElementById('tab-'+t).classList.toggle('active', t===name);
    document.getElementById('panel-'+t).classList.toggle('active', t===name);
  });
}

// ── Char type toggle ──────────────────────────────────────────────
function toggleChar(el, key) {
  charState[key] = !charState[key];
  const chk = el.querySelector('.char-checkbox');
  if (charState[key]) {
    el.classList.add('selected'); el.classList.remove('unselected');
    chk.textContent = '✓';
  } else {
    el.classList.remove('selected'); el.classList.add('unselected');
    chk.textContent = '✗';
  }
}

// ── Batch count ───────────────────────────────────────────────────
function adjustCount(delta) {
  batchCount = Math.min(20, Math.max(1, batchCount + delta));
  document.getElementById('batch-count-display').textContent = batchCount;
}

// ── Strength calculation (client-side) ────────────────────────────
function calcStrength(pw) {
  let score = 0;
  if (/[a-z]/.test(pw)) score++;
  if (/[A-Z]/.test(pw)) score++;
  if (/[0-9]/.test(pw)) score++;
  if (/[^a-zA-Z0-9]/.test(pw)) score++;
  if (pw.length >= 8)  score++;
  if (pw.length >= 12) score++;
  if (pw.length >= 16) score++;
  if (pw.length >= 20) score++;
  if (score <= 2) return { pct: 25,  label: 'WEAK',        color: '#f87171' };
  if (score <= 4) return { pct: 50,  label: 'FAIR',        color: '#facc15' };
  if (score <= 6) return { pct: 75,  label: 'STRONG',      color: '#22c55e' };
  return              { pct: 100, label: 'VERY STRONG',  color: '#00e5ff' };
}

function applyStrength(pw, fillId, labelId) {
  const s = calcStrength(pw);
  const fill  = document.getElementById(fillId);
  const label = document.getElementById(labelId);
  fill.style.width      = s.pct + '%';
  fill.style.background = s.color;
  label.textContent     = s.label;
  label.style.color     = s.color;
}

// ── API call helper ───────────────────────────────────────────────
async function apiGenerate(params) {
  const qs = new URLSearchParams(params).toString();
  const r  = await fetch('/api/generate?' + qs);
  return r.json();
}

// ── Status message ────────────────────────────────────────────────
function setStatus(msg, type='ok') {
  const colors = { ok: 'var(--green)', warn: 'var(--yellow)', err: 'var(--red)' };
  const icons  = { ok: '✓', warn: '⚠', err: '✗' };
  document.getElementById('status-text').innerHTML =
    `<span style="color:${colors[type]}">${icons[type]}</span> &nbsp;${msg}`;
}

// ── Button loading state ──────────────────────────────────────────
function setLoading(id, on) {
  const b = document.getElementById(id);
  b.classList.toggle('loading', on);
  if (on) { b._orig = b.textContent; b.textContent = '⚙  Processing…'; }
  else      b.textContent = b._orig || b.textContent;
}

// ── Quick Generate ────────────────────────────────────────────────
async function quickGenerate() {
  const len = document.getElementById('quick-length').value;
  setLoading('btn-quick', true);
  setStatus('⚙ Processing…', 'ok');
  try {
    const data = await apiGenerate({ length: len, upper:1, lower:1, digits:1, symbols:1 });
    if (data.error) { setStatus('✗ Error: ' + data.error, 'err'); return; }
    document.getElementById('quick-pw').textContent = data.password;
    document.getElementById('result-area').style.display = 'block';
    applyStrength(data.password, 'quick-sfill', 'quick-slabel');
    setStatus(`✓ Complete! &nbsp;·&nbsp; ${len}-char password generated`, 'ok');
  } catch(e) { setStatus('✗ Server error', 'err'); }
  finally { setLoading('btn-quick', false); }
}

// ── Custom Generate ───────────────────────────────────────────────
async function customGenerate() {
  const anyOn = Object.values(charState).some(Boolean);
  if (!anyOn) { setStatus('⚠ Select at least one character type', 'warn'); return; }
  const len = document.getElementById('custom-length').value;
  setLoading('btn-custom', true);
  setStatus('⚙ Processing…', 'ok');
  try {
    const data = await apiGenerate({
      length: len,
      upper:   charState.upper   ? 1 : 0,
      lower:   charState.lower   ? 1 : 0,
      digits:  charState.digits  ? 1 : 0,
      symbols: charState.symbols ? 1 : 0,
    });
    if (data.error) { setStatus('✗ Error: ' + data.error, 'err'); return; }
    document.getElementById('custom-pw').textContent = data.password;
    document.getElementById('custom-result-area').style.display = 'block';
    applyStrength(data.password, 'custom-sfill', 'custom-slabel');
    setStatus(`✓ Complete! &nbsp;·&nbsp; ${len}-char custom password generated`, 'ok');
  } catch(e) { setStatus('✗ Server error', 'err'); }
  finally { setLoading('btn-custom', false); }
}

// ── Batch Generate ────────────────────────────────────────────────
async function batchGenerate() {
  const len = document.getElementById('batch-length').value;
  setLoading('btn-batch', true);
  setStatus('⚙ Processing…', 'ok');
  try {
    const data = await apiGenerate({ length: len, upper:1, lower:1, digits:1, symbols:1, count: batchCount });
    if (data.error) { setStatus('✗ Error: ' + data.error, 'err'); return; }
    batchPasswords = data.passwords;
    const list = document.getElementById('batch-list');
    list.innerHTML = '';
    batchPasswords.forEach((pw, i) => {
      const item = document.createElement('div');
      item.className = 'batch-item';
      item.innerHTML = `
        <span class="batch-num">${String(i+1).padStart(2,'0')}.</span>
        <span class="batch-pw">${pw}</span>
        <button class="batch-copy" onclick="copySingle('${pw.replace(/'/g,"\\'")}', this)">⎘</button>`;
      list.appendChild(item);
    });
    document.getElementById('batch-count-title').textContent = `Generated ${batchCount} Passwords  ·  ${len} chars each`;
    document.getElementById('batch-result-area').style.display = 'block';
    setStatus(`✓ Complete! &nbsp;·&nbsp; ${batchCount} passwords · ${len} chars each`, 'ok');
  } catch(e) { setStatus('✗ Server error', 'err'); }
  finally { setLoading('btn-batch', false); }
}

// ── Copy helpers ──────────────────────────────────────────────────
function showToast(msg = '✓ &nbsp;Copied to clipboard!') {
  const t = document.getElementById('toast');
  t.innerHTML = msg; t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2200);
}

function copyText(pwId, btnId) {
  const text = document.getElementById(pwId).textContent.trim();
  if (!text || text === '\u00a0') return;
  navigator.clipboard.writeText(text).then(() => {
    const btn = document.getElementById(btnId);
    btn.textContent = '✓ Copied'; btn.classList.add('copied');
    showToast();
    setTimeout(() => { btn.textContent = '⎘ Copy'; btn.classList.remove('copied'); }, 2000);
  });
}

function copySingle(pw, btn) {
  navigator.clipboard.writeText(pw).then(() => {
    btn.textContent = '✓'; setTimeout(() => btn.textContent = '⎘', 1800);
    showToast();
  });
}

function copyAllBatch() {
  if (!batchPasswords.length) return;
  navigator.clipboard.writeText(batchPasswords.join('\n')).then(() => {
    showToast(`✓ &nbsp;Copied all ${batchPasswords.length} passwords!`);
  });
}

// ── Slider sync (big display) ─────────────────────────────────────
document.getElementById('quick-length').addEventListener('input', function() {
  document.getElementById('quick-len-big').textContent = this.value;
});

// ── Auto-generate on load ─────────────────────────────────────────
window.addEventListener('load', () => setTimeout(quickGenerate, 400));
</script>
</body>
</html>"""

# ── HTTP Request Handler ───────────────────────────────────────────────────────
class Handler(BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):
        pass  # suppress default access log noise

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self._serve_html()
        elif self.path.startswith("/api/generate"):
            self._serve_api()
        else:
            self._not_found()

    # ── Serve the HTML page ────────────────────────────────────────
    def _serve_html(self):
        body = HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    # ── Serve the generate API ─────────────────────────────────────
    def _serve_api(self):
        from urllib.parse import urlparse, parse_qs
        qs     = parse_qs(urlparse(self.path).query)
        def p(k, default): return qs.get(k, [default])[0]

        try:
            length  = max(8, min(128, int(p("length",  "16"))))
            upper   = p("upper",   "1") == "1"
            lower   = p("lower",   "1") == "1"
            digits  = p("digits",  "1") == "1"
            symbols = p("symbols", "1") == "1"
            count   = max(1, min(20, int(p("count", "1"))))
        except ValueError:
            self._json({"error": "Invalid parameters"}, 400)
            return

        if not any([upper, lower, digits, symbols]):
            self._json({"error": "No character types selected"}, 400)
            return

        if count == 1:
            pw = generate_password(length, upper, lower, digits, symbols)
            self._json({"password": pw})
        else:
            pws = [generate_password(length, upper, lower, digits, symbols)
                   for _ in range(count)]
            self._json({"passwords": pws})

    def _json(self, data, code=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _not_found(self):
        self.send_response(404); self.end_headers()
        self.wfile.write(b"Not found")

# ── Entry point ───────────────────────────────────────────────────────────────
def open_browser():
    time.sleep(0.9)
    webbrowser.open(f"http://localhost:{PORT}")

if __name__ == "__main__":
    server = ThreadedHTTPServer(("", PORT), Handler)
    print(f"\n  [OK] Password Generator running at  http://localhost:{PORT}")
    print(f"  [i]  Press Ctrl+C to stop the server\n")
    threading.Thread(target=open_browser, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  [X] Server stopped. Goodbye!\n")
        server.server_close()
