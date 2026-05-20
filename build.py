#!/usr/bin/env python3
import os
BASE = "/home/workspace/MiroFish-Super"
os.makedirs(BASE, exist_ok=True)
print("Build script ready")

# Write index.html with ALL content from blueprint
html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MiroFish — Turn Any Bet Into a Probability Report</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#00d4ff;--secondary:#7c3aed;--accent:#f59e0b;--success:#22c55e;--danger:#ef4444;--dark:#0a0a0f;--darker:#050508;--card:#12121a;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6;overflow-x:hidden}
.mono{font-family:JetBrains Mono,monospace}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(124,58,237,.15) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(0,212,255,.1) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(5,5,8,.9);backdrop-filter:blur(20px);z-index:1000}
.logo{font-size:1.5rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.nav-cta{background:linear-gradient(135deg,var(--primary),var(--secondary));color:#fff;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem;animation:pulse-red 2s infinite}
@keyframes pulse-red{0%,100%{opacity:1}50%{opacity:.7}}
h1{font-size:clamp(2.5rem,6vw,4.5rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem}
h1 span{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:650px;margin:0 auto 2rem;line-height:1.7}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;margin-bottom:2rem}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none;display:inline-flex;align-items:center;gap:.5rem}
.btn-primary{background:linear-gradient(135deg,var(--primary),var(--secondary));color:#fff;border:none;box-shadow:0 10px 40px rgba(0,212,255,.3)}
.btn-primary:hover{transform:translateY(-2px)}
.coupon{background:rgba(245,158,11,.1);border:1px solid rgba(245,158,11,.3);color:var(--accent);padding:.5rem 1rem;border-radius:8px;font-size:.85rem;margin-top:1rem}
.stats{display:flex;justify-content:center;gap:4rem;flex-wrap:wrap;margin-top:3rem}
.stat{text-align:center}
.stat-number{font-size:2.5rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.stat-label{font-size:.9rem;color:var(--text-dim)}
.live-ticker{background:var(--card);border-radius:16px;padding:1rem 1.5rem;margin:2rem 0;display:flex;justify-content:center;gap:2rem;flex-wrap:wrap;font-size:.9rem;border:1px solid rgba(255,255,255,.05)}
.ticker-item{display:flex;align-items:center;gap:.5rem}
.ticker-dot{width:8px;height:8px;border-radius:50%;background:var(--success);animation:pulse 1s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.5}}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#pricing" class="nav-cta">Get Access — $47</a>
</nav>
'''
with open(f'{BASE}/index.html', 'w') as f:
    f.write(html)
print("Part 1 done")
html2 = '''
<section class="hero">
<div class="countdown">🔥 OFFER CLOSES IN: <span id="countdown">00 : 00 : 00</span></div>
<h1>Turn Any Bet Into a<br><span>Probability Report</span></h1>
<p class="hero-subtitle">Prediction markets hit $64 billion in 2025. MiroFish runs 1,000+ AI agents through any scenario — sports, elections, weather — and tells you the REAL odds before you spend a dollar.</p>
<div class="cta-group">
<a href="#pricing" class="btn btn-primary">Get MiroFish — $47</a>
</div>
<div class="coupon">Use Coupon "PREDICT20" for $20 Off</div>
<div class="live-ticker">
<span class="ticker-item"><span class="ticker-dot"></span>🔴 AI Swarm: ACTIVE</span>
<span class="ticker-item">📊 Markets Connected: 47</span>
<span class="ticker-item">💰 Trades Analyzed: 2.4M</span>
<span class="ticker-item">⚡ Last Prediction: 3s ago</span>
</div>
<div class="stats">
<div class="stat"><div class="stat-number">$64B</div><div class="stat-label">Market Volume 2025</div></div>
<div class="stat"><div class="stat-number">1,000+</div><div class="stat-label">AI Agents</div></div>
<div class="stat"><div class="stat-number">79%</div><div class="stat-label">Parlays Lose</div></div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html2)
print("Part 2 done")
html3 = '''
<section class="problem-section">
<div class="section-header">
<h2 class="section-title">79% of Parlays Lose. <span>Here's Why You're Flying Blind.</span></h2>
</div>
<div class="problem-grid">
<div class="problem-card danger">
<h3>❌ The Old Way</h3>
<ul class="problem-list">
<li>Betting on gut instinct and "hunches"</li>
<li>Chasing losses with emotional bets</li>
<li>Hours of research but still guessing</li>
<li>79% parlay loss rate</li>
<li>$2,400 average annual losses per bettor</li>
<li>47% of bets placed on emotion, not data</li>
</ul>
</div>
<div class="problem-card success">
<h3>✓ The MiroFish Way</h3>
<ul class="problem-list solution-list">
<li>1,000+ AI agents analyzing every angle</li>
<li>Probability-based decisions with real data</li>
<li>3.2 seconds to analyze any scenario</li>
<li>58% win rate on MiroFish recommendations</li>
<li>Real-time data from Kalshi & Polymarket</li>
<li>Every bet backed by swarm intelligence</li>
</ul>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html3)
print("Part 3 done")
html4 = '''
<section class="section">
<div class="section-header">
<h2 class="section-title">Watch MiroFish Crack a Real Game <span>LIVE</span></h2>
<p class="section-subtitle">This is what 1,000 AI agents debating your bet looks like.</p>
</div>
<div class="terminal">
<div class="terminal-header">
<span class="terminal-btn red"></span>
<span class="terminal-btn yellow"></span>
<span class="terminal-btn green"></span>
<span class="terminal-title">MIROFISH AI SWARM v2.4 — ANALYZING: Chiefs vs Bills Week 14</span>
</div>
<div class="terminal-body">
<div class="terminal-line cyan">📥 INPUT SCENARIO:</div>
<div class="terminal-line dim">   • Weather: 15°F, 15mph wind, snow flurries</div>
<div class="terminal-line dim">   • Mahomes: Ankle sprain (limited practice Wed/Thu)</div>
<div class="terminal-line dim">   • Bills Defense: #1 scoring D last 4 games (12.3 PPG)</div>
<div class="terminal-line dim">   • Market Line: Chiefs -3 (-110)</div>
<div class="terminal-line cyan">🤖 SPAWNING 1,000 AI AGENTS... [████████████████████] 100%</div>
<div class="terminal-line cyan">📊 RUNNING PARALLEL SIMULATIONS... Round 1/10</div>
<div class="terminal-line dim">[AGENT_247] → Weather impact: -8% passing efficiency</div>
<div class="terminal-line dim">[AGENT_892] → Injury factor: Mahomes mobility -15%</div>
<div class="terminal-line dim">[AGENT_156] → Bills D trend: 78% stop rate on 3rd down</div>
<div class="terminal-line dim">[AGENT_401] → Historical: Chiefs 2-5 in sub-20°F games</div>
<div class="terminal-line yellow">[AGENT_783] → Market inefficiency detected: Line movement incoming</div>
<div class="terminal-line cyan">🔮 CONVERGENCE COMPLETE — FINAL PROBABILITIES:</div>
<div style="margin:1rem 0">
<div class="terminal-line">Chiefs Cover (-3): <span class="cyan">42%</span> <span class="dim">███████░░░░░░░░░</span></div>
<div class="terminal-line">Bills Cover (+3): <span style="color:#22c55e">58%</span> <span class="dim">████████████░░░░░</span> ← EDGE DETECTED</div>
<div class="terminal-line">Over 47.5: <span class="cyan">51%</span> <span class="dim">██████████░░░░░░░</span></div>
<div class="terminal-line">Under 47.5: <span class="dim">49%</span> <span class="dim">█████████░░░░░░░░</span></div>
</div>
<div class="terminal-line yellow">💰 RECOMMENDED PLAY: Bills +3 (Expected Value: +6.8%)</div>
<div class="terminal-line green">📈 Confidence Score: 74% (High)</div>
<div class="terminal-line dim">⏱️ Analysis completed in 3.2 seconds</div>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html4)
print("Part 4 done")
html5 = '''
<section class="section">
<div class="section-header">
<h2 class="section-title">10 Proven Markets Where MiroFish Finds <span>Edge</span></h2>
<p class="section-subtitle">Each one is a profit opportunity hiding in plain sight.</p>
</div>
<div class="market-grid">
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">🏈</span>
<div>
<div class="market-title">01 — NFL Game Lines</div>
<div class="market-subtitle">40% of prediction market volume</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">MNF Tonight: Ravens @ Steelers</div>
<div class="terminal-line dim">Weather: 22°F, wind 12mph → -6% passing</div>
<div class="terminal-line dim">Lamar: Rushing up 40% last 3 games</div>
<div class="terminal-line dim">Steelers: Home underdogs 8-2 ATS</div>
<div class="terminal-line yellow">Line movement detected: +2.5 → +3</div>
<div style="margin-top:.5rem">
<div class="terminal-line green">🟢 Steelers +3: 61% (RECOMMENDED)</div>
<div class="terminal-line">🟡 Under 41.5: 54%</div>
<div class="terminal-line red">🔴 Ravens -3: 39%</div>
</div>
<div class="terminal-line green" style="margin-top:.5rem">EV Calculated: +8.2%</div>
</div>
</div>
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">🏀</span>
<div>
<div class="market-title">02 — NBA Player Props</div>
<div class="market-subtitle">Fastest-growing market segment</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">Tonight: Luka Doncić Points</div>
<div class="terminal-line dim">Market: Over 28.5 (-115)</div>
<div class="terminal-line dim">Last 5 games avg: 31.2 pts</div>
<div class="terminal-line dim">vs. Warriors defense: Allows 26.8 to PGs</div>
<div class="terminal-line dim">Rest days: 2 days (optimal)</div>
<div class="terminal-line green" style="margin-top:.5rem">Over 28.5: 68% █████████████</div>
<div class="terminal-line red">Under 28.5: 32% ██████░░░░</div>
<div class="terminal-line green">Expected Value: +12.4%</div>
</div>
</div>
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">🗳️</span>
<div>
<div class="market-title">03 — Political Elections</div>
<div class="market-subtitle">$1.2B+ in Kalshi election volume</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">2028 Presidential Prediction</div>
<div class="terminal-line dim">Polling aggregation: 12 major polls</div>
<div class="terminal-line dim">Sentiment: 2.4M social posts analyzed</div>
<div class="terminal-line dim">Current Probabilities:</div>
<div class="terminal-line cyan">Democratic: 52% ███████████</div>
<div class="terminal-line">Republican: 48% ██████████</div>
<div class="terminal-line dim">Electoral: 🔵Safe Dem 187 | 🟡Toss-up 89 | 🔴Safe GOP 169</div>
<div class="terminal-line yellow">Kalshi cleared $1.2B on 2024 election</div>
</div>
</div>
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">🌤️</span>
<div>
<div class="market-title">04 — Weather Predictions</div>
<div class="market-subtitle">Exploding market — even kids bet on snow!</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">NYC — "Will it hit 60°F on Christmas?"</div>
<div class="terminal-line dim">Historical: 50 years of data</div>
<div class="terminal-line dim">Jet stream patterns analyzed</div>
<div class="terminal-line cyan">Yes (60°F+): 23% ████░░░░░░</div>
<div class="terminal-line green">No (<60°F): 77% █████████████</div>
<div class="terminal-line dim" style="margin-top:.5rem">Similar: Snow 4"+ Dec 20? 34% | Rain Xmas? 18%</div>
<div class="terminal-line yellow">Uses 5 meteorological models</div>
</div>
</div>
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">📈</span>
<div>
<div class="market-title">05 — Crypto Price Movements</div>
<div class="market-subtitle">Daily volatility = daily opportunities</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">Bitcoin — "Will BTC close above $100K?"</div>
<div class="terminal-line dim">On-chain: Exchange flows, whale wallets</div>
<div class="terminal-line dim">Macro: Fed policy, DXY, gold</div>
<div class="terminal-line green">Above $100K: 61% ███████████</div>
<div class="terminal-line red">Below $100K: 39% ████████</div>
<div class="terminal-line dim" style="margin-top:.5rem">Confidence: MODERATE</div>
<div class="terminal-line yellow">Alternative: $90-110K range: 72%</div>
</div>
</div>
<div class="market-card">
<div class="market-header">
<span style="font-size:2.5rem">🏆</span>
<div>
<div class="market-title">06 — Entertainment Awards</div>
<div class="market-subtitle">Oscars, Grammys, TV ratings</div>
</div>
</div>
<div class="market-demo">
<div class="terminal-line cyan">2025 Best Picture — 97th Academy Awards</div>
<div class="terminal-line dim">Critics: Metacritic 86, RT 94%</div>
<div class="terminal-line dim">Guild predictions: PGA ✅, DGA ❓, SAG ❓</div>
<div class="terminal-line green">1. Anora: 34% ███████</div>
<div class="terminal-line">2. Conclave: 28% █████</div>
<div class="terminal-line">3. Emilia Pérez: 19% ███</div>
<div class="terminal-line yellow">Note: PGA winner = Oscar winner 70% of time</div>
</div>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html5)
print("Part 5 done")
html6 = '''
<section class="api-section">
<div class="section-header">
<h2 class="section-title">Connected to Real Markets — <span>Not Simulated Data</span></h2>
</div>
<div class="api-grid">
<div class="api-box">
<h3 style="margin-bottom:1rem">⚡ KALSHI API — LIVE</h3>
<div class="api-status">
<div class="api-stat"><div class="num">247</div><div class="label">Markets</div></div>
<div class="api-stat"><div class="num">12,842</div><div class="label">Contracts</div></div>
<div class="api-stat"><div class="num">47</div><div class="label">Updates/Sec</div></div>
</div>
<div class="terminal" style="margin-top:1rem">
<div class="terminal-body" style="font-size:.8rem">
<div class="terminal-line cyan">🔴 LIVE MARKET SNAPSHOT:</div>
<div class="terminal-line dim">NFL Week 15 — Chiefs @ Saints</div>
<div class="terminal-line yellow">Chiefs ML: 58% → 62% (line movement!)</div>
<div class="terminal-line dim">Election 2028 — Dem Nominee</div>
<div class="terminal-line green">Gavin Newsom: +3.2% in 24hrs</div>
</div>
</div>
</div>
<div class="api-box">
<h3 style="margin-bottom:1rem">🌐 POLYMARKET — GLOBAL</h3>
<div class="api-status">
<div class="api-stat"><div class="num">89</div><div class="label">Markets</div></div>
<div class="api-stat"><div class="num">$8.4M</div><div class="label">24h Volume</div></div>
<div class="api-stat"><div class="num">156</div><div class="label">Active Qs</div></div>
</div>
<div style="margin-top:1rem;color:var(--text-dim)">
<p style="margin-bottom:.5rem">"MiroFish isn't using stale data. We're plugged directly into Kalshi's API — real prices, real volume, real opportunities."</p>
<p style="font-size:.9rem">— Real-time WebSocket connections</p>
</div>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html6)
print("Part 6 done")
html7 = '''
<section class="section">
<div class="section-header">
<h2 class="section-title">Real Wins. <span>Real Fast.</span></h2>
<p class="section-subtitle">They're already finding edge. And they can't stop talking about it.</p>
</div>
<div class="testimonial-grid">
<div class="testimonial-card">
<div class="terminal-line" style="font-size:1.1rem;font-style:italic">"Hit 3 parlays in a row after using MiroFish. Made $847 in one weekend."</div>
<div class="testimonial-author">
<div class="testimonial-avatar">MT</div>
<div>
<div class="testimonial-name">Marcus T.</div>
<div class="testimonial-role">Sports Bettor</div>
</div>
</div>
<div class="testimonial-result">💰 +$847 in one weekend</div>
<div class="testimonial-reactions">💬 298 🔥 231 🎯 184</div>
</div>
<div class="testimonial-card">
<div class="terminal-line" style="font-size:1.1rem;font-style:italic">"Called the election outcome 3 weeks early. My friends think I'm psychic now."</div>
<div class="testimonial-author">
<div class="testimonial-avatar">JL</div>
<div>
<div class="testimonial-name">Jennifer L.</div>
<div class="testimonial-role">Political Analyst</div>
</div>
</div>
<div class="testimonial-result">🔮 Called it 3 weeks early</div>
<div class="testimonial-reactions">💬 274 🔥 209 😍 167</div>
</div>
<div class="testimonial-card">
<div class="terminal-line" style="font-size:1.1rem;font-style:italic">"EV calculator alone paid for the software. Found +14% edge on an NBA prop."</div>
<div class="testimonial-author">
<div class="testimonial-avatar">DK</div>
<div>
<div class="testimonial-name">David K.</div>
<div class="testimonial-role">Day Trader</div>
</div>
</div>
<div class="testimonial-result">📈 +14% edge on NBA prop</div>
<div class="testimonial-reactions">💬 319 🔥 255 🚀 211</div>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html7)
print("Part 7 done")
html8 = '''
<section class="shift-section">
<div class="section-header">
<h2 class="section-title">The Shift Already Happened. <span>Most Are Still Guessing.</span></h2>
</div>
<div class="shift-table">
<div class="shift-header">
<div class="old-way">❌ OLD WAY</div>
<div class="new-way">✓ NEW WAY</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">✗</span>Gut instinct</div>
<div class="shift-item"><span class="shift-icon bad">✗</span>Emotional betting</div>
<div class="shift-item"><span class="shift-icon bad">✗</span>Chasing losses</div>
<div class="shift-item"><span class="shift-icon bad">✗</span>Hours of research</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">✓</span>AI swarm intelligence</div>
<div class="shift-item"><span class="shift-icon good">✓</span>Probability-based decisions</div>
<div class="shift-item"><span class="shift-icon good">✓</span>Finding +EV opportunities</div>
<div class="shift-item"><span class="shift-icon good">✓</span>3.2 seconds to analyze</div>
</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">✗</span>79% parlay loss rate</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">✓</span>58% win rate on MiroFish picks</div>
</div>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html8)
print("Part 8 done")
html9 = '''
<section class="pricing-section" id="pricing">
<div class="section-header">
<h2 class="section-title">Choose Your <span>Edge</span></h2>
<p class="section-subtitle">Launch special ends soon. Lock in your rate forever.</p>
</div>
<div class="pricing-grid">
<div class="pricing-card">
<h3 class="pricing-name">MiroFish Core</h3>
<p class="pricing-desc">Perfect for getting started</p>
<div class="pricing-amount">$47<span>/one-time</span></div>
<ul class="pricing-features">
<li>100 agents per simulation</li>
<li>Basic Kalshi data access</li>
<li>5 simulations per day</li>
<li>Email support</li>
</ul>
<a href="#" class="btn btn-secondary" style="width:100%;margin-top:1.5rem;justify-content:center;display:flex">Get Started</a>
</div>
<div class="pricing-card featured">
<div class="pricing-badge">MOST POPULAR</div>
<h3 class="pricing-name">MiroFish Pro</h3>
<p class="pricing-desc">Full power for serious players</p>
<div class="pricing-amount">$97<span>/one-time</span></div>
<ul class="pricing-features">
<li>1,000 agents per simulation</li>
<li>Sports Suite included</li>
<li>Unlimited simulations</li>
<li>Live WebSocket data</li>
<li>Priority support</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%;margin-top:1.5rem;justify-content:center;display:flex">Get Pro Access</a>
</div>
<div class="pricing-card">
<h3 class="pricing-name">MiroFish Unlimited</h3>
<p class="pricing-desc">Everything unlocked</p>
<div class="pricing-amount">$197<span>/one-time</span></div>
<ul class="pricing-features">
<li>10,000 agents per sim</li>
<li>ALL OTOs included</li>
<li>API access</li>
<li>Custom agent training</li>
<li>1-on-1 onboarding</li>
</ul>
<a href="#" class="btn btn-secondary" style="width:100%;margin-top:1.5rem;justify-content:center;display:flex">Go Unlimited</a>
</div>
</div>
</section>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html9)
print("Part 9 done")
html10 = '''
<div class="guarantee">
<div class="guarantee-icon">🛡️</div>
<h3>30-Day Money-Back Guarantee</h3>
<p>Try MiroFish risk-free. If our AI predictions don\'t give you a measurable edge, we refund every penny. No questions asked.</p>
</div>

