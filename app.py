from flask import Flask, render_template_string, send_from_directory

app = Flask(__name__)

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
        <select id="sel-agent" onchange="updateAgentUI()">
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
        <select id="sel-diff">
          <option value="peaceful">⭐ Peaceful (FF: OFF)</option>
          <option value="easy">⭐⭐ Easy (FF: OFF)</option>
          <option value="normal" selected>⭐⭐⭐ Normal (⚠️ Friendly Fire ON + Sojusznik)</option>
          <option value="hard">⭐⭐⭐⭐ Hard (+ Mega Bot & FF ON)</option>
          <option value="impossible">⭐⭐⭐⭐⭐ Impossible (3 Mega Boty & FF ON)</option>
        </select>
      </div>
      <div class="ctrl-box">
        <label>3. Wybierz Misję (1–12)</label>
        <select id="sel-mission">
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

const store = JSON.parse(localStorage.getItem("gadagents_3d_v2") || '{"ach":{},"battles":{},"walls":0}');
function saveStore() { localStorage.setItem("gadagents_3d_v2", JSON.stringify(store)); }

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
    skills: ["Osłona (5s)", "Pole 50% (10s)", "Odbicie (4s)", "2x Moc Soj (8s)"],
    shortSkills: ["Osłona", "Pole 50%", "Odbicie", "2x Moc"]
  },
  raven: {
    name: "🍂 Raven", cat: 5, hp: 85, speed: 12.2, cdBase: 4.0,
    color: 0x4f46e5, head: 0xc7d2fe,
    desc: "50% szans, że bot ją zignoruje! Strzała, Paląca strzała, Salwa 8 strzał i Fajerwerka.",
    skills: ["Strzał Strzałą", "Paląca Strzała", "Salwa 8 Strzał", "Fajerwerka"],
    shortSkills: ["Strzała", "Paląca", "8 Strzał", "Fajerw."]
  },
  bull: {
    name: "❄️ Bull", cat: 3, hp: 175, speed: 7.6, cdBase: 4.0,
    color: 0x06b6d4, head: 0xe0f2fe,
    desc: "Ogromne HP i obrażenia! Pięść, Ręka-Rakieta, Kopniak odrzucający i Bycza Szarża.",
    skills: ["Walnięcie Pięścią", "Ręka-Rakieta", "Kopniak", "Bycza Szarża"],
    shortSkills: ["Pięść", "Rakieta", "Kopniak", "Szarża"]
  }
};

function updateAgentUI() {
  const a = AGENTS[document.getElementById("sel-agent").value];
  document.getElementById("hero-desc").textContent = a.desc;
  a.skills.forEach((s, i) => { document.getElementById(`lbl-s${i}`).textContent = s; });
  a.shortSkills.forEach((s, i) => { document.getElementById(`tlbl-${i}`).textContent = s; });
}
updateAgentUI();

// ================= TABLET & FULLSCREEN MODE =================
const arenaFrame = document.getElementById("arena-frame");
const btnTabletMode = document.getElementById("btn-tablet-mode");
const isTouchDevice = ("ontouchstart" in window) || (navigator.maxTouchPoints > 0) || window.matchMedia("(pointer: coarse)").matches;
let tabletMode = isTouchDevice;

function applyTabletMode() {
  arenaFrame.classList.toggle("tablet-on", tabletMode);
  btnTabletMode.classList.toggle("active", tabletMode);
  btnTabletMode.textContent = tabletMode ? "📱 Tablet: WŁ" : "📱 Tablet: WYŁ";
}
function toggleTabletMode() {
  tabletMode = !tabletMode;
  applyTabletMode();
  showToast(tabletMode ? "📱 Włączono kontrolki dotykowe na tablet!" : "🖥️ Włączono tryb PC (mysz + klawiatura).");
}
applyTabletMode();

function updateRendererSize() {
  const w = mount.clientWidth || 1;
  const h = mount.clientHeight || 1;
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
  renderer.setSize(w, h);
}

function toggleFullscreen() {
  const fsBtn = document.getElementById("btn-fullscreen");
  const isNativeFs = document.fullscreenElement || document.webkitFullscreenElement;
  const isPseudoFs = arenaFrame.classList.contains("pseudo-fullscreen");

  if (isNativeFs) {
    if (document.exitFullscreen) document.exitFullscreen();
    else if (document.webkitExitFullscreen) document.webkitExitFullscreen();
    fsBtn.textContent = "⛶ Pełny ekran";
  } else if (isPseudoFs) {
    arenaFrame.classList.remove("pseudo-fullscreen");
    document.body.classList.remove("lock-scroll");
    fsBtn.textContent = "⛶ Pełny ekran";
  } else {
    if (arenaFrame.requestFullscreen) {
      arenaFrame.requestFullscreen().catch(() => {
        arenaFrame.classList.add("pseudo-fullscreen");
        document.body.classList.add("lock-scroll");
      });
    } else if (arenaFrame.webkitRequestFullscreen) {
      arenaFrame.webkitRequestFullscreen();
    } else {
      arenaFrame.classList.add("pseudo-fullscreen");
      document.body.classList.add("lock-scroll");
    }
    fsBtn.textContent = "✕ Wyjdź";
  }
  setTimeout(updateRendererSize, 120);
}
document.addEventListener("fullscreenchange", () => {
  const isFs = !!(document.fullscreenElement || document.webkitFullscreenElement);
  document.getElementById("btn-fullscreen").textContent = isFs ? "✕ Wyjdź" : "⛶ Pełny ekran";
  setTimeout(updateRendererSize, 100);
});
window.addEventListener("orientationchange", () => setTimeout(updateRendererSize, 200));

// ================= THREE.JS 3D SETUP =================
const mount = document.getElementById("three-mount");
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x090812);
scene.fog = new THREE.Fog(0x090812, 34, 70);

const camera = new THREE.PerspectiveCamera(45, mount.clientWidth / mount.clientHeight, 0.1, 120);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.setSize(mount.clientWidth, mount.clientHeight);
renderer.shadowMap.enabled = true;
mount.appendChild(renderer.domElement);

window.addEventListener("resize", updateRendererSize);

scene.add(new THREE.HemisphereLight(0xd8b4fe, 0x1e1b2e, 0.9));
const dirLight = new THREE.DirectionalLight(0xffffff, 0.95);
dirLight.position.set(14, 28, 16);
dirLight.castShadow = true;
scene.add(dirLight);

const ARENA_W = 42, ARENA_D = 30;
let worldGroup = new THREE.Group();
scene.add(worldGroup);

// Brawl-style ground aim cone
const aimGroup = new THREE.Group();
const aimGeo = new THREE.PlaneGeometry(0.68, 7.2);
aimGeo.rotateX(-Math.PI / 2);
aimGeo.translate(0, 0.06, 3.7);
const aimMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.45, side: THREE.DoubleSide });
const aimMesh = new THREE.Mesh(aimGeo, aimMat);
aimGroup.add(aimMesh);
scene.add(aimGroup);

const raycaster = new THREE.Raycaster();
const mouseNDC = new THREE.Vector2();
const groundPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
let aimAngle = 0;
let manualTouchAim = false;
let arenaAimPointerId = null;

