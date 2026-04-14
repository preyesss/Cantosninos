from weasyprint import HTML

html = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <link href="https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@700;800&display=swap" rel="stylesheet" />
  <style>
    @page { size: 25.4cm 14.29cm; margin: 0; }
    *, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
    body { width: 25.4cm; font-family: 'Nunito', Arial, sans-serif; }

    .slide {
      width: 25.4cm;
      height: 14.29cm;
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      overflow: hidden;
      padding: 1cm 2cm;
      break-after: page;
    }
    .slide:last-child { break-after: avoid; }

    #s0 { background: linear-gradient(145deg, #c9f0ff 0%, #e8d5ff 50%, #ffd6ec 100%); }
    #s1 { background: linear-gradient(145deg, #fff3cc 0%, #ffe0b2 60%, #ffd6d6 100%); }
    #s2 { background: linear-gradient(145deg, #d6eeff 0%, #b8dfff 60%, #d5f5ff 100%); }
    #s3 { background: linear-gradient(145deg, #d6ffd6 0%, #b8ffcc 60%, #e0ffe8 100%); }
    #s4 { background: linear-gradient(145deg, #fff9b0 0%, #ffe680 60%, #ffc7a0 100%); }

    .deco {
      position: absolute;
      font-size: 1.1cm;
      opacity: 0.55;
    }

    /* ── Slide 0 ── */
    .title-icon  { font-size: 2.8cm; margin-bottom: 0.25cm; }
    .hymn-label  {
      font-family: 'Nunito', Arial, sans-serif;
      font-size: 0.44cm;
      font-weight: 800;
      letter-spacing: 0.08cm;
      text-transform: uppercase;
      color: #9b6cc7;
      margin-bottom: 0.3cm;
    }
    .main-title  {
      font-family: 'Fredoka One', 'Arial Rounded MT Bold', Arial, sans-serif;
      font-size: 1.7cm;
      color: #6633aa;
      text-shadow: 0.07cm 0.07cm 0 rgba(255,255,255,0.7);
      line-height: 1.2;
    }

    /* ── Lyric slides ── */
    .lyric-card {
      background: rgba(255,255,255,0.48);
      border-radius: 0.55cm;
      padding: 0.65cm 1.4cm;
      box-shadow: 0 0.2cm 0.7cm rgba(0,0,0,0.10);
      max-width: 21cm;
    }
    .lyric-text {
      font-family: 'Fredoka One', 'Arial Rounded MT Bold', Arial, sans-serif;
      font-size: 1.38cm;
      line-height: 1.38;
    }
    #s1 .lyric-text { color: #7a3800; }
    #s2 .lyric-text { color: #0a3d7a; }
    #s3 .lyric-text { color: #1a5c1a; }
    #s4 .lyric-text { color: #7a3800; font-size: 2.0cm; }

    .repeat-badge {
      display: inline-block;
      background: #ff6baa;
      color: #fff;
      font-size: 0.4cm;
      font-weight: 800;
      letter-spacing: 0.03cm;
      padding: 0.15cm 0.5cm;
      border-radius: 0.8cm;
      margin-bottom: 0.4cm;
      box-shadow: 0 0.1cm 0.3cm rgba(255,107,170,0.4);
    }
  </style>
</head>
<body>

  <!-- Slide 0 — Título -->
  <div class="slide" id="s0">
    <span class="deco" style="top:7%;  left:6%">✝️</span>
    <span class="deco" style="top:10%; right:8%">⭐</span>
    <span class="deco" style="top:46%; left:2%">🕊️</span>
    <span class="deco" style="top:43%; right:3%">🌟</span>
    <span class="deco" style="bottom:12%; left:9%">💜</span>
    <span class="deco" style="bottom:10%; right:7%">✨</span>
    <div class="title-icon">✝️</div>
    <p class="hymn-label">Himno para niños</p>
    <h1 class="main-title">Adentro, afuera,<br>arriba, abajo</h1>
  </div>

  <!-- Slide 1 -->
  <div class="slide" id="s1">
    <span class="deco" style="top:8%;  left:5%">🎵</span>
    <span class="deco" style="top:11%; right:7%">🎶</span>
    <span class="deco" style="bottom:11%; left:8%">✨</span>
    <span class="deco" style="bottom:15%; right:5%">⭐</span>
    <p class="repeat-badge">🔁 Se repite dos veces</p>
    <div class="lyric-card">
      <p class="lyric-text">Adentro, afuera, arriba, abajo<br>¡qué feliz estoy!</p>
    </div>
  </div>

  <!-- Slide 2 -->
  <div class="slide" id="s2">
    <span class="deco" style="top:7%;  left:6%">🕊️</span>
    <span class="deco" style="top:12%; right:8%">💙</span>
    <span class="deco" style="bottom:10%; left:7%">✝️</span>
    <span class="deco" style="bottom:16%; right:6%">⭐</span>
    <div class="lyric-card">
      <p class="lyric-text">Pues Cristo me salvó<br>y mi corazón limpió</p>
    </div>
  </div>

  <!-- Slide 3 -->
  <div class="slide" id="s3">
    <span class="deco" style="top:8%;  left:6%">🌿</span>
    <span class="deco" style="top:11%; right:9%">💚</span>
    <span class="deco" style="bottom:12%; left:8%">🌟</span>
    <span class="deco" style="bottom:15%; right:5%">✨</span>
    <div class="lyric-card">
      <p class="lyric-text">Adentro, afuera,<br>arriba, abajo</p>
    </div>
  </div>

  <!-- Slide 4 -->
  <div class="slide" id="s4">
    <span class="deco" style="top:8%;  left:5%">🎉</span>
    <span class="deco" style="top:12%; right:7%">⭐</span>
    <span class="deco" style="top:44%; left:2%">💛</span>
    <span class="deco" style="top:41%; right:2%">🎊</span>
    <span class="deco" style="bottom:10%; left:9%">🌟</span>
    <span class="deco" style="bottom:15%; right:5%">✝️</span>
    <div class="lyric-card">
      <p class="lyric-text">¡qué feliz estoy!</p>
    </div>
  </div>

</body>
</html>"""

output = '/home/user/Cantosninos/adentro-afuera.pdf'
HTML(string=html).write_pdf(output)
print(f"PDF generado: {output}")