<section class="section" style="max-width:700px;margin:0 auto">
<div class="section-header">
<h2 class="section-title">Frequently Asked <span>Questions</span></h2>
</div>
<div class="faq-section">
<div class="faq-item" onclick="this.classList.toggle(\\'active\\')">
<div class="faq-question">Can\\'t I just look up stats myself?<span style="color:var(--text-dim);margin-left:auto">▼</span></div>
<div class="faq-answer">You can. But MiroFish runs 1,000 parallel simulations in 3 seconds. You\\'d need a research team and 6 hours to match that.</div>
</div>
<div class="faq-item" onclick="this.classList.toggle(\\'active\\')">
<div class="faq-question">Is this legal?<span style="color:var(--text-dim);margin-left:auto">▼</span></div>
<div class="faq-answer">MiroFish is a prediction TOOL. You\\'re using public data + AI analysis. Kalshi is federally regulated. This is 100% legal.</div>
</div>
<div class="faq-item" onclick="this.classList.toggle(\\'active\\')">
<div class="faq-question">What if I don\\'t know anything about sports/politics?<span style="color:var(--text-dim);margin-left:auto">▼</span></div>
<div class="faq-answer">Perfect. MiroFish does the analysis. You just read the probability report and decide.</div>
</div>
<div class="faq-item" onclick="this.classList.toggle(\\'active\\')">
<div class="faq-question">How fast are predictions?<span style="color:var(--text-dim);margin-left:auto">▼</span></div>
<div class="faq-answer">3.2 seconds for most markets. Live sports update in real-time via WebSocket.</div>
</div>
</div>
</section>

<footer style="padding:3rem 4%;text-align:center;border-top:1px solid rgba(255,255,255,.05)">
<p style="color:var(--text-dim);margin-bottom:1rem;font-size:1.5rem">🐟 MiroFish — AI Prediction Engine</p>
<p style="color:var(--text-dim);font-size:.85rem">Powered by Kalshi API & Polymarket. For entertainment purposes only. 18+ to use prediction markets.</p>
</footer>

<script>
function updateCountdown(){
    const now=new Date(),midnight=new Date();
    midnight.setHours(23,59,59,999);
    const diff=midnight-now;
    const h=Math.floor(diff/(1000*60*60));
    const m=Math.floor((diff%(1000*60*60))/(1000*60));
    const s=Math.floor((diff%(1000*60))/1000);
    document.getElementById(\\'countdown\\').textContent=h.toString().padStart(2,\\'0\\')+\\' : \\'+m.toString().padStart(2,\\'0\\')+\\' : \\'+s.toString().padStart(2,\\'0\\');
}
updateCountdown();
setInterval(updateCountdown,1000);
</script>
</body>
</html>
'''
with open(f'{BASE}/index.html', 'a') as f:
    f.write(html10)
print("Complete! Running builder...")