// Mouse controls (desktop)
mount.addEventListener("pointermove", (e) => {
  if (e.pointerType === "mouse") {
    const rect = renderer.domElement.getBoundingClientRect();
    mouseNDC.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    mouseNDC.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    manualTouchAim = false;
  } else if (e.pointerId === arenaAimPointerId && state.player) {
    const rect = renderer.domElement.getBoundingClientRect();
    mouseNDC.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    mouseNDC.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(mouseNDC, camera);
    const pt = new THREE.Vector3();
    if (raycaster.ray.intersectPlane(groundPlane, pt)) {
      aimAngle = Math.atan2(pt.x - state.player.x, pt.z - state.player.z);
      manualTouchAim = true;
    }
  }
});
mount.addEventListener("pointerdown", (e) => {
  if (e.pointerType === "mouse") {
    if (e.button === 0) useAbility(0); // [Y]
    if (e.button === 2) useAbility(1); // [B]
  } else {
    arenaAimPointerId = e.pointerId;
    try { mount.setPointerCapture(e.pointerId); } catch (_) {}
    const rect = renderer.domElement.getBoundingClientRect();
    mouseNDC.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    mouseNDC.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    if (state.player) {
      raycaster.setFromCamera(mouseNDC, camera);
      const pt = new THREE.Vector3();
      if (raycaster.ray.intersectPlane(groundPlane, pt)) {
        aimAngle = Math.atan2(pt.x - state.player.x, pt.z - state.player.z);
        manualTouchAim = true;
      }
    }
  }
});
mount.addEventListener("pointerup", (e) => {
  if (e.pointerId === arenaAimPointerId) arenaAimPointerId = null;
});
mount.addEventListener("pointercancel", (e) => {
  if (e.pointerId === arenaAimPointerId) arenaAimPointerId = null;
});
mount.addEventListener("contextmenu", (e) => e.preventDefault());

// Keyboard controls (PC)
const keys = {};
window.addEventListener("keydown", (e) => {
  keys[e.code] = true;
  if (e.code === "KeyY") useAbility(0);
  if (e.code === "KeyB") useAbility(1);
  if (e.code === "KeyQ") useAbility(2); // [A]
  if (e.code === "KeyE") useAbility(3); // [X]
  if (e.code === "Space") { e.preventDefault(); triggerDodge("roll"); }   // [ZL]
  if (e.code === "KeyZ") triggerDodge("head");                           // [R]
  if (e.code === "KeyX") triggerDodge("torso");                          // [L]
  if (e.code === "KeyF") triggerInteract();
});
window.addEventListener("keyup", (e) => { keys[e.code] = false; });

// ================= MULTI-TOUCH CONTROLS LOGIC =================
const joyState = { pointerId: null, x: 0, z: 0 };
const joyZone = document.getElementById("joy-zone");
const joyBase = document.getElementById("joy-base");
const joyKnob = document.getElementById("joy-knob");
const JOY_MAX_R = 40;

function updateJoystickFromEvent(e) {
  const rect = joyBase.getBoundingClientRect();
  const cx = rect.left + rect.width / 2;
  const cy = rect.top + rect.height / 2;
  let dx = e.clientX - cx;
  let dy = e.clientY - cy;
  const dist = Math.hypot(dx, dy);
  if (dist > JOY_MAX_R) {
    dx = (dx / dist) * JOY_MAX_R;
    dy = (dy / dist) * JOY_MAX_R;
  }
  joyKnob.style.transform = `translate(calc(-50% + ${dx}px), calc(-50% + ${dy}px))`;
  const norm = Math.hypot(dx, dy) / JOY_MAX_R;
  if (norm < 0.14) {
    joyState.x = 0; joyState.z = 0;
  } else {
    joyState.x = dx / JOY_MAX_R;
    joyState.z = dy / JOY_MAX_R;
  }
}

function resetJoystick() {
  joyState.pointerId = null;
  joyState.x = 0; joyState.z = 0;
  joyKnob.style.transform = "translate(-50%, -50%)";
}

joyZone.addEventListener("pointerdown", (e) => {
  e.preventDefault();
  e.stopPropagation();
  joyState.pointerId = e.pointerId;
  try { joyZone.setPointerCapture(e.pointerId); } catch (_) {}
  updateJoystickFromEvent(e);
});
joyZone.addEventListener("pointermove", (e) => {
  if (e.pointerId !== joyState.pointerId) return;
  e.preventDefault();
  updateJoystickFromEvent(e);
});
joyZone.addEventListener("pointerup", (e) => {
  if (e.pointerId === joyState.pointerId) resetJoystick();
});
joyZone.addEventListener("pointercancel", (e) => {
  if (e.pointerId === joyState.pointerId) resetJoystick();
});

// Sneak toggle button [ZR]
let sneakToggle = false;
const tbtnSneak = document.getElementById("tbtn-sneak");
tbtnSneak.addEventListener("pointerdown", (e) => {
  e.preventDefault();
  e.stopPropagation();
  sneakToggle = !sneakToggle;
  tbtnSneak.classList.toggle("active", sneakToggle);
  if (state.player) spawnFloat(state.player.x, state.player.z, sneakToggle ? "🤫 Skradanie: WŁ" : "🏃 Skradanie: WYŁ", sneakToggle ? "#22c55e" : "#94a3b8");
});

// Interact button [F]
const tbtnInteract = document.getElementById("tbtn-interact");
tbtnInteract.addEventListener("pointerdown", (e) => {
  e.preventDefault();
  e.stopPropagation();
  triggerInteract();
});

// Dodge buttons [ZL], [R], [L]
document.getElementById("tbtn-zl").addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); triggerDodge("roll"); });
document.getElementById("tbtn-r").addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); triggerDodge("head"); });
document.getElementById("tbtn-l").addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); triggerDodge("torso"); });

// Auto-Aim helper for Brawl Stars quick tap on tablet
function autoAimNearestEnemy() {
  if (!state.player || state.enemies.length === 0) return;
  let nearest = null, best = Infinity;
  state.enemies.forEach(en => {
    const d = Math.hypot(en.x - state.player.x, en.z - state.player.z);
    if (d < best) { best = d; nearest = en; }
  });
  if (nearest) {
    aimAngle = Math.atan2(nearest.x - state.player.x, nearest.z - state.player.z);
    manualTouchAim = true;
  }
}

// Brawl Stars Touch Ability Buttons: Tap = Auto-Aim, Drag = Manual Aim
[0, 1, 2, 3].forEach((slot) => {
  const btn = document.getElementById(`tbtn-${slot}`);
  let activePid = null, sx = 0, sy = 0, dragged = false;

  btn.addEventListener("pointerdown", (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (activePid !== null) return;
    activePid = e.pointerId;
    sx = e.clientX; sy = e.clientY;
    dragged = false;
    try { btn.setPointerCapture(e.pointerId); } catch (_) {}
    btn.classList.add("aiming");
    aimMat.color.setHex(0xfacc15);
  });

  btn.addEventListener("pointermove", (e) => {
    if (e.pointerId !== activePid) return;
    e.preventDefault();
    const dx = e.clientX - sx;
    const dy = e.clientY - sy;
    const dist = Math.hypot(dx, dy);
    if (dist > 14) {
      dragged = true;
      aimAngle = Math.atan2(dx, dy);
      manualTouchAim = true;
      const clamp = Math.min(dist, 22);
      btn.style.transform = `translate(${(dx / dist) * clamp}px, ${(dy / dist) * clamp}px)`;
    }
  });

  function finishBtn(e, shouldFire) {
    if (e.pointerId !== activePid) return;
    activePid = null;
    btn.classList.remove("aiming");
    btn.style.transform = "";
    aimMat.color.setHex(0x38bdf8);
    if (shouldFire) {
      if (!dragged) autoAimNearestEnemy();
      useAbility(slot);
    }
  }

  btn.addEventListener("pointerup", (e) => { e.preventDefault(); finishBtn(e, true); });
  btn.addEventListener("pointercancel", (e) => finishBtn(e, false));
});

