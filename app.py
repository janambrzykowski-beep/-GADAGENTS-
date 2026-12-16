from flask import Flask, render_template_string, send_from_directory

app = Flask(__name__)

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GADAGENTS — Obsidian Studio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700;800&family=Rubik:wght@400;600;800;900&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg-dark: #09080e;
      --bg-card: #13111c;
      --bg-card-2: #1a1726;
      --border: #2b2640;
      --purple: #a855f7;
      --red: #ef4444;
      --orange: #f97316;
      --yellow: #facc15;
      --green: #22c55e;
      --text: #f8fafc;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      font-family: 'Rubik', sans-serif;
      background: var(--bg-dark);
      color: var(--text);
      background-image:
        radial-gradient(circle at 12% 10%, rgba(168, 85, 247, 0.16), transparent 35%),
        radial-gradient(circle at 88% 20%, rgba(239, 68, 68, 0.14), transparent 35%),
        linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
      background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px;
      line-height: 1.6;
    }
    header {
      position: sticky; top: 0; z-index: 50;
      background: rgba(9, 8, 14, 0.92);
      backdrop-filter: blur(10px);
      border-bottom: 2px solid var(--border);
      padding: 0.75rem 1.25rem;
    }
    .nav-wrap {
      max-width: 1160px; margin: 0 auto;
      display: flex; align-items: center; justify-content: space-between;
      gap: 1rem; flex-wrap: wrap;
    }
    .studio-badge {
      background: #fff; color: #000;
      padding: 5px 12px; border-radius: 10px;
      border: 3px solid #000;
      box-shadow: 4px 4px 0 var(--purple);
      transform: rotate(-1.5deg);
      display: inline-flex; align-items: center;
      font-weight: 900; letter-spacing: 1px;
    }
    .studio-badge img { height: 36px; width: auto; display: block; }
    .nav-links { display: flex; gap: 0.5rem; flex-wrap: wrap; }
    .nav-links a {
      color: var(--text); text-decoration: none; font-weight: 700; font-size: 0.9rem;
      padding: 0.4rem 0.85rem; border-radius: 8px; border: 1px solid transparent;
      transition: 0.2s;
    }
    .nav-links a:hover { border-color: var(--purple); background: rgba(168,85,247,0.15); }
    .container { max-width: 1160px; margin: 0 auto; padding: 0 1.25rem; }

    /* HERO */
    .hero { text-align: center; padding: 3.5rem 1.25rem 2.5rem; position: relative; }
    .tag {
      display: inline-block; font-family: 'JetBrains Mono', monospace;
      font-size: 0.82rem; font-weight: 800; color: var(--purple);
      background: rgba(168,85,247,0.12); border: 1px solid rgba(168,85,247,0.4);
      padding: 0.35rem 1rem; border-radius: 999px; margin-bottom: 1.25rem;
    }
    .game-logo-box {
      display: inline-block; background: #fff; color: #000;
      padding: 14px 26px; border-radius: 18px; border: 4px solid #000;
      box-shadow: 9px 9px 0 var(--red), -5px -5px 0 var(--purple);
      transform: rotate(-1deg); margin-bottom: 1.5rem; max-width: 95%;
    }
    .game-logo-box img { max-height: 130px; width: auto; max-width: 100%; display: block; }
    .fallback-title { font-size: 2.6rem; font-weight: 900; letter-spacing: 2px; }
    .hero p { max-width: 720px; margin: 0 auto 1.75rem; color: var(--muted); font-size: 1.08rem; }
    .hero-stats {
      display: flex; justify-content: center; gap: 0.85rem; flex-wrap: wrap;
    }
    .pill {
      background: var(--bg-card); border: 1px solid var(--border);
      padding: 0.55rem 1rem; border-radius: 12px; font-size: 0.9rem; font-weight: 700;
    }
    .pill span { color: var(--yellow); }

    /* ENGRAVED WALL SECRET */
    .wall-code {
      position: fixed; bottom: 14px; right: 16px; z-index: 40;
      font-family: 'JetBrains Mono', monospace; font-weight: 800; font-size: 0.85rem;
      color: rgba(148, 163, 184, 0.28);
      border: 1px dashed rgba(148, 163, 184, 0.22);
      padding: 4px 10px; border-radius: 6px; cursor: pointer;
      user-select: none; transition: 0.25s;
    }
    .wall-code:hover {
      color: var(--yellow); border-color: var(--yellow);
      background: rgba(250, 204, 21, 0.1); transform: scale(1.06);
    }

    /* SECTIONS */
    section { padding: 3rem 0; border-top: 1px solid var(--border); }
    h2 { font-size: 1.85rem; font-weight: 900; margin-bottom: 0.4rem; }
    .sec-sub { color: var(--muted); margin-bottom: 1.75rem; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.1rem; }
    .card {
      background: var(--bg-card); border: 1px solid var(--border);
      border-radius: 16px; padding: 1.25rem; transition: 0.2s;
    }
    .card:hover { border-color: var(--purple); transform: translateY(-2px); background: var(--bg-card-2); }
    .card h3 { font-size: 1.15rem; margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.5rem; }
    .badge {
      font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; font-weight: 800;
      padding: 2px 8px; border-radius: 6px; text-transform: uppercase;
    }
    .b-green { background: rgba(34,197,94,0.18); color: var(--green); }
    .b-red { background: rgba(239,68,68,0.18); color: var(--red); }
    .b-purple { background: rgba(168,85,247,0.18); color: var(--purple); }
    .b-yellow { background: rgba(250,204,21,0.18); color: var(--yellow); }

    .btn-list { list-style: none; margin-top: 0.65rem; font-size: 0.9rem; }
    .btn-list li { padding: 0.25rem 0; border-bottom: 1px dashed rgba(255,255,255,0.07); }
    .btn-list li:last-child { border-bottom: none; }
    kbd {
      font-family: 'JetBrains Mono', monospace; background: #262138;
      border: 1px solid #433b63; padding: 1px 6px; border-radius: 5px;
      color: var(--yellow); font-weight: 800; font-size: 0.82rem;
    }

    /* MISSIONS & SPOILERS */
    .mission-card { position: relative; }
    .boss-tag {
      display: inline-block; margin-top: 0.6rem;
      background: rgba(239,68,68,0.16); border: 1px solid rgba(239,68,68,0.45);
      color: #fca5a5; padding: 0.3rem 0.65rem; border-radius: 8px;
      font-size: 0.85rem; font-weight: 700;
    }
    .spoiler-btn {
      margin-top: 0.75rem; background: var(--purple); color: #fff;
      border: none; padding: 0.5rem 0.95rem; border-radius: 8px;
      font-weight: 800; cursor: pointer; font-family: inherit;
    }
    .spoiler-btn:hover { opacity: 0.9; }
    .spoiler-box {
      display: none; margin-top: 0.75rem; padding: 0.85rem;
      background: #0d0b14; border-left: 3px solid var(--red);
      border-radius: 8px; font-size: 0.9rem;
    }
    .spoiler-box.open { display: block; }

    /* ACHIEVEMENTS */
    .ach-bar {
      display: flex; justify-content: space-between; align-items: center;
      background: var(--bg-card); border: 1px solid var(--border);
      padding: 0.9rem 1.2rem; border-radius: 14px; margin-bottom: 1.25rem;
      flex-wrap: wrap; gap: 0.75rem;
    }
    .ach-item {
      display: flex; align-items: center; gap: 0.55rem;
      padding: 0.38rem 0.5rem; border-radius: 8px; cursor: pointer;
      font-size: 0.88rem; transition: 0.15s;
    }
    .ach-item:hover { background: rgba(255,255,255,0.05); }
    .ach-item input { accent-color: var(--purple); width: 16px; height: 16px; cursor: pointer; }
    .ach-item.done span { text-decoration: line-through; color: var(--muted); }

    /* MODAL 73211 */
    .modal-bg {
      display: none; position: fixed; inset: 0; z-index: 100;
      background: rgba(0,0,0,0.8); backdrop-filter: blur(6px);
      align-items: center; justify-content: center; padding: 1rem;
    }
    .modal-bg.open { display: flex; }
    .modal {
      background: #14111f; border: 2px solid var(--yellow);
      box-shadow: 0 0 35px rgba(250, 204, 21, 0.25);
      max-width: 560px; width: 100%; border-radius: 18px; padding: 1.6rem;
    }
    .modal h3 { color: var(--yellow); font-size: 1.4rem; margin-bottom: 0.75rem; }
    .modal ul { margin: 0.75rem 0 1.25rem 1.2rem; color: #e2e8f0; font-size: 0.94rem; }
    .modal li { margin-bottom: 0.45rem; }
    .close-btn {
      background: var(--red); color: #fff; border: none;
      padding: 0.55rem 1.1rem; border-radius: 8px; font-weight: 800; cursor: pointer;
    }

    footer {
      text-align: center; padding: 2.5rem 1rem; border-top: 1px solid var(--border);
      color: var(--muted); font-size: 0.9rem;
    }
  </style>
</head>
<body>

  <header>
    <div class="nav-wrap">
      <div class="studio-badge">
        <img src="/logo/obsidian.jpg" alt="Obsidian Studio"
             onerror="this.style.display='none'; this.nextElementSibling.style.display='inline';" />
        <span style="display:none;">OBSIDIAN | STUDIO</span>
      </div>
      <nav class="nav-links">
        <a href="#zasady">Zasady</a>
        <a href="#agenci">7 Agentów</a>
        <a href="#kampania">12 Misji</a>
        <a href="#osiagniecia">Osiągnięcia (30)</a>
      </nav>
    </div>
  </header>

  <main>
    <div class="hero">
      <div class="tag">OBSIDIAN STUDIO PREZENTUJE</div><br />
      <div class="game-logo-box">
        <img src="/logo/gadagents.png" alt="GADAGENTS"
             onerror="this.style.display='none'; this.nextElementSibling.style.display='inline';" />
        <span class="fallback-title" style="display:none;">GADAGENTS</span>
      </div>
      <p>
        Dynamiczna gra akcji dla 1–4 graczy! Przebij się przez 12 misji, opanuj taktyczne limity ataków,
        uważaj na Friendly Fire od poziomu Normal i odkryj tajemnicę kodu wygrawerowanego na ścianach.
      </p>
      <div class="hero-stats">
        <div class="pill">⚔️ Limit: <span>2 ataki / 3s</span></div>
        <div class="pill">⏱️ Cooldown: <span>4 sekundy</span></div>
        <div class="pill">🎮 Co-op: <span>2–4 graczy (min. 7⭐)</span></div>
        <div class="pill">🏆 Trofea: <span>10 kategorii (30 poziomów)</span></div>
      </div>
    </div>

    <div class="container">
      <!-- ZASADY I P.E.N.H.I. -->
      <section id="zasady">
        <h2>⚙️ Zasady Walki i System P.E.N.H.I.</h2>
        <p class="sec-sub">Każdy ruch ma znaczenie — od spokojnej rozgrzewki po piekło dla 4 graczy.</p>
        <div class="grid">
          <div class="card">
            <h3>⭐ Peaceful <span class="badge b-green">1 Gwiazdka</span></h3>
            <p>Bardzo mało wrogów (tylko Mini-bociki i Działka). <br><strong>Friendly Fire: 🟢 WYŁĄCZONY</strong></p>
          </div>
          <div class="card">
            <h3>⭐⭐ Easy <span class="badge b-green">2 Gwiazdki</span></h3>
            <p>Mało wrogów, pojawiają się Normalne boty. Bezpieczna rozgrzewka. <br><strong>Friendly Fire: 🟢 WYŁĄCZONY</strong></p>
          </div>
          <div class="card">
            <h3>⭐⭐⭐ Normal <span class="badge b-red">3 Gwiazdki</span></h3>
            <p>Wszystkie typy botów oprócz Mega Bota. <br><strong>Friendly Fire: 🔴 WŁĄCZONY!</strong></p>
          </div>
          <div class="card">
            <h3>⭐⭐⭐⭐ Hard <span class="badge b-red">4 Gwiazdki</span></h3>
            <p>Duża armia wrogów + <strong>1 Mega Bot</strong>. Wymaga zgrania drużyny i osłon.</p>
          </div>
          <div class="card">
            <h3>⭐⭐⭐⭐⭐ Impossible <span class="badge b-purple">5 Gwiazdek</span></h3>
            <p>Ogromna armia + do <strong>3 Mega Botów naraz</strong>! Odblokowuje tryb dla <strong>4 graczy</strong>.</p>
          </div>
        </div>
      </section>

      <!-- BOHATEROWIE -->
      <section id="agenci">
        <h2>🎭 Bohaterowie (7 Agentów)</h2>
        <p class="sec-sub">Odblokuj podstawową trójkę w kampanii i poluj na limitowanych agentów sezonowych.</p>
        <div class="grid">
          <div class="card">
            <h3>⚡ Lance <span class="badge b-green">Startowy</span></h3>
            <p>Mistrz szybkości i błyskawicznych uników pod przyciskami <kbd>ZL</kbd> / <kbd>ZR</kbd>.</p>
          </div>
          <div class="card">
            <h3>🤖 BotBot <span class="badge b-yellow">Po 3. bitwie</span></h3>
            <p>Robot bojowy z napisem <em>"AI modification to player Gadagents..."</em></p>
            <ul class="btn-list">
              <li><kbd>Y</kbd> Seria 5 mini-pocisków (co 0,5s)</li>
              <li><kbd>B</kbd> 2 średnie pociski (co 3s)</li>
              <li><kbd>A</kbd> Potrójne cięcie nożykiem (co 2s)</li>
              <li><kbd>X</kbd> <strong>Mega Laser!</strong></li>
            </ul>
          </div>
          <div class="card">
            <h3>🔮 Phoenix <span class="badge b-yellow">Po 4. bitwie</span></h3>
            <p>Mroczny uzdrowiciel ze zdolnością wskrzeszania — bezcenny tuż przed włączeniem Friendly Fire!</p>
          </div>
          <div class="card">
            <h3>🌸 Zoe <span class="badge b-purple">Sezon: Wiosna</span></h3>
            <p>Specjalistka od dronów bojowych i zaawansowanej technologii.</p>
          </div>
          <div class="card">
            <h3>☀️ Hank <span class="badge b-purple">Sezon: Lato</span></h3>
            <p>Niezniszczalny twardziel z tarczą — darmowy w kwartale letnim!</p>
          </div>
          <div class="card">
            <h3>🍂 Raven <span class="badge b-purple">Sezon: Jesień</span></h3>
            <p>Skryta łuczniczka eliminująca cele z dystansu.</p>
          </div>
          <div class="card">
            <h3>❄️ Bull <span class="badge b-purple">Sezon: Zima</span></h3>
            <p>Potężna szarża i niszczycielska rakietowa ręka.</p>
          </div>
        </div>
      </section>

      <!-- KAMPANIA -->
      <section id="kampania">
        <h2>📜 Kampania GADAGENTS (12 Misji)</h2>
        <p class="sec-sub">Zasada Bossów: Bossowie pojawiają się zawsze w 2. misji każdego poziomu trudności (Misje 3, 6, 9 i 12).</p>
        <div class="grid">
          <div class="card mission-card">
            <h3>Misja 1: Sejf Treningowy <span class="badge b-green">Peaceful</span></h3>
            <p>Przedsionek, czerwony przycisk i skrzynia otwierana przez przytrzymanie <kbd>A</kbd>. Nagroda: <strong>Węży Wazon 🏺</strong>.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 2: Opuszczony Magazyn <span class="badge b-green">Easy</span></h3>
            <p>Taśmociągi, niebieska karta-klucz i wykradanie Planów Robotów z Serwerowni.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 3: Tajne Laboratorium U&U <span class="badge b-green">Easy</span></h3>
            <p>Sklep <em>Ubrania and Ubrania</em>, tajemnicza kasjerka (<em>"Don't tell anyone"</em>) i walka w windzie.</p>
            <div class="boss-tag">👑 BOSS: Wynalazca (Nagroda: Gulgocząca Zielona Potka 🧪)</div>
          </div>
          <div class="card mission-card">
            <h3>Misja 4: Park "Robo-Land" <span class="badge b-green">Easy</span></h3>
            <p>Diabelski Młyn, ciemny Dom Strachów i zdobycie Złotej Taśmy Filmowej.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 5: Tajne Akwarium <span class="badge b-red">Normal • FF ON</span></h3>
            <p>Akwarium-winda, kod do pistoletu i fala wrogów w układzie 7-3-2-1-1. Nagroda: <strong>Petardowa Bazooka 🚀</strong>.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 6: Zatopiona Stacja <span class="badge b-red">Normal • FF ON</span></h3>
            <p>Podwodny korytarz i spuszczanie wody w serwerowni.</p>
            <div class="boss-tag">👑 BOSS: Kraken-Bot (Nagroda: Diamentowy Kryształ 💎)</div>
          </div>
          <div class="card mission-card">
            <h3>Misja 7: Nawiedzony Sklep <span class="badge b-red">Normal • FF ON</span></h3>
            <p>Straszny list, winda z fałszywym odliczaniem 30s, klepsydra 7,3211s i Posąg Diabła 😈.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 8: Ośnieżona Forteca <span class="badge b-red">Hard</span></h3>
            <p>Śliski most, wysadzanie bramy i starcie z pojedynczym Mega Botem. Nagroda: <strong>Mroźny Kryształ 🧊</strong>.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 9: Bunkier Broni Ostatecznej <span class="badge b-red">Hard</span></h3>
            <p>Przechowywalnia najgroźniejszej broni na świecie z magazynkiem na 250 ostrych jak sztylet pocisków.</p>
            <div class="boss-tag">👑 BOSS: Mega Bot z Mega Karabinem Magazynek 73211!</div>
          </div>
          <div class="card mission-card">
            <h3>Misja 10: Polowanie na Cień <span class="badge b-red">Hard</span></h3>
            <p>Ucieczka i walka z bezlitosnym Dronem-Zabójcą, który nigdy nie przestaje strzelać laserami.</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 11: Fabryka Klonów <span class="badge b-purple">Impossible • 4P</span></h3>
            <p>Ekstremalna linia produkcyjna i jednoczesna walka z <strong>2 Mega Botami</strong>!</p>
          </div>
          <div class="card mission-card">
            <h3>Misja 12: Serwerownia Finałowa <span class="badge b-purple">Impossible • 4P</span></h3>
            <p>Armia botów, <strong>3 Mega Boty naraz</strong> i ostateczny przywódca wszystkich robotów.</p>
            <div class="boss-tag">👑 FINAŁOWY BOSS: Snaekle (Trójgłowy Wąż)</div>
            <button class="spoiler-btn" onclick="document.getElementById('sp12').classList.toggle('open')">
              🎬 Pokaż / Ukryj Spoiler Finału
            </button>
            <div id="sp12" class="spoiler-box">
              <strong>Cutscenka po walce:</strong><br />
              Agent: <em>"This is the end for you! Any last words?"</em><br />
              Snaekle: <em>"Seven million three thousand two hundred and eleven—that’s how much I won in the lottery, which allowed me to take control of the entire Gadagents..."</em><br />
              — i w tym momencie Agent bez wahania wbija mu sztylet w szyję! 🗡️🐍
            </div>
          </div>
        </div>
      </section>

      <!-- OSIĄGNIĘCIA -->
      <section id="osiagniecia">
        <h2>🏆 System Osiągnięć (10 Kategorii × 3 Poziomy)</h2>
        <p class="sec-sub">Klikaj zdobyte trofea, aby śledzić swój postęp (zapisuje się automatycznie w przeglądarce).</p>
        <div class="ach-bar">
          <div>Zdobyte trofea: <strong id="ach-count" style="color:var(--yellow)">0 / 30</strong></div>
          <button class="spoiler-btn" style="margin:0; background:#2b2640;" onclick="resetAch()">Resetuj postęp</button>
        </div>
        <div class="grid" id="ach-grid"></div>
      </section>
    </div>
  </main>

  <!-- UKRYTY NAPIS NA ŚCIANIE -->
  <div class="wall-code" title="Wygrawerowany napis na ścianie..." onclick="openSecret()">73211</div>

  <!-- MODAL SEKRETU 73211 -->
  <div class="modal-bg" id="secret-modal" onclick="if(event.target===this) closeSecret()">
    <div class="modal">
      <h3>🕵️‍♂️ ODKRYTO SEKRET ŚCIANY: 73211!</h3>
      <p>Znalazłeś wygrawerowany numer! Oto pełna prawda stojąca za kodem w całym uniwersum GADAGENTS:</p>
      <ul>
        <li><strong>Misja 1:</strong> Na spodzie <em>Wężowego Wazonu</em> widnieje grawer <strong>"73211 production"</strong>.</li>
        <li><strong>Misja 3:</strong> Receptura potki Wynalazcy to <strong>7</strong> okruszków, <strong>3</strong> piórka, <strong>2</strong> koraliki, <strong>1</strong> szczypta soli i <strong>1</strong> szczypta pieprzu. Groził nią ludziom, by oddawali mu bilety lotto!</li>
        <li><strong>Misja 5 i 7:</strong> Szyfr pistoletu, układ wrogów (7-3-2-1-1) i odliczanie klepsydry (7,3211s).</li>
        <li><strong>Misja 9:</strong> Potężny <em>Mega Karabin Magazynek 73211</em>.</li>
        <li><strong>Misja 12:</strong> Snaekle wygrał na kuponie lotto dokładnie <strong>7 003 211 $</strong> (Seven million three thousand two hundred and eleven), za co przejął kontrolę nad całym Gadagents!</li>
      </ul>
      <button class="close-btn" onclick="closeSecret()">Zamknij akta</button>
    </div>
  </div>

  <footer>
    © Obsidian Studio — GADAGENTS. Wszelkie prawa zastrzeżone. (Wskazówka: szukaj wygrawerowanego numeru na ścianie!)
  </footer>

  <script>
    const achievements = [
      { title: "🎮 Gra!", levels: ["1: Skończ 4. poziom", "2: Skończ 8. poziom", "3: Skończ 12. poziom"] },
      { title: "⚡ Lubię Lance'a", levels: ["1: Zagraj Lance'em 2 bitwy", "2: Zagraj Lance'em 4 bitwy", "3: Zagraj Lance'em 6 bitew"] },
      { title: "👩‍💻 Lubię Zoe", levels: ["1: Zagraj Zoe 2 bitwy", "2: Zagraj Zoe 4 bitwy", "3: Zagraj Zoe 6 bitew"] },
      { title: "💪 Lubię Bulla", levels: ["1: Zagraj Bullem 2 bitwy", "2: Zagraj Bullem 4 bitwy", "3: Zagraj Bullem 6 bitew"] },
      { title: "🛡️ Lubię Hanka", levels: ["1: Zagraj Hankiem 2 bitwy", "2: Zagraj Hankiem 4 bitwy", "3: Zagraj Hankiem 6 bitew"] },
      { title: "🏹 Lubię Raven", levels: ["1: Zagraj Raven 2 bitwy", "2: Zagraj Raven 4 bitwy", "3: Zagraj Raven 6 bitew"] },
      { title: "🤖 Lubię BotBota", levels: ["1: Zagraj BotBotem 2 bitwy", "2: Zagraj BotBotem 4 bitwy", "3: Zagraj BotBotem 6 bitew"] },
      { title: "🔮 Lubię Phoenixa", levels: ["1: Zagraj Phoenixem 2 bitwy", "2: Zagraj Phoenixem 4 bitwy", "3: Zagraj Phoenixem 6 bitew"] },
      { title: "🕵️‍♂️ Easter Egg", levels: ["1: Znajdź napis w Misji 1 na czymś ważnym", "2: Znajdź napis w Misji 5 na czymś ważnym", "3: Odkryj, jak Snaekle przejął całe Gadagents"] },
      { title: "🖊️ Wygrawerowane", levels: ["1: Znajdź 1/3 napisów w pokojach", "2: Znajdź 2/3 napisów w pokojach", "3: Znajdź WSZYSTKIE napisy w pokojach"] }
    ];

    const saved = JSON.parse(localStorage.getItem("gadagents_ach") || "{}");
    const grid = document.getElementById("ach-grid");

    function renderAch() {
      grid.innerHTML = "";
      let count = 0;
      achievements.forEach((cat, cIdx) => {
        const card = document.createElement("div");
        card.className = "card";
        let html = `<h3>${cat.title}</h3>`;
        cat.levels.forEach((lvl, lIdx) => {
          const id = `${cIdx}_${lIdx}`;
          const checked = !!saved[id];
          if (checked) count++;
          html += `
            <label class="ach-item ${checked ? "done" : ""}">
              <input type="checkbox" ${checked ? "checked" : ""} onchange="toggleAch('${id}')" />
              <span>Poziom ${lvl}</span>
            </label>`;
        });
        card.innerHTML = html;
        grid.appendChild(card);
      });
      document.getElementById("ach-count").textContent = `${count} / 30`;
    }

    function toggleAch(id) {
      saved[id] = !saved[id];
      localStorage.setItem("gadagents_ach", JSON.stringify(saved));
      renderAch();
    }

    function resetAch() {
      for (const k in saved) delete saved[k];
      localStorage.removeItem("gadagents_ach");
      renderAch();
    }

    function openSecret() { document.getElementById("secret-modal").classList.add("open"); }
    function closeSecret() { document.getElementById("secret-modal").classList.remove("open"); }

    let typed = "";
    window.addEventListener("keydown", (e) => {
      typed = (typed + e.key).slice(-5);
      if (typed === "73211") openSecret();
    });

    renderAch();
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
