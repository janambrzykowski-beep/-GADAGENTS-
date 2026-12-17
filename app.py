import os
from flask import Flask, send_from_directory

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>GADAGENTS 3D — Obsidian Studio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;800&family=Rubik:wght@400;700;900&display=swap" rel="stylesheet" />
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <style>
    :root {
      --bg: #09080e;
      --card: #13111c;
      --border: #2b2640;
      --purple: #a855f7;
      --red: #ef4444;
      --orange: #f97316;
      --yellow: #facc15;
      --green: #22c55e;
      --cyan: #38bdf8;
      --text: #f8fafc;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Rubik', sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
      overflow-x: hidden;
    }
    body.lock-scroll { overflow: hidden; }
    header {
      position: sticky; top: 0; z-index: 50;
      background: rgba(9, 8, 14, 0.94);
      backdrop-filter: blur(10px);
      border-bottom: 2px solid var(--border);
      padding: 0.6rem 1.1rem;
    }
    .nav-wrap {
      max-width: 1220px; margin: 0 auto;
      display: flex; align-items: center; justify-content: space-between;
      gap: 0.6rem; flex-wrap: wrap;
    }
    .studio-badge {
      background: #fff; color: #000;
      padding: 4px 12px; border-radius: 10px; border: 3px solid #000;
      box-shadow: 4px 4px 0 var(--purple); transform: rotate(-1.5deg);
      font-weight: 900; display: inline-flex; align-items: center;
    }
    .studio-badge img { height: 28px; width: auto; display: block; }
    .nav-links { display: flex; gap: 0.4rem; flex-wrap: wrap; align-items: center; }
    .nav-links a, .mode-btn {
      color: var(--text); text-decoration: none; font-weight: 700; font-size: 0.82rem;
      padding: 0.38rem 0.7rem; border-radius: 8px; border: 1px solid var(--border);
      background: #171424; cursor: pointer; font-family: inherit;
    }
    .nav-links a.hot { background: var(--red); border-color: var(--red); }
    .mode-btn.active { background: var(--purple); border-color: #d8b4fe; color: #fff; }
    .container { max-width: 1220px; margin: 0 auto; padding: 0.85rem 1rem 3rem; }

    .hero-mini {
      display: flex; align-items: center; justify-content: space-between;
      gap: 0.85rem; flex-wrap: wrap; margin-bottom: 0.75rem;
      background: var(--card); border: 1px solid var(--border);
      padding: 0.7rem 1.05rem; border-radius: 16px;
    }
    .game-logo-box {
      background: #fff; color: #000; padding: 5px 14px;
      border-radius: 12px; border: 3px solid #000;
      box-shadow: 5px 5px 0 var(--red); transform: rotate(-1deg);
      font-weight: 900; font-size: 1.35rem; letter-spacing: 1px;
    }
    .game-logo-box img { height: 44px; width: auto; display: block; }

    .setup-bar {
      display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
      gap: 0.65rem; margin-bottom: 0.75rem;
    }
    .ctrl-box {
      background: var(--card); border: 1px solid var(--border);
      padding: 0.5rem 0.7rem; border-radius: 12px;
    }
    .ctrl-box label {
      display: block; font-family: 'JetBrains Mono', monospace;
      font-size: 0.68rem; font-weight: 800; color: var(--yellow);
      margin-bottom: 0.25rem; text-transform: uppercase;
    }
    select, .btn-launch {
      width: 100%; padding: 0.48rem 0.6rem; border-radius: 8px;
      font-family: inherit; font-weight: 800; font-size: 0.86rem;
    }
    select { background: #1d192b; color: #fff; border: 1px solid #3c3459; cursor: pointer; }
    .btn-launch {
      background: linear-gradient(135deg, var(--red), var(--orange));
      color: #fff; border: none; cursor: pointer; font-size: 0.96rem;
      box-shadow: 0 4px 16px rgba(239, 68, 68, 0.45); height: 100%;
    }
    .btn-launch:hover { filter: brightness(1.08); }

    /* 3D ARENA */
    .arena-frame {
      position: relative; width: 100%; height: 575px;
      border-radius: 18px; overflow: hidden;
      border: 3px solid var(--purple);
      box-shadow: 0 0 40px rgba(168, 85, 247, 0.25);
      background: #06050a;
      touch-action: none;
      user-select: none;
      -webkit-user-select: none;
      -webkit-touch-callout: none;
    }
    .arena-frame.pseudo-fullscreen {
      position: fixed !important;
      inset: 0 !important;
      width: 100vw !important;
      height: 100dvh !important;
      z-index: 200 !important;
      border-radius: 0 !important;
      border: none !important;
      margin: 0 !important;
    }
    .arena-frame:fullscreen {
      width: 100vw; height: 100vh; border-radius: 0; border: none;
    }
    #three-mount { width: 100%; height: 100%; cursor: crosshair; touch-action: none; }

    /* TOP HUD */
    .hud-top {
      position: absolute; top: 10px; left: 10px; right: 10px;
      display: flex; justify-content: space-between; align-items: flex-start;
      gap: 0.5rem; pointer-events: none; flex-wrap: wrap; z-index: 12;
    }
    .hud-top-right { display: flex; gap: 0.45rem; align-items: center; pointer-events: auto; }
    .hud-pill {
      background: rgba(11, 10, 18, 0.88); border: 1px solid rgba(255,255,255,0.16);
      backdrop-filter: blur(6px); padding: 0.38rem 0.72rem; border-radius: 11px;
      font-size: 0.78rem; font-weight: 800; pointer-events: none;
    }
    .fs-btn {
      background: rgba(19, 17, 28, 0.92); border: 1px solid rgba(255,255,255,0.28);
      color: #fff; padding: 0.38rem 0.68rem; border-radius: 10px;
      font-weight: 800; font-size: 0.78rem; cursor: pointer; font-family: inherit;
      pointer-events: auto;
    }
    .boss-bar-wrap {
      display: none; width: min(380px, 90%);
      background: rgba(11, 10, 18, 0.92); border: 2px solid var(--red);
      padding: 0.34rem 0.65rem; border-radius: 11px; text-align: center;
      margin: 0 auto;
    }
    .boss-bar-wrap.active { display: block; }
    .bar-track { width: 100%; height: 10px; background: #261a24; border-radius: 999px; overflow: hidden; margin-top: 3px; }
    .bar-fill { height: 100%; background: linear-gradient(90deg, var(--red), var(--yellow)); width: 100%; transition: width 0.1s; }

    /* DESKTOP BOTTOM HUD */
    .hud-bottom {
      position: absolute; bottom: 10px; left: 10px; right: 10px;
      display: flex; justify-content: space-between; align-items: flex-end;
      gap: 0.6rem; pointer-events: none; flex-wrap: wrap; z-index: 12;
    }
    .stats-card {
      background: rgba(11, 10, 18, 0.9); border: 1px solid rgba(255,255,255,0.16);
      padding: 0.5rem 0.8rem; border-radius: 13px; min-width: 225px;
    }
    .hp-track { width: 100%; height: 12px; background: #1e293b; border-radius: 999px; overflow: hidden; margin: 4px 0 5px; }
    .hp-fill { height: 100%; background: var(--green); width: 100%; transition: width 0.1s; }
    .stats-meta { display: flex; justify-content: space-between; font-size: 0.72rem; font-weight: 800; color: var(--yellow); }
    .ally-row { font-size: 0.74rem; color: var(--cyan); font-weight: 800; display: none; margin-top: 2px; }
    .ally-row.show { display: block; }

    .skills-hud { display: flex; gap: 0.4rem; flex-wrap: wrap; pointer-events: auto; }
    .skill-btn {
      position: relative; overflow: hidden;
      background: rgba(19, 17, 28, 0.94); border: 2px solid #433b63;
      color: #fff; padding: 0.4rem 0.62rem; border-radius: 11px;
      font-size: 0.74rem; font-weight: 800; cursor: pointer; text-align: center;
      min-width: 92px;
    }
    .skill-btn.cd { opacity: 0.5; border-color: #262138; }
    .skill-btn kbd {
      display: inline-block; background: #2c2642; color: var(--yellow);
      padding: 1px 5px; border-radius: 4px; font-family: 'JetBrains Mono', monospace;
    }

    /* TABLET MODE REPOSITIONING */
    .arena-frame.tablet-on .hud-bottom {
      top: 52px; bottom: auto; left: 10px; right: auto;
      pointer-events: none;
    }
    .arena-frame.tablet-on .stats-card {
      min-width: 195px; padding: 0.38rem 0.65rem;
      background: rgba(11, 10, 18, 0.78);
    }
    .arena-frame.tablet-on .skills-hud { display: none; }

    /* TOUCH CONTROLS LAYER */
    .touch-hud {
      display: none;
      position: absolute;
      inset: 0;
      pointer-events: none;
      z-index: 16;
      touch-action: none;
    }
    .arena-frame.tablet-on .touch-hud { display: block; }

    /* LEFT: VIRTUAL JOYSTICK + UTILITY */
    .touch-left-cluster {
      position: absolute;
      left: 14px;
      bottom: 14px;
      pointer-events: none;
    }
    .joy-zone {
      width: 136px;
      height: 136px;
      position: relative;
      pointer-events: auto;
      touch-action: none;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .joy-base {
      width: 120px;
      height: 120px;
      border-radius: 50%;
      background: rgba(19, 17, 28, 0.45);
      border: 3px solid rgba(168, 85, 247, 0.75);
      box-shadow: 0 0 22px rgba(168, 85, 247, 0.25) inset;
      position: relative;
    }
    .joy-knob {
      width: 54px;
      height: 54px;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 35%, #d8b4fe, #7e22ce);
      border: 3px solid #fff;
      box-shadow: 0 4px 12px rgba(0,0,0,0.6);
      position: absolute;
      left: 50%; top: 50%;
      transform: translate(-50%, -50%);
      pointer-events: none;
    }
    .left-pills {
      display: flex;
      gap: 8px;
      margin-bottom: 10px;
      pointer-events: auto;
    }
    .t-pill {
      background: rgba(19, 17, 28, 0.84);
      border: 2px solid #524875;
      color: #fff;
      border-radius: 999px;
      padding: 8px 13px;
      font-family: inherit;
      font-weight: 800;
      font-size: 0.76rem;
      pointer-events: auto;
      touch-action: none;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.45);
    }
    .t-pill.active {
      background: rgba(34, 197, 94, 0.38);
      border-color: var(--green);
      color: #dcfce7;
      box-shadow: 0 0 14px rgba(34, 197, 94, 0.6);
    }
    .t-pill.interact-ready {
      background: rgba(250, 204, 21, 0.32);
      border-color: var(--yellow);
      color: var(--yellow);
      box-shadow: 0 0 18px rgba(250, 204, 21, 0.8);
      animation: pulseGlow 0.9s infinite alternate;
    }
    @keyframes pulseGlow {
      from { transform: scale(1); }
      to { transform: scale(1.07); }
    }

    /* RIGHT: BRAWL STARS ABILITY ARC + DODGES */
    .touch-right-cluster {
      position: absolute;
      right: 12px;
      bottom: 12px;
      width: 260px;
      height: 215px;
      pointer-events: none;
      transform-origin: bottom right;
    }
    .t-btn {
      position: absolute;
      border-radius: 50%;
      border: 3px solid #fff;
      color: #fff;
      font-family: inherit;
      font-weight: 900;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      line-height: 1.05;
      pointer-events: auto;
      touch-action: none;
      cursor: pointer;
      box-shadow: 0 5px 16px rgba(0,0,0,0.55);
      overflow: hidden;
      padding: 4px;
      transition: transform 0.06s;
    }
    .t-btn.aiming {
      box-shadow: 0 0 22px var(--yellow), 0 0 0 4px rgba(250, 204, 21, 0.55);
    }
    .t-btn .t-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.72rem;
      color: var(--yellow);
      text-shadow: 0 1px 3px #000;
    }
    .t-btn .t-lbl {
      font-size: 0.62rem;
      max-width: 92%;
      word-break: break-word;
      text-shadow: 0 1px 2px #000;
    }
    .t-cd-overlay {
      display: none;
      position: absolute;
      inset: 0;
      background: rgba(9, 8, 14, 0.8);
      align-items: center;
      justify-content: center;
      font-family: 'JetBrains Mono', monospace;
      font-size: 1.05rem;
      font-weight: 900;
      color: #fca5a5;
    }
    .t-btn.cd .t-cd-overlay { display: flex; }
    .t-btn.cd { border-color: #64748b; }

    /* Positions inside 260x215 arc */
    #tbtn-0 {
      right: 4px; bottom: 8px; width: 82px; height: 82px;
      background: radial-gradient(circle at 35% 30%, #ef4444, #991b1b);
      border-color: #fecaca;
    }
    #tbtn-1 {
      right: 98px; bottom: 10px; width: 68px; height: 68px;
      background: radial-gradient(circle at 35% 30%, #38bdf8, #0369a1);
      border-color: #bae6fd;
    }
    #tbtn-2 {
      right: 84px; bottom: 90px; width: 68px; height: 68px;
      background: radial-gradient(circle at 35% 30%, #a855f7, #6b21a8);
      border-color: #e9d5ff;
    }
    #tbtn-3 {
      right: 4px; bottom: 104px; width: 72px; height: 72px;
      background: radial-gradient(circle at 35% 30%, #facc15, #b45309);
      border-color: #fef08a;
    }
    #tbtn-3 .t-tag { color: #111; text-shadow: none; }

    /* Dodge pills tucked left of the arc */
    .t-dodge {
      position: absolute;
      border-radius: 999px;
      padding: 8px 11px;
      font-family: inherit;
      font-size: 0.7rem;
      font-weight: 900;
      background: rgba(15, 23, 42, 0.88);
      border: 2px solid #38bdf8;
      color: #e0f2fe;
      pointer-events: auto;
      touch-action: none;
      cursor: pointer;
      white-space: nowrap;
      box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    }
    .t-dodge:active { transform: scale(0.93); background: rgba(56, 189, 248, 0.35); }
    #tbtn-zl { right: 178px; bottom: 16px; border-color: #38bdf8; }
    #tbtn-l  { right: 166px; bottom: 68px; border-color: #facc15; color: #fef9c3; }
    #tbtn-r  { right: 158px; bottom: 120px; border-color: #facc15; color: #fef9c3; }

    /* Scale touch clusters cleanly on narrower screens */
    @media (max-width: 760px) {
      .arena-frame { height: 470px; }
      .touch-right-cluster { transform: scale(0.84); }
      .touch-left-cluster { transform: scale(0.86); transform-origin: bottom left; }
    }
    @media (max-width: 560px) {
      .arena-frame { height: 430px; }
      .touch-right-cluster { transform: scale(0.72); }
      .touch-left-cluster { transform: scale(0.76); transform-origin: bottom left; }
    }

    #float-layer { position: absolute; inset: 0; pointer-events: none; overflow: hidden; z-index: 14; }
    .float-txt {
      position: absolute; font-weight: 900; font-size: 0.88rem;
      text-shadow: 0 2px 4px #000; transform: translate(-50%, -50%); white-space: nowrap;
    }

    /* OVERLAYS */
    .overlay-screen {
      display: none; position: absolute; inset: 0; z-index: 40;
      background: rgba(6, 5, 12, 0.92); backdrop-filter: blur(6px);
      align-items: center; justify-content: center; padding: 1.25rem; text-align: center;
    }
    .overlay-screen.open { display: flex; }
    .dialog-card {
      max-width: 610px; width: 100%; background: #151221;
      border: 2px solid var(--yellow); border-radius: 18px; padding: 1.45rem;
    }
    .dialog-card h3 { color: var(--yellow); font-size: 1.35rem; margin-bottom: 0.7rem; }
    .line {
      background: #0c0a14; padding: 0.7rem 0.95rem; border-radius: 10px;
      margin-bottom: 0.65rem; text-align: left; border-left: 4px solid var(--purple);
    }
    .line.snake { border-left-color: var(--green); }
    .btn-stab {
      background: var(--red); color: #fff; border: 2px solid #fff;
      padding: 0.72rem 1.25rem; border-radius: 10px; font-size: 1rem;
      font-weight: 900; cursor: pointer; margin-top: 0.45rem;
    }

    .controls-strip {
      margin-top: 0.75rem; background: var(--card); border: 1px solid var(--border);
      padding: 0.65rem 1rem; border-radius: 12px; font-size: 0.82rem; color: var(--muted);
      display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem;
    }
    kbd {
      font-family: 'JetBrains Mono', monospace; background: #262138;
      border: 1px solid #433b63; padding: 1px 6px; border-radius: 5px;
      color: var(--yellow); font-weight: 800;
    }

    .sec { margin-top: 2.25rem; padding-top: 1.75rem; border-top: 1px solid var(--border); }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 0.85rem; margin-top: 0.9rem; }
    .card { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 0.95rem; }
    .card h3 { font-size: 1.02rem; margin-bottom: 0.4rem; }
    .ach-item { display: flex; align-items: center; gap: 0.45rem; font-size: 0.83rem; padding: 0.22rem 0; }
    .ach-item.done span { text-decoration: line-through; color: var(--muted); }
    .toast-box { position: fixed; top: 70px; right: 16px; z-index: 250; display: flex; flex-direction: column; gap: 0.4rem; pointer-events: none; }
    .toast { background: #181329; border: 2px solid var(--yellow); padding: 0.58rem 0.9rem; border-radius: 10px; font-weight: 800; font-size: 0.84rem; }
  </style>
</head>
<body>

  <div class="toast-box" id="toast-box"></div>

  <header>
    <div class="nav-wrap">
      <div class="studio-badge">
        <img src="/logo/obsidian.jpg" alt="Obsidian Studio"
             onerror="this.style.display='none'; this.nextElementSibling.style.display='inline';" />
        <span style="display:none;">OBSIDIAN | STUDIO</span>
      </div>
      <nav class="nav-links">
        <button class="mode-btn" id="btn-tablet-mode" onclick="toggleTabletMode()">📱 Tablet: WYŁ</button>
        <a href="#arena-sec" class="hot">🎮 ARENA 3D</a>
        <a href="#osiagniecia">🏆 Osiągnięcia (<span id="top-ach">0</span>/30)</a>
      </nav>
    </div>
  </header>

  <div class="container" id="arena-sec">
    <div class="hero-mini">
      <div class="game-logo-box">
        <img src="/logo/gadagents.png" alt="GADAGENTS"
             onerror="this.style.display='none'; this.nextElementSibling.style.display='inline';" />
        <span style="display:none;">GADAGENTS 3D</span>
      </div>
      <div>
        <strong>GADAGENTS: BRAWL 3D EDITION</strong> • <span id="hero-desc" style="color:var(--yellow); font-weight:700;">BotBot: Seria 5, Nożyki i Mega Laser</span><br />
        <span style="color:var(--muted); font-size:0.84rem;">Limit: maks. 2 różne zdolności w 3s • Każda zdolność odnawia się 4s • PC + Tablet!</span>
      </div>
    </div>

    <div class="setup-bar">
      <div class="ctrl-box">
        <label>1. Wybierz Agenta</label>
        <select id="sel-agent" onchange="updateAgentUI(); this.blur();">
          <option value="lance">⚡ Lance (Szybki • Granaty, Dym, Laser, Tarcza)</option>
          <option value="botbot" selected>🤖 BotBot (5 Mini-pocisków, Nożyki, Mega Laser)</option>
          <option value="phoenix">🔮 Phoenix (Wskrzeszanie i Leczenie Sojusznika)</option>
          <option value="zoe">🌸 Zoe [Wiosna] (Dron, Hologram, Paraliż, Magnes)</option>
          <option value="hank">☀️ Hank [Lato] (Osłona, Pole, Odbicie, 2x Moc)</option>
          <option value="raven">🍂 Raven [Jesień] (50% Niewidzialność + Łuk)</option>
          <option value="bull">❄️ Bull [Zima] (Pięść, Rakieta, Kopniak, Szarża)</option>
        </select>
      </div>
      <div class="ctrl-box">
        <label>2. Poziom P.E.N.H.I.</label>
        <select id="sel-diff" onchange="this.blur();">
          <option value="peaceful">⭐ Peaceful (FF: OFF)</option>
          <option value="easy">⭐⭐ Easy (FF: OFF)</option>
          <option value="normal" selected>⭐⭐⭐ Normal (⚠️ Friendly Fire ON + Sojusznik)</option>
          <option value="hard">⭐⭐⭐⭐ Hard (+ Mega Bot & FF ON)</option>
          <option value="impossible">⭐⭐⭐⭐⭐ Impossible (3 Mega Boty & FF ON)</option>
        </select>
      </div>
      <div class="ctrl-box">
        <label>3. Wybierz Misję (1–12)</label>
        <select id="sel-mission" onchange="this.blur();">
          <option value="1">Misja 1: Sejf Treningowy (Węży Wazon 🏺)</option>
          <option value="2">Misja 2: Opuszczony Magazyn</option>
          <option value="3">Misja 3: Tajne Lab U&U [👑 BOSS: Wynalazca]</option>
          <option value="4">Misja 4: Park "Robo-Land"</option>
          <option value="5">Misja 5: Tajne Akwarium (Układ 7-3-2-1-1)</option>
          <option value="6">Misja 6: Zatopiona Stacja [👑 BOSS: Kraken-Bot]</option>
          <option value="7">Misja 7: Nawiedzony Sklep (Klepsydra 7,3211s)</option>
          <option value="8">Misja 8: Ośnieżona Forteca (Mega Bot)</option>
          <option value="9">Misja 9: Bunkier Broni [👑 BOSS: Karabin 73211]</option>
          <option value="10">Misja 10: Polowanie na Cień (Dron-Zabójca)</option>
          <option value="11">Misja 11: Fabryka Klonów (2 Mega Boty)</option>
          <option value="12">Misja 12: Serwerownia Finałowa [👑 BOSS: Snaekle]</option>
        </select>
      </div>
      <div class="ctrl-box" style="padding:0; border:none; background:none;">
        <button class="btn-launch" onclick="startMission()">▶ START / RESTART MISJI</button>
      </div>
    </div>

    <div class="arena-frame" id="arena-frame">
      <div id="three-mount"></div>
      <div id="float-layer"></div>

      <div class="hud-top">
        <div class="hud-pill" id="hud-mission">Misja 1 • Peaceful</div>
        <div class="boss-bar-wrap" id="boss-hud">
          <div id="boss-name" style="font-weight:900; font-size:0.82rem; color:#fca5a5;">BOSS</div>
          <div class="bar-track"><div class="bar-fill" id="boss-hp-fill"></div></div>
        </div>
        <div class="hud-top-right">
          <div class="hud-pill" id="hud-enemies">Wrogowie: 0</div>
          <button class="fs-btn" id="btn-fullscreen" onclick="toggleFullscreen()">⛶ Pełny ekran</button>
        </div>
      </div>

      <div class="hud-bottom">
        <div class="stats-card">
          <div style="display:flex; justify-content:space-between; font-size:0.8rem; font-weight:800;">
            <span id="hud-hero-name">🤖 BotBot</span>
            <span id="hud-hp-txt">130 / 130 HP</span>
          </div>
          <div class="hp-track"><div class="hp-fill" id="hud-hp-fill"></div></div>
          <div class="stats-meta">
            <span id="hud-atk-limit">⚡ Ataki: 2 / 2</span>
            <span id="hud-ff">FF: ON</span>
          </div>
          <div class="ally-row" id="ally-hud">🤝 Sojusznik AI: <span id="ally-hp-txt">130 / 130 HP</span></div>
        </div>

        <div class="skills-hud">
          <button class="skill-btn" id="btn-s0" onclick="useAbility(0)"><kbd>LPM [Y]</kbd><br><span id="lbl-s0">5 Mini-pocisków</span></button>
          <button class="skill-btn" id="btn-s1" onclick="useAbility(1)"><kbd>PPM [B]</kbd><br><span id="lbl-s1">2 Średnie</span></button>
          <button class="skill-btn" id="btn-s2" onclick="useAbility(2)"><kbd>Q [A]</kbd><br><span id="lbl-s2">3x Nożyk</span></button>
          <button class="skill-btn" id="btn-s3" onclick="useAbility(3)"><kbd>E [X]</kbd><br><span id="lbl-s3">Mega Laser</span></button>
          <button class="skill-btn" onclick="triggerInteract()"><kbd>F</kbd><br>Sejf / 73211</button>
        </div>
      </div>

      <!-- KONTROLKI DOTYKOWE NA TABLET -->
      <div class="touch-hud" id="touch-hud">
        <div class="touch-left-cluster">
          <div class="left-pills">
            <button class="t-pill" id="tbtn-sneak">[ZR] Skradanie</button>
            <button class="t-pill" id="tbtn-interact">[F] Sejf / 73211</button>
          </div>
          <div class="joy-zone" id="joy-zone">
            <div class="joy-base" id="joy-base">
              <div class="joy-knob" id="joy-knob"></div>
            </div>
          </div>
        </div>

        <div class="touch-right-cluster">
          <button class="t-dodge" id="tbtn-r">[R] Głowa</button>
          <button class="t-dodge" id="tbtn-l">[L] Tułów</button>
          <button class="t-dodge" id="tbtn-zl">[ZL] Turlanie</button>

          <button class="t-btn" id="tbtn-0" data-slot="0">
            <span class="t-tag">[Y]</span>
            <span class="t-lbl" id="tlbl-0">5 Mini</span>
            <span class="t-cd-overlay" id="tcd-0"></span>
          </button>
          <button class="t-btn" id="tbtn-1" data-slot="1">
            <span class="t-tag">[B]</span>
            <span class="t-lbl" id="tlbl-1">2 Średnie</span>
            <span class="t-cd-overlay" id="tcd-1"></span>
          </button>
          <button class="t-btn" id="tbtn-2" data-slot="2">
            <span class="t-tag">[A]</span>
            <span class="t-lbl" id="tlbl-2">3x Nożyk</span>
            <span class="t-cd-overlay" id="tcd-2"></span>
          </button>
          <button class="t-btn" id="tbtn-3" data-slot="3">
            <span class="t-tag">[X]</span>
            <span class="t-lbl" id="tlbl-3">Laser</span>
            <span class="t-cd-overlay" id="tcd-3"></span>
          </button>
        </div>
      </div>

      <div class="overlay-screen" id="overlay-screen">
        <div class="dialog-card" id="overlay-content"></div>
      </div>
    </div>

    <div class="controls-strip">
      <span><strong>PC:</strong> <kbd>W A S D</kbd> Ruch • <kbd>Mysz</kbd> Celowanie • <kbd>LPM</kbd>[Y] • <kbd>PPM</kbd>[B] • <kbd>Q</kbd>[A] • <kbd>E</kbd>[X] • <kbd>F</kbd> Interakcja • <kbd>Spacja</kbd>[ZL] • <kbd>Shift</kbd>[ZR] • <kbd>Z</kbd>[R] • <kbd>X</kbd>[L]</span>
      <span><strong>Tablet:</strong> Joystick = Ruch • Tap = Auto-Aim • Drag na przycisku = Celowanie ręczne</span>
    </div>

    <section class="sec" id="osiagniecia">
      <h2>🏆 System Osiągnięć (30 Trofeów — odblokowują się podczas gry!)</h2>
      <div class="grid" id="ach-grid"></div>
    </section>
  </div>

<script>
// ================= ACHIEVEMENTS =================
const achCategories = [
  { title: "🎮 Gra!", levels: ["1: Skończ 4. poziom", "2: Skończ 8. poziom", "3: Skończ 12. poziom"] },
  { title: "⚡ Lubię Lance'a", levels: ["1: Zagraj Lance'em 2 bitwy", "2: Zagraj Lance'em 4 bitwy", "3: Zagraj Lance'em 6 bitew"] },
  { title: "👩‍💻 Lubię Zoe", levels: ["1: Zagraj Zoe 2 bitwy", "2: Zagraj Zoe 4 bitwy", "3: Zagraj Zoe 6 bitew"] },
  { title: "💪 Lubię Bulla", levels: ["1: Zagraj Bullem 2 bitwy", "2: Zagraj Bullem 4 bitwy", "3: Zagraj Bullem 6 bitew"] },
  { title: "🛡️ Lubię Hanka", levels: ["1: Zagraj Hankiem 2 bitwy", "2: Zagraj Hankiem 4 bitwy", "3: Zagraj Hankiem 6 bitew"] },
  { title: "🏹 Lubię Raven", levels: ["1: Zagraj Raven 2 bitwy", "2: Zagraj Raven 4 bitwy", "3: Zagraj Raven 6 bitew"] },
  { title: "🤖 Lubię BotBota", levels: ["1: Zagraj BotBotem 2 bitwy", "2: Zagraj BotBotem 4 bitwy", "3: Zagraj BotBotem 6 bitew"] },
  { title: "🔮 Lubię Phoenixa", levels: ["1: Zagraj Phoenixem 2 bitwy", "2: Zagraj Phoenixem 4 bitwy", "3: Zagraj Phoenixem 6 bitew"] },
  { title: "🕵️‍♂️ Easter Egg", levels: ["1: Znajdź napis w Misji 1 na czymś ważnym", "2: Znajdź napis w Misji 5 na czymś ważnym", "3: Odkryj, jak Snaekle przejął całe Gadagents"] },
  { title: "🖊️ Wygrawerowane", levels: ["1: Znajdź 1 napis w pokojach", "2: Znajdź 2 napisy w pokojach", "3: Znajdź 3+ napisy w pokojach"] }
];

let store = { ach: {}, battles: {}, walls: 0 };
try {
  store = JSON.parse(localStorage.getItem("gadagents_3d_v2") || '{"ach":{},"battles":{},"walls":0}');
} catch (_) {}

function saveStore() {
  try { localStorage.setItem("gadagents_3d_v2", JSON.stringify(store)); } catch (_) {}
}

function showToast(msg) {
  const box = document.getElementById("toast-box");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  box.appendChild(el);
  setTimeout(() => el.remove(), 3200);
}

function unlockAch(catIdx, lvlIdx) {
  const key = `${catIdx}_${lvlIdx}`;
  if (!store.ach[key]) {
    store.ach[key] = true;
    saveStore();
    renderAch();
    showToast(`🏆 Trofeum: ${achCategories[catIdx].title} (${achCategories[catIdx].levels[lvlIdx]})`);
  }
}

function renderAch() {
  const grid = document.getElementById("ach-grid");
  grid.innerHTML = "";
  let total = 0;
  achCategories.forEach((cat, ci) => {
    const card = document.createElement("div");
    card.className = "card";
    let html = `<h3>${cat.title}</h3>`;
    cat.levels.forEach((lvl, li) => {
      const done = !!store.ach[`${ci}_${li}`];
      if (done) total++;
      html += `<div class="ach-item ${done ? 'done' : ''}"><span>${done ? '✅' : '⬜'} Poziom ${lvl}</span></div>`;
    });
    card.innerHTML = html;
    grid.appendChild(card);
  });
  document.getElementById("top-ach").textContent = total;
}
renderAch();

// ================= AGENTS DATA =================
const AGENTS = {
  lance: {
    name: "⚡ Lance", cat: 1, hp: 105, speed: 13.5, cdBase: 4.0,
    color: 0x38bdf8, head: 0xfde047,
    desc: "Bardzo szybki! Granat (3s), Dym (8s ukrycia), Mały Laser i Tarcza (4s).",
    skills: ["Granat (3s)", "Granat Dymny", "Mały Laser", "Tarcza (4s)"],
    shortSkills: ["Granat", "Dym 8s", "Mały Laser", "Tarcza"]
  },
  botbot: {
    name: "🤖 BotBot", cat: 6, hp: 130, speed: 9.8, cdBase: 4.0,
    color: 0xa855f7, head: 0xe2e8f0,
    desc: "AI modification to player Gadagents: 5 mini-pocisków, 2 średnie, 3x nożyk i Mega Laser!",
    skills: ["5 Mini-pocisków", "2 Średnie", "3x Nożyk", "MEGA LASER"],
    shortSkills: ["5 Mini", "2 Średnie", "3x Nożyk", "MEGA LASER"]
  },
  phoenix: {
    name: "🔮 Phoenix", cat: 7, hp: 115, speed: 10.2, cdBase: 4.0, supportOnly: true,
    color: 0x475569, head: 0x38bdf8,
    desc: "Mroczny uzdrowiciel z kosturem! Brak ataków — wskrzesza i potężnie leczy sojusznika.",
    skills: ["Wskrzeszenie", "Lecz: Ja+/Soj++", "Lecz: Ja++/Soj+", "Mega Leczenie Soj"],
    shortSkills: ["Wskrześ", "Ja+/Soj++", "Ja++/Soj+", "Max Soj"]
  },
  zoe: {
    name: "🌸 Zoe", cat: 2, hp: 105, speed: 9.0, cdBase: 4.8,
    color: 0xf472b6, head: 0xffffff,
    desc: "Hakerka! Dron prądowy, Hologram-wabik, Paraliż (6s) i Magnes na artefakty.",
    skills: ["Dron Prądowy", "Hologram", "Paraliż (6s)", "Magnes Artefaktów"],
    shortSkills: ["Dron", "Hologram", "Paraliż", "Magnes"]
  },
  hank: {
    name: "☀️ Hank", cat: 4, hp: 190, speed: 7.8, cdBase: 4.0, supportOnly: true,
    color: 0xf59e0b, head: 0xfef3c7,
    desc: "Najwięcej HP! Brak ataków — daje osłonę, pole 2x mniej dmg, odbicie pocisków i 2x moc!",
    skills: ["Osłona (5s)", "Pole 