// ================= HELPERS & WORLD =================
function makeSignTexture(text, bg, fg) {
  const c = document.createElement("canvas");
  c.width = 256; c.height = 96;
  const ctx = c.getContext("2d");
  ctx.fillStyle = bg; ctx.fillRect(0, 0, 256, 96);
  ctx.strokeStyle = fg; ctx.lineWidth = 6; ctx.strokeRect(4, 4, 248, 88);
  ctx.fillStyle = fg; ctx.font = "bold 42px monospace";
  ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText(text, 128, 50);
  return new THREE.CanvasTexture(c);
}

function createBrawlerMesh(bodyColor, headColor, ringColor, scale = 1, isSnake = false) {
  const g = new THREE.Group();
  const ring = new THREE.Mesh(
    new THREE.RingGeometry(0.75 * scale, 1.02 * scale, 24),
    new THREE.MeshBasicMaterial({ color: ringColor, side: THREE.DoubleSide })
  );
  ring.rotation.x = -Math.PI / 2;
  ring.position.y = 0.04;
  g.add(ring);

  const body = new THREE.Mesh(
    new THREE.CylinderGeometry(0.55 * scale, 0.65 * scale, 1.25 * scale, 14),
    new THREE.MeshStandardMaterial({ color: bodyColor, roughness: 0.4 })
  );
  body.position.y = 0.7 * scale;
  body.castShadow = true;
  g.add(body);

  if (isSnake) {
    [-0.65, 0, 0.65].forEach((ox, idx) => {
      const sh = new THREE.Mesh(
        new THREE.BoxGeometry(0.55 * scale, 0.6 * scale, 0.75 * scale),
        new THREE.MeshStandardMaterial({ color: idx === 1 ? 0xfacc15 : 0x22c55e })
      );
      sh.position.set(ox * scale, (1.65 + (idx === 1 ? 0.25 : 0)) * scale, 0.25 * scale);
      g.add(sh);
    });
  } else {
    const head = new THREE.Mesh(
      new THREE.BoxGeometry(0.85 * scale, 0.75 * scale, 0.85 * scale),
      new THREE.MeshStandardMaterial({ color: headColor, roughness: 0.3 })
    );
    head.position.y = 1.65 * scale;
    head.castShadow = true;
    g.add(head);

    const visor = new THREE.Mesh(
      new THREE.BoxGeometry(0.72 * scale, 0.24 * scale, 0.15 * scale),
      new THREE.MeshBasicMaterial({ color: 0x111111 })
    );
    visor.position.set(0, 1.68 * scale, 0.42 * scale);
    g.add(visor);
  }

  const shield = new THREE.Mesh(
    new THREE.SphereGeometry(1.5 * scale, 18, 14),
    new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.32, wireframe: true })
  );
  shield.position.y = 1.0 * scale;
  shield.visible = false;
  g.add(shield);
  g.userData.shield = shield;
  return g;
}

const MISSIONS = {
  1:  { name: "Sejf Treningowy", floor: 0x1e293b, wall: 0x475569, boss: null },
  2:  { name: "Opuszczony Magazyn", floor: 0x292524, wall: 0x57534e, boss: null },
  3:  { name: "Tajne Lab U&U", floor: 0x2e1065, wall: 0x6b21a8, boss: "wynalazca" },
  4:  { name: "Park Robo-Land", floor: 0x3f1d38, wall: 0xbe185d, boss: null },
  5:  { name: "Tajne Akwarium (7-3-2-1-1)", floor: 0x0c4a6e, wall: 0x0284c7, boss: null },
  6:  { name: "Zatopiona Stacja", floor: 0x083344, wall: 0x0e7490, boss: "kraken" },
  7:  { name: "Nawiedzony Sklep", floor: 0x1e1b4b, wall: 0x4338ca, boss: null },
  8:  { name: "Ośnieżona Forteca", floor: 0x1e3a5f, wall: 0xbae6fd, boss: null },
  9:  { name: "Bunkier Broni 73211", floor: 0x27272a, wall: 0xdc2626, boss: "megagun" },
  10: { name: "Polowanie na Cień", floor: 0x18181b, wall: 0x52525b, boss: null },
  11: { name: "Fabryka Klonów", floor: 0x31102f, wall: 0xa21caf, boss: null },
  12: { name: "Serwerownia Finałowa", floor: 0x1c0a0a, wall: 0xef4444, boss: "snaekle" }
};

let state = {
  running: false, mission: 1, diff: "normal", agentKey: "botbot",
  player: null, ally: null, decoy: null,
  enemies: [], bullets: [], grenades: [], smokes: [], obstacles: [],
  wallPlaque: null, safeChest: null,
  cds: [0, 0, 0, 0],
  recentAttacks: [],
  buffs: { invuln: 0, allyInvuln: 0, teamHalfDmg: 0, reflect: 0, allyDoubleDmg: 0, headDodge: 0, torsoDodge: 0, dash: 0, slow: 0 },
  shake: 0
};

function spawnFloat(x, z, text, color = "#fff") {
  const v = new THREE.Vector3(x, 2.3, z).project(camera);
  const el = document.createElement("div");
  el.className = "float-txt";
  el.style.color = color;
  el.style.left = `${(v.x * 0.5 + 0.5) * mount.clientWidth}px`;
  el.style.top = `${(-v.y * 0.5 + 0.5) * mount.clientHeight}px`;
  el.textContent = text;
  document.getElementById("float-layer").appendChild(el);
  let t = 0;
  const iv = setInterval(() => {
    t += 0.05;
    el.style.transform = `translate(-50%, ${-50 - t * 45}%)`;
    el.style.opacity = `${1 - t}`;
    if (t >= 1) { clearInterval(iv); el.remove(); }
  }, 30);
}

function addObstacle(x, z, w, d, color) {
  const mesh = new THREE.Mesh(
    new THREE.BoxGeometry(w, 2.2, d),
    new THREE.MeshStandardMaterial({ color, roughness: 0.6 })
  );
  mesh.position.set(x, 1.1, z);
  mesh.castShadow = true; mesh.receiveShadow = true;
  worldGroup.add(mesh);
  state.obstacles.push({ x, z, hw: w / 2 + 0.65, hd: d / 2 + 0.65 });
}

function addEnemy(type, x, z) {
  const cfg = {
    mini:      { name: "Mini-bocik",   hp: 40,  speed: 6.0, scale: 0.72, color: 0xf97316, head: 0xfed7aa, rate: 2.8, dmg: 8 },
    turret:    { name: "Działko",      hp: 65,  speed: 0,   scale: 0.88, color: 0x64748b, head: 0xef4444, rate: 2.4, dmg: 11 },
    normal:    { name: "Normalny Bot", hp: 85,  speed: 4.8, scale: 1.0,  color: 0xef4444, head: 0xfca5a5, rate: 3.0, dmg: 14 },
    knife:     { name: "Nożyk",        hp: 60,  speed: 8.8, scale: 0.85, color: 0xe11d48, head: 0x111827, rate: 1.2, dmg: 15, melee: true },
    miniknife: { name: "Mini-nożyk",   hp: 35,  speed: 10.5,scale: 0.65, color: 0xf43f5e, head: 0x1f2937, rate: 1.0, dmg: 10, melee: true },
    cannon:    { name: "Działo Robot", hp: 145, speed: 3.1, scale: 1.25, color: 0x991b1b, head: 0xfacc15, rate: 3.0, dmg: 25 },
    megabot:   { name: "MEGA BOT",     hp: 340, speed: 2.5, scale: 1.85, color: 0x7f1d1d, head: 0xfef08a, rate: 7.0, dmg: 42, laser: true },
    wynalazca: { name: "👑 BOSS: Wynalazca", hp: 420, speed: 4.2, scale: 1.45, color: 0x22c55e, head: 0xffffff, rate: 2.5, dmg: 18, boss: true },
    kraken:    { name: "👑 BOSS: Kraken-Bot", hp: 560, speed: 2.4, scale: 1.8, color: 0x0284c7, head: 0x38bdf8, rate: 2.2, dmg: 20, boss: true },
    megagun:   { name: "👑 BOSS: Karabin 73211", hp: 640, speed: 2.2, scale: 1.95, color: 0xdc2626, head: 0xfacc15, rate: 0.35, dmg: 12, boss: true, mag73211: true },
    snaekle:   { name: "👑 FINAŁ: Snaekle", hp: 820, speed: 3.8, scale: 2.0, color: 0x15803d, head: 0xfacc15, rate: 1.8, dmg: 24, boss: true, snake: true }
  }[type];

  const mesh = createBrawlerMesh(cfg.color, cfg.head, 0xef4444, cfg.scale, !!cfg.snake);
  mesh.position.set(x, 0, z);
  worldGroup.add(mesh);

  state.enemies.push({
    type, ...cfg, maxHp: cfg.hp, x, z, mesh,
    shootCd: 1.2 + Math.random() * 1.5,
    frozen: 0, burn: 0,
    magAmmo: 14, reloadTimer: 0
  });
}

function startMission() {
  document.getElementById("overlay-screen").classList.remove("open");
  while (worldGroup.children.length > 0) worldGroup.remove(worldGroup.children[0]);

  state.mission = parseInt(document.getElementById("sel-mission").value);
  state.diff = document.getElementById("sel-diff").value;
  state.agentKey = document.getElementById("sel-agent").value;
  const ag = AGENTS[state.agentKey];
  const mInfo = MISSIONS[state.mission];

  state.enemies = []; state.bullets = []; state.grenades = [];
  state.smokes = []; state.obstacles = []; state.decoy = null;
  state.cds = [0, 0, 0, 0]; state.recentAttacks = [];
  sneakToggle = false;
  tbtnSneak.classList.remove("active");
  resetJoystick();
  Object.keys(state.buffs).forEach(k => state.buffs[k] = 0);

  const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(ARENA_W, ARENA_D),
    new THREE.MeshStandardMaterial({ color: mInfo.floor, roughness: 0.85 })
  );
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true;
  worldGroup.add(floor);

  const gridHelper = new THREE.GridHelper(ARENA_W, 21, 0xffffff, 0xffffff);
  gridHelper.material.opacity = 0.06; gridHelper.material.transparent = true;
  worldGroup.add(gridHelper);

  const wallMat = new THREE.MeshStandardMaterial({ color: mInfo.wall, roughness: 0.5 });
  const nWall = new THREE.Mesh(new THREE.BoxGeometry(ARENA_W + 2, 3, 1.5), wallMat);
  nWall.position.set(0, 1.5, -ARENA_D / 2 - 0.75); worldGroup.add(nWall);
  const sWall = new THREE.Mesh(new THREE.BoxGeometry(ARENA_W + 2, 3, 1.5), wallMat);
  sWall.position.set(0, 1.5, ARENA_D / 2 + 0.75); worldGroup.add(sWall);
  const wWall = new THREE.Mesh(new THREE.BoxGeometry(1.5, 3, ARENA_D), wallMat);
  wWall.position.set(-ARENA_W / 2 - 0.75, 1.5, 0); worldGroup.add(wWall);
  const eWall = new THREE.Mesh(new THREE.BoxGeometry(1.5, 3, ARENA_D), wallMat);
  eWall.position.set(ARENA_W / 2 + 0.75, 1.5, 0); worldGroup.add(eWall);

  addObstacle(-9, -4, 3.2, 3.2, mInfo.wall);
  addObstacle(9, -4, 3.2, 3.2, mInfo.wall);
  addObstacle(-8, 5, 3.2, 2.5, mInfo.wall);
  addObstacle(8, 5, 3.2, 2.5, mInfo.wall);

  const plaqueX = (Math.random() - 0.5) * 24;
  const plaque = new THREE.Mesh(
    new THREE.BoxGeometry(3.2, 1.2, 0.3),
    new THREE.MeshBasicMaterial({ map: makeSignTexture("73211", "#1e1b4b", "#facc15") })
  );
  plaque.position.set(plaqueX, 1.6, -ARENA_D / 2 + 0.15);
  worldGroup.add(plaque);
  state.wallPlaque = { x: plaqueX, z: -ARENA_D / 2 + 1.2, found: false };

  state.safeChest = null;
  if (state.mission === 1) {
    const chest = new THREE.Mesh(
      new THREE.BoxGeometry(2.2, 1.5, 1.6),
      new THREE.MeshStandardMaterial({ color: 0xfacc15, metalness: 0.6, roughness: 0.3 })
    );
    chest.position.set(0, 0.75, -10.5);
    worldGroup.add(chest);
    state.safeChest = { x: 0, z: -10.5, opened: false, mesh: chest };
  }

  const pMesh = createBrawlerMesh(ag.color, ag.head, 0x22c55e, 1.0);
  pMesh.position.set(0, 0, 10);
  worldGroup.add(pMesh);
  state.player = { x: 0, z: 10, hp: ag.hp, maxHp: ag.hp, mesh: pMesh };
  aimAngle = Math.PI; // face north at start

  const ffOn = ["normal", "hard", "impossible"].includes(state.diff);
  document.getElementById("hud-ff").textContent = ffOn ? "FF: 🔴 ON" : "FF: 🟢 OFF";
  document.getElementById("hud-ff").style.color = ffOn ? "#fca5a5" : "#86efac";

  state.ally = null;
  if (ffOn || ag.supportOnly) {
    const aMesh = createBrawlerMesh(0x38bdf8, 0xffffff, 0x38bdf8, 0.95);
    aMesh.position.set(-3.5, 0, 10.5);
    worldGroup.add(aMesh);
    state.ally = { x: -3.5, z: 10.5, hp: 130, maxHp: 130, downed: false, shootCd: 1.0, mesh: aMesh };
    document.getElementById("ally-hud").classList.add("show");
  } else {
    document.getElementById("ally-hud").classList.remove("show");
  }

  if (state.mission === 5) {
    for (let i = 0; i < 7; i++) addEnemy("turret", -15 + i * 5, -9);
    for (let i = 0; i < 3; i++) addEnemy("miniknife", -6 + i * 6, -4);
    addEnemy("normal", -5, -1); addEnemy("normal", 5, -1);
    addEnemy("knife", 0, -2);
    addEnemy("cannon", 0, -11);
  } else {
    const mult = { peaceful: 0.6, easy: 0.85, normal: 1.0, hard: 1.25, impossible: 1.5 }[state.diff];
    const count = Math.max(3, Math.round((4 + state.mission * 0.6) * mult));
    for (let i = 0; i < count; i++) {
      const ex = (Math.random() - 0.5) * 32;
      const ez = -11 + Math.random() * 11;
      const pool = state.diff === "peaceful" ? ["mini", "turret"] :
                   state.diff === "easy" ? ["mini", "turret", "normal"] :
                   ["normal", "knife", "miniknife", "cannon"];
      addEnemy(pool[i % pool.length], ex, ez);
    }
    if (state.diff === "hard" || state.mission === 8) addEnemy("megabot", 0, -9);
    if (state.diff === "impossible" || state.mission === 11) {
      addEnemy("megabot", -8, -9); addEnemy("megabot", 8, -9);
      if (state.mission === 12) addEnemy("megabot", 0, -7);
    }
  }

  if (mInfo.boss) addEnemy(mInfo.boss, 0, -10.5);

  document.getElementById("hud-mission").textContent = `Misja ${state.mission}: ${mInfo.name}`;
  document.getElementById("hud-hero-name").textContent = ag.name;
  state.running = true;
  showToast(`Start: Misja ${state.mission} • ${ffOn ? "⚠️ Friendly Fire ON!" : "Friendly Fire OFF"}`);
}

// ================= COMBAT & ABILITIES =================
function canUseAbility(slot) {
  if (!state.running || !state.player) return false;
  if (state.cds[slot] > 0) {
    spawnFloat(state.player.x, state.player.z, `Odnawianie (${state.cds[slot].toFixed(1)}s)`, "#94a3b8");
    return false;
  }
  const now = performance.now() / 1000;
  state.recentAttacks = state.recentAttacks.filter(t => now - t < 3.0);
  if (state.recentAttacks.length >= 2) {
    spawnFloat(state.player.x, state.player.z, "⚠️ LIMIT: Max 2 ataki / 3s!", "#facc15");
    return false;
  }
  state.recentAttacks.push(now);
  state.cds[slot] = AGENTS[state.agentKey].cdBase;
  return true;
}

function fireBullet(x, z, angle, speed, dmg, friendly, color = 0x38bdf8, radius = 0.28, burn = false, firework = false, homing = false) {
  const mesh = new THREE.Mesh(
    new THREE.SphereGeometry(radius, 10, 10),
    new THREE.MeshBasicMaterial({ color })
  );
  mesh.position.set(x, 1.0, z);
  worldGroup.add(mesh);
  state.bullets.push({ x, z, vx: Math.sin(angle) * speed, vz: Math.cos(angle) * speed, speed, dmg, friendly, mesh, life: 2.2, burn, firework, homing });
}

function triggerDodge(type) {
  if (!state.running || !state.player) return;
  if (type === "roll") {
    state.buffs.dash = 0.25;
    spawnFloat(state.player.x, state.player.z, "🌀 Turlanie [ZL]", "#38bdf8");
  } else if (type === "head") {
    state.buffs.headDodge = 1.6;
    spawnFloat(state.player.x, state.player.z, "🦆 Unik Głowa [R]", "#facc15");
  } else if (type === "torso") {
    state.buffs.torsoDodge = 1.6;
    spawnFloat(state.player.x, state.player.z, "↔️ Unik Tułów [L]", "#facc15");
  }
}

function useAbility(slot) {
  if (!canUseAbility(slot)) return;
  const p = state.player;
  const k = state.agentKey;

  if (k === "botbot") {
    if (slot === 0) {
      for (let i = 0; i < 5; i++) {
        setTimeout(() => {
          if (!state.running || !state.player) return;
          fireBullet(state.player.x, state.player.z, aimAngle + (Math.random() - 0.5) * 0.14, 24, 15, true, 0xc084fc, 0.22);
        }, i * 85);
      }
    } else if (slot === 1) {
      fireBullet(p.x, p.z, aimAngle - 0.08, 19, 32, true, 0x38bdf8, 0.42);
      fireBullet(p.x, p.z, aimAngle + 0.08, 19, 32, true, 0x38bdf8, 0.42);
    } else if (slot === 2) {
      spawnFloat(p.x, p.z, "⚔️ 3x CIĘCIE NOŻYKIEM!", "#facc15");
      state.enemies.slice().forEach(e => {
        if (Math.hypot(e.x - p.x, e.z - p.z) < 4.5) damageEnemy(e, 75);
      });
    } else if (slot === 3) {
      spawnFloat(p.x, p.z, "⚡ MEGA LASER!", "#ef4444");
      state.shake = 0.35;
      const beam = new THREE.Mesh(
        new THREE.BoxGeometry(1.1, 0.6, 26),
        new THREE.MeshBasicMaterial({ color: 0xe879f9 })
      );
      beam.position.set(p.x + Math.sin(aimAngle) * 13, 1.0, p.z + Math.cos(aimAngle) * 13);
      beam.rotation.y = aimAngle;
      worldGroup.add(beam);
      setTimeout(() => worldGroup.remove(beam), 260);
      const dx = Math.sin(aimAngle), dz = Math.cos(aimAngle);
      state.enemies.slice().forEach(e => {
        const rx = e.x - p.x, rz = e.z - p.z;
        const proj = rx * dx + rz * dz;
        const perp = Math.abs(rx * dz - rz * dx);
        if (proj > 0 && proj < 26 && perp < 1.8) damageEnemy(e, 140);
      });
    }
  } else if (k === "lance") {
    if (slot === 0) {
      const gm = new THREE.Mesh(new THREE.SphereGeometry(0.35, 10, 10), new THREE.MeshBasicMaterial({ color: 0xef4444 }));
      const gx = Math.max(-19, Math.min(19, p.x + Math.sin(aimAngle) * 7));
      const gz = Math.max(-13, Math.min(13, p.z + Math.cos(aimAngle) * 7));
      gm.position.set(gx, 0.4, gz); worldGroup.add(gm);
      state.grenades.push({ x: gx, z: gz, timer: 3.0, mesh: gm });
      spawnFloat(gx, gz, "💣 Granat (3s)", "#ef4444");
    } else if (slot === 1) {
      const sm = new THREE.Mesh(new THREE.CylinderGeometry(3.8, 3.8, 1.8, 18), new THREE.MeshBasicMaterial({ color: 0x94a3b8, transparent: true, opacity: 0.35 }));
      sm.position.set(p.x, 0.9, p.z); worldGroup.add(sm);
      state.smokes.push({ x: p.x, z: p.z, timer: 8.0, mesh: sm });
      spawnFloat(p.x, p.z, "💨 Dym (8s ukrycia)", "#e2e8f0");
    } else if (slot === 2) {
      let target = null, best = 999;
      state.enemies.forEach(e => {
        const d = Math.hypot(e.x - p.x, e.z - p.z);
        if (d < best) { best = d; target = e; }
      });
      if (target) {
        spawnFloat(target.x, target.z, "⚡ MAŁY LASER!", "#38bdf8");
        damageEnemy(target, target.boss ? 130 : 9999);
      }
    } else if (slot === 3) {
      state.buffs.invuln = 4.0;
      spawnFloat(p.x, p.z, "🛡️ TARCZA (4s)", "#38bdf8");
    }
  } else if (k === "phoenix") {
    const al = state.ally;
    if (slot === 0) {
      if (al && al.downed) {
        al.downed = false; al.hp = al.maxHp;
        spawnFloat(al.x, al.z, "✨ WSKRZESZONY!", "#22c55e");
      } else {
        spawnFloat(p.x, p.z, "Sojusznik żyje!", "#94a3b8");
      }
    } else if (slot === 1) {
      p.hp = Math.min(p.maxHp, p.hp + 20);
      if (al && !al.downed) al.hp = Math.min(al.maxHp, al.hp + 75);
      spawnFloat(p.x, p.z, "💚 +20 Ja / +75 Soj", "#22c55e");
    } else if (slot === 2) {
      p.hp = Math.min(p.maxHp, p.hp + 75);
      if (al && !al.downed) al.hp = Math.min(al.maxHp, al.hp + 20);
      spawnFloat(p.x, p.z, "💚 +75 Ja / +20 Soj", "#22c55e");
    } else if (slot === 3) {
      if (al && !al.downed) al.hp = al.maxHp;
      spawnFloat(p.x, p.z, "🌟 MAX LECZENIE SOJUSZNIKA!", "#facc15");
    }
  } else if (k === "zoe") {
    if (slot === 0) {
      let target = null, best = Infinity;
      state.enemies.forEach(e => {
        const d = Math.hypot(e.x - p.x, e.z - p.z);
        if (d < best) { best = d; target = e; }
      });
      if (target) {
        spawnFloat(target.x, target.z, "⚡ DRON PRĄDOWY!", "#f472b6");
        damageEnemy(target, 95);
      }
    } else if (slot === 1) {
      if (state.decoy) worldGroup.remove(state.decoy.mesh);
      const dm = createBrawlerMesh(0xf472b6, 0xffffff, 0xfacc15, 0.95);
      const dx = Math.max(-19, Math.min(19, p.x + Math.sin(aimAngle) * 2.5));
      const dz = Math.max(-13, Math.min(13, p.z + Math.cos(aimAngle) * 2.5));
      dm.position.set(dx, 0, dz); worldGroup.add(dm);
      state.decoy = { x: dx, z: dz, timer: 7.0, mesh: dm };
      spawnFloat(dx, dz, "👥 Hologram (7s)", "#f472b6");
    } else if (slot === 2) {
      state.enemies.forEach(e => {
        if (Math.hypot(e.x - p.x, e.z - p.z) < 11) { e.frozen = 6.0; spawnFloat(e.x, e.z, "❄️ PARALIŻ 6s", "#38bdf8"); }
      });
    } else if (slot === 3) {
      spawnFloat(p.x, p.z, "🧲 MAGNES ARTEFAKTÓW!", "#facc15");
      triggerInteract(true);
    }
  } else if (k === "bull") {
    if (slot === 0) {
      spawnFloat(p.x, p.z, "👊 WALNIĘCIE PIĘŚCIĄ!", "#06b6d4");
      state.enemies.slice().forEach(e => { if (Math.hypot(e.x - p.x, e.z - p.z) < 4.2) damageEnemy(e, 95); });
    } else if (slot === 1) {
      fireBullet(p.x, p.z, aimAngle, 16, 85, true, 0xf97316, 0.5, false, true, true);
    } else if (slot === 2) {
      spawnFloat(p.x, p.z, "🦶 KOPNIAK!", "#facc15");
      state.enemies.slice().forEach(e => {
        const d = Math.hypot(e.x - p.x, e.z - p.z);
        if (d < 4.8) {
          damageEnemy(e, 55);
          e.x = Math.max(-19, Math.min(19, e.x + ((e.x - p.x) / (d || 1)) * 6));
          e.z = Math.max(-13, Math.min(13, e.z + ((e.z - p.z) / (d || 1)) * 6));
        }
      });
    } else if (slot === 3) {
      spawnFloat(p.x, p.z, "🐂 BYCZA SZARŻA!", "#ef4444");
      p.x = Math.max(-19, Math.min(19, p.x + Math.sin(aimAngle) * 8));
      p.z = Math.max(-13, Math.min(13, p.z + Math.cos(aimAngle) * 8));
      state.enemies.slice().forEach(e => { if (Math.hypot(e.x - p.x, e.z - p.z) < 4.5) damageEnemy(e, 110); });
    }
  } else if (k === "raven") {
    if (slot === 0) {
      fireBullet(p.x, p.z, aimAngle, 26, 48, true, 0x818cf8, 0.24);
    } else if (slot === 1) {
      fireBullet(p.x, p.z, aimAngle, 24, 35, true, 0xf97316, 0.3, true);
    } else if (slot === 2) {
      for (let i = 0; i < 8; i++) fireBullet(p.x, p.z, (Math.PI * 2 / 8) * i, 22, 42, true, 0xa855f7, 0.25);
    } else if (slot === 3) {
      fireBullet(p.x, p.z, aimAngle, 20, 75, true, 0xfacc15, 0.45, false, true);
    }
  } else if (k === "hank") {
    if (slot === 0) {
      state.buffs.allyInvuln = 5.0;
      spawnFloat(p.x, p.z, "🛡️ OSŁONA SOJUSZNIKA (5s)", "#f59e0b");
    } else if (slot === 1) {
      state.buffs.teamHalfDmg = 10.0;
      spawnFloat(p.x, p.z, "🔰 POLE OCHRONNE 50% (10s)", "#38bdf8");
    } else if (slot === 2) {
      state.buffs.reflect = 4.0;
      spawnFloat(p.x, p.z, "🪞 ODBICIE POCISKÓW (4s)", "#facc15");
    } else if (slot === 3) {
      state.buffs.allyDoubleDmg = 8.0;
      spawnFloat(p.x, p.z, "🔥 2x MOC SOJUSZNIKA (8s)", "#ef4444");
    }
  }
}

function triggerInteract(remote = false) {
  if (!state.running || !state.player) return;
  const p = state.player;
  if (state.safeChest && !state.safeChest.opened && (remote || Math.hypot(p.x - state.safeChest.x, p.z - state.safeChest.z) < 4.5)) {
    state.safeChest.opened = true;
    state.safeChest.mesh.material.color.setHex(0x22c55e);
    spawnFloat(state.safeChest.x, state.safeChest.z, "🪙💵🧾 Węży Wazon (73211)!", "#facc15");
    unlockAch(8, 0);
  }
  if (state.wallPlaque && !state.wallPlaque.found && (remote || Math.hypot(p.x - state.wallPlaque.x, p.z - state.wallPlaque.z) < 4.5)) {
    state.wallPlaque.found = true;
    store.walls = (store.walls || 0) + 1;
    saveStore();
    spawnFloat(state.wallPlaque.x, state.wallPlaque.z, "🖊️ Odkryto grawer 73211!", "#facc15");
    if (store.walls >= 1) unlockAch(9, 0);
    if (store.walls >= 2) unlockAch(9, 1);
    if (store.walls >= 3) unlockAch(9, 2);
    if (state.mission === 5) unlockAch(8, 1);
  }
}

function damageEnemy(e, dmg) {
  if (e.mag73211 && e.reloadTimer <= 0) {
    spawnFloat(e.x, e.z, "🛡️ TARCZA! Czekaj na przeładowanie!", "#38bdf8");
    return;
  }
  e.hp -= dmg;
  if (dmg >= 1) spawnFloat(e.x, e.z, `-${Math.round(dmg)}`, "#facc15");
  if (e.hp <= 0) {
    worldGroup.remove(e.mesh);
    state.enemies = state.enemies.filter(item => item !== e);
  }
}

function damagePlayer(dmg, isHeadshot = false) {
  if (state.buffs.invuln > 0 || state.buffs.dash > 0) return;
  if (isHeadshot && state.buffs.headDodge > 0) { spawnFloat(state.player.x, state.player.z, "UNIK GŁOWA!", "#22c55e"); return; }
  if (!isHeadshot && state.buffs.torsoDodge > 0) { spawnFloat(state.player.x, state.player.z, "UNIK TUŁÓW!", "#22c55e"); return; }
  if (state.buffs.teamHalfDmg > 0) dmg *= 0.5;
  state.player.hp -= dmg;
  spawnFloat(state.player.x, state.player.z, `-${Math.round(dmg)} HP`, "#ef4444");
  if (state.player.hp <= 0) {
    state.running = false;
    resetJoystick();
    document.getElementById("overlay-content").innerHTML = `
      <h3>💀 ZOSTAŁEŚ POKONANY!</h3>
      <p style="margin-bottom:1rem;">Używaj osłon 3D, uników (Turlanie / Głowa / Tułów) i pilnuj limitu 2 ataków na 3 sekundy!</p>
      <button class="btn-launch" onclick="startMission()">🔄 Spróbuj ponownie</button>
    `;
    document.getElementById("overlay-screen").classList.add("open");
  }
}

function handleMissionWin() {
  state.running = false;
  resetJoystick();
  const ag = AGENTS[state.agentKey];
  store.battles[state.agentKey] = (store.battles[state.agentKey] || 0) + 1;
  const bCount = store.battles[state.agentKey];
  if (bCount >= 2) unlockAch(ag.cat, 0);
  if (bCount >= 4) unlockAch(ag.cat, 1);
  if (bCount >= 6) unlockAch(ag.cat, 2);
  if (state.mission >= 4) unlockAch(0, 0);
  if (state.mission >= 8) unlockAch(0, 1);
  if (state.mission >= 12) unlockAch(0, 2);
  saveStore();

  if (state.mission === 12) {
    document.getElementById("overlay-content").innerHTML = `
      <h3>🐍 FINAŁ: POKONANO SNAEKLE'A!</h3>
      <div class="line"><strong>Agent:</strong> "This is the end for you! Any last words?"</div>
      <div class="line snake"><strong>Snaekle:</strong> "Seven million three thousand two hundred and eleven—that’s how much I won in the lottery, which allowed me to take control of the entire Gadagents..."</div>
      <button class="btn-stab" onclick="finishSnaekleCutscene()">🗡️ Wbij sztylet w szyję!</button>
    `;
  } else {
    document.getElementById("overlay-content").innerHTML = `
      <h3>🏆 MISJA ${state.mission} UKOŃCZONA!</h3>
      <p style="margin-bottom:1rem;">Świetna robota! Możesz teraz przejść do kolejnej misji.</p>
      <button class="btn-launch" onclick="nextMission()">▶ Następna Misja</button>
    `;
  }
  document.getElementById("overlay-screen").classList.add("open");
}

function finishSnaekleCutscene() {
  unlockAch(8, 2);
  document.getElementById("overlay-content").innerHTML = `
    <h3>🎉 GRATULACJE! CAŁA KAMPANIA GADAGENTS UKOŃCZONA!</h3>
    <p style="margin-bottom:1rem;">Snaekle pokonany, a sekret wygranej <strong>7 003 211 $</strong> w loterii wyszedł na jaw!</p>
    <button class="btn-launch" onclick="startMission()">🔄 Zagraj ponownie</button>
  `;
}

function nextMission() {
  const sel = document.getElementById("sel-mission");
  sel.value = Math.min(12, parseInt(sel.value) + 1);
  startMission();
}

// ================= MAIN 3D LOOP =================
let lastTime = performance.now();
function animate(now) {
  requestAnimationFrame(animate);
  const dt = Math.min(0.05, (now - lastTime) / 1000);
  lastTime = now;

  if (state.running && state.player) {
    const p = state.player;
    const ag = AGENTS[state.agentKey];
    const nowSec = now / 1000;

    // Attack limit counter (max 2 in 3s)
    state.recentAttacks = state.recentAttacks.filter(t => nowSec - t < 3.0);
    const leftAtk = Math.max(0, 2 - state.recentAttacks.length);
    document.getElementById("hud-atk-limit").textContent = `⚡ Ataki: ${leftAtk} / 2`;
    document.getElementById("hud-atk-limit").style.color = leftAtk === 0 ? "#fca5a5" : "#facc15";

    // Cooldowns on both PC and Tablet buttons
    for (let i = 0; i < 4; i++) {
      state.cds[i] = Math.max(0, state.cds[i] - dt);
      const onCd = state.cds[i] > 0;
      document.getElementById(`btn-s${i}`).classList.toggle("cd", onCd);
      const tbtn = document.getElementById(`tbtn-${i}`);
      const tcd = document.getElementById(`tcd-${i}`);
      tbtn.classList.toggle("cd", onCd);
      tcd.textContent = onCd ? `${state.cds[i].toFixed(1)}` : "";
    }
    Object.keys(state.buffs).forEach(k => state.buffs[k] = Math.max(0, state.buffs[k] - dt));

    // Aim raycast (PC mouse only if not manually aiming with touch)
    if (!tabletMode && !manualTouchAim) {
      raycaster.setFromCamera(mouseNDC, camera);
      const hitPt = new THREE.Vector3();
      if (raycaster.ray.intersectPlane(groundPlane, hitPt)) {
        aimAngle = Math.atan2(hitPt.x - p.x, hitPt.z - p.z);
      }
    }

    // Player movement: Keyboard OR Virtual Joystick
    let mx = 0, mz = 0;
    if (keys["KeyW"] || keys["ArrowUp"]) mz -= 1;
    if (keys["KeyS"] || keys["ArrowDown"]) mz += 1;
    if (keys["KeyA"] || keys["ArrowLeft"]) mx -= 1;
    if (keys["KeyD"] || keys["ArrowRight"]) mx += 1;

    if (joyState.x !== 0 || joyState.z !== 0) {
      mx = joyState.x;
      mz = joyState.z;
    } else if (mx === 0 && mz === 0 && state.buffs.dash > 0) {
      // If tapping roll [ZL] without moving, roll forward along aimAngle!
      mx = Math.sin(aimAngle);
      mz = Math.cos(aimAngle);
    }

    const isSneaking = !!(keys["ShiftLeft"] || keys["ShiftRight"] || sneakToggle);
    if (mx !== 0 || mz !== 0) {
      const len = Math.max(1, Math.hypot(mx, mz));
      const sneak = isSneaking ? 0.55 : 1.0;
      const dashMult = state.buffs.dash > 0 ? 2.4 : 1.0;
      const slowMult = state.buffs.slow > 0 ? 0.55 : 1.0;
      const spd = ag.speed * sneak * dashMult * slowMult * dt;
      const nx = Math.max(-19.5, Math.min(19.5, p.x + (mx / len) * spd));
      const nz = Math.max(-13.5, Math.min(13.5, p.z + (mz / len) * spd));
      const blocked = state.obstacles.some(o => Math.abs(nx - o.x) < o.hw && Math.abs(nz - o.z) < o.hd);
      if (!blocked) { p.x = nx; p.z = nz; }
    }

    p.mesh.position.set(p.x, 0, p.z);
    p.mesh.rotation.y = aimAngle;
    p.mesh.userData.shield.visible = state.buffs.invuln > 0 || state.buffs.reflect > 0;
    aimGroup.position.set(p.x, 0, p.z);
    aimGroup.rotation.y = aimAngle;

    // Highlight [F] button on tablet when near Safe Chest or 73211 Plaque
    const nearChest = state.safeChest && !state.safeChest.opened && Math.hypot(p.x - state.safeChest.x, p.z - state.safeChest.z) < 4.5;
    const nearPlaque = state.wallPlaque && !state.wallPlaque.found && Math.hypot(p.x - state.wallPlaque.x, p.z - state.wallPlaque.z) < 4.5;
    tbtnInteract.classList.toggle("interact-ready", !!(nearChest || nearPlaque));

    // Camera follow (Brawl Stars angled top-down)
    const shakeX = state.shake > 0 ? (Math.random() - 0.5) * 0.6 : 0;
    state.shake = Math.max(0, state.shake - dt);
    camera.position.set(p.x * 0.55 + shakeX, 23, p.z * 0.55 + 19);
    camera.lookAt(p.x * 0.55, 0, p.z * 0.55 - 1.5);

    // Ally AI
    if (state.ally) {
      const al = state.ally;
      document.getElementById("ally-hp-txt").textContent = al.downed ? "POWALONY! (Użyj [Y] Phoenixa)" : `${Math.round(al.hp)} / ${al.maxHp} HP`;
      al.mesh.userData.shield.visible = state.buffs.allyInvuln > 0;
      if (!al.downed && state.enemies.length > 0) {
        const t = state.enemies[0];
        const ang = Math.atan2(t.x - al.x, t.z - al.z);
        al.mesh.rotation.y = ang;
        if (Math.hypot(t.x - al.x, t.z - al.z) > 8) {
          al.x = Math.max(-19.5, Math.min(19.5, al.x + Math.sin(ang) * 6.5 * dt));
          al.z = Math.max(-13.5, Math.min(13.5, al.z + Math.cos(ang) * 6.5 * dt));
        }
        al.mesh.position.set(al.x, 0, al.z);
        al.shootCd -= dt;
        if (al.shootCd <= 0) {
          al.shootCd = 1.6;
          const mult = state.buffs.allyDoubleDmg > 0 ? 2.0 : 1.0;
          fireBullet(al.x, al.z, ang, 20, 22 * mult, true, 0x38bdf8, 0.28);
        }
      }
    }

    // Grenades & Smokes
    state.grenades.forEach(g => {
      g.timer -= dt;
      if (g.timer <= 0) {
        worldGroup.remove(g.mesh);
        spawnFloat(g.x, g.z, "💥 BUM!", "#f97316");
        state.enemies.slice().forEach(e => { if (Math.hypot(e.x - g.x, e.z - g.z) < 5.5) damageEnemy(e, 120); });
      }
    });
    state.grenades = state.grenades.filter(g => g.timer > 0);

    state.smokes.forEach(s => { s.timer -= dt; if (s.timer <= 0) worldGroup.remove(s.mesh); });
    state.smokes = state.smokes.filter(s => s.timer > 0);

    if (state.decoy) {
      state.decoy.timer -= dt;
      if (state.decoy.timer <= 0) { worldGroup.remove(state.decoy.mesh); state.decoy = null; }
    }

    // Enemies AI & Boss Mechanics
    let activeBoss = null;
    state.enemies.slice().forEach(e => {
      if (e.boss) activeBoss = e;
      if (e.burn > 0) { e.burn -= dt; damageEnemy(e, 18 * dt); }
      if (e.hp <= 0) return;
      if (e.frozen > 0) { e.frozen -= dt; return; }

      const inSmoke = state.smokes.some(s => Math.hypot(p.x - s.x, p.z - s.z) < 3.8);
      if (inSmoke || (isSneaking && Math.hypot(e.x - p.x, e.z - p.z) > 6)) return;

      const targetObj = state.decoy || p;
      const dist = Math.hypot(targetObj.x - e.x, targetObj.z - e.z);
      const ang = Math.atan2(targetObj.x - e.x, targetObj.z - e.z);
      e.mesh.rotation.y = ang;

      if (e.speed > 0 && dist > (e.melee ? 1.5 : 7.5)) {
        e.x = Math.max(-19.5, Math.min(19.5, e.x + Math.sin(ang) * e.speed * dt));
        e.z = Math.max(-13.5, Math.min(13.5, e.z + Math.cos(ang) * e.speed * dt));
        e.mesh.position.set(e.x, 0, e.z);
      }

      if (e.mag73211) {
        if (e.reloadTimer > 0) {
          e.reloadTimer -= dt;
          e.mesh.userData.shield.visible = false;
          return;
        } else {
          e.mesh.userData.shield.visible = true;
        }
      }

      e.shootCd -= dt;
      if (e.shootCd <= 0) {
        if (state.agentKey === "raven" && Math.random() < 0.5) { e.shootCd = 1.5; return; }
        e.shootCd = e.rate;
        if (e.melee && dist < 2.2) {
          damagePlayer(e.dmg, false);
        } else if (!e.melee) {
          fireBullet(e.x, e.z, ang, e.laser ? 24 : 15, e.dmg, false, e.laser ? 0xfacc15 : 0xef4444, e.laser ? 0.55 : 0.28);
          if (e.mag73211) {
            e.magAmmo--;
            if (e.magAmmo <= 0) {
              e.magAmmo = 14; e.reloadTimer = 3.6;
              spawnFloat(e.x, e.z, "🔄 PRZEŁADOWANIE! ATAKUJ!", "#22c55e");
            }
          }
        }
      }
    });

    // Bullets update
    const ffOn = ["normal", "hard", "impossible"].includes(state.diff);
    state.bullets.forEach(b => {
      b.life -= dt;
      if (b.homing && state.enemies.length > 0) {
        const t = state.enemies[0];
        const a = Math.atan2(t.x - b.x, t.z - b.z);
        b.vx = Math.sin(a) * b.speed; b.vz = Math.cos(a) * b.speed;
      }
      b.x += b.vx * dt; b.z += b.vz * dt;
      b.mesh.position.set(b.x, 1.0, b.z);

      if (state.obstacles.some(o => Math.abs(b.x - o.x) < o.hw && Math.abs(b.z - o.z) < o.hd)) b.life = 0;

      if (b.friendly) {
        state.enemies.slice().forEach(e => {
          if (b.life > 0 && Math.hypot(b.x - e.x, b.z - e.z) < 1.15 * e.scale) {
            b.life = 0;
            if (b.burn) e.burn = 3.5;
            if (b.firework) {
              spawnFloat(b.x, b.z, "🎆 FAJERWERKA!", "#facc15");
              state.enemies.slice().forEach(e2 => { if (Math.hypot(e2.x - b.x, e2.z - b.z) < 4.5) damageEnemy(e2, b.dmg); });
            } else {
              damageEnemy(e, b.dmg);
            }
          }
        });
        if (ffOn && state.ally && !state.ally.downed && b.life > 0 && Math.hypot(b.x - state.ally.x, b.z - state.ally.z) < 1.0) {
          b.life = 0;
          if (state.buffs.allyInvuln <= 0) {
            state.ally.hp -= b.dmg * 0.6;
            spawnFloat(state.ally.x, state.ally.z, "⚠️ FRIENDLY FIRE!", "#ef4444");
            if (state.ally.hp <= 0) { state.ally.hp = 0; state.ally.downed = true; }
          }
        }
      } else {
        if (Math.hypot(b.x - p.x, b.z - p.z) < 1.05) {
          if (state.buffs.reflect > 0) {
            b.friendly = true; b.vx = -b.vx * 1.4; b.vz = -b.vz * 1.4; b.dmg *= 2;
            spawnFloat(p.x, p.z, "🪞 ODBITO!", "#facc15");
          } else {
            b.life = 0;
            damagePlayer(b.dmg, Math.random() < 0.35);
          }
        }
      }
      if (b.life <= 0) worldGroup.remove(b.mesh);
    });
    state.bullets = state.bullets.filter(b => b.life > 0);

    // Update HUD
    document.getElementById("hud-hp-txt").textContent = `${Math.max(0, Math.round(p.hp))} / ${p.maxHp} HP`;
    document.getElementById("hud-hp-fill").style.width = `${Math.max(0, (p.hp / p.maxHp) * 100)}%`;
    document.getElementById("hud-enemies").textContent = `Wrogowie: ${state.enemies.length}`;

    const bossHud = document.getElementById("boss-hud");
    if (activeBoss) {
      bossHud.classList.add("active");
      document.getElementById("boss-name").textContent = activeBoss.name;
      document.getElementById("boss-hp-fill").style.width = `${Math.max(0, (activeBoss.hp / activeBoss.maxHp) * 100)}%`;
    } else {
      bossHud.classList.remove("active");
    }

    if (state.enemies.length === 0) handleMissionWin();
  }

  renderer.render(scene, camera);
}

startMission();
requestAnimationFrame(animate);
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/logo/<filename>")
def logo(filename):
    return send_from_directory(".", filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
