from weasyprint import HTML

# ── SVG child helpers ────────────────────────────────────────────────────────

def girl_arms_up(skin="#FDDBB4", hair="#7B3F00", dress="#FF6B9D", shoe="#E5558E"):
    return f"""<svg viewBox="0 0 80 118" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="40" cy="17" rx="23" ry="18" fill="{hair}"/>
  <circle cx="40" cy="24" r="19" fill="{skin}"/>
  <circle cx="33" cy="20" r="3.5" fill="#2C1810"/><circle cx="47" cy="20" r="3.5" fill="#2C1810"/>
  <circle cx="34.5" cy="18.5" r="1.2" fill="white"/><circle cx="48.5" cy="18.5" r="1.2" fill="white"/>
  <path d="M32,30 Q40,38 48,30" fill="none" stroke="#C0665A" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="29" cy="29" r="5.5" fill="#FF9999" opacity="0.5"/>
  <circle cx="51" cy="29" r="5.5" fill="#FF9999" opacity="0.5"/>
  <rect x="34" y="42" width="12" height="8" rx="4" fill="{skin}"/>
  <path d="M22,50 L26,80 L54,80 L58,50 Q49,44 40,44 Q31,44 22,50Z" fill="{dress}"/>
  <line x1="24" y1="57" x2="8" y2="36" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="6" cy="34" r="5.5" fill="{skin}"/>
  <line x1="56" y1="57" x2="72" y2="36" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="74" cy="34" r="5.5" fill="{skin}"/>
  <line x1="33" y1="80" x2="27" y2="104" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="24" cy="108" rx="11" ry="6" fill="{shoe}"/>
  <line x1="47" y1="80" x2="53" y2="104" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="56" cy="108" rx="11" ry="6" fill="{shoe}"/>
</svg>"""

def boy_arms_up(skin="#8B5A2B", hair="#1a0e08", shirt="#4FC3F7", shoe="#2a90c0"):
    return f"""<svg viewBox="0 0 80 118" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="40" cy="15" rx="22" ry="14" fill="{hair}"/>
  <ellipse cx="22" cy="22" rx="8" ry="10" fill="{hair}"/>
  <ellipse cx="58" cy="22" rx="8" ry="10" fill="{hair}"/>
  <circle cx="40" cy="24" r="18" fill="{skin}"/>
  <circle cx="33" cy="20" r="3.2" fill="#0d0708"/><circle cx="47" cy="20" r="3.2" fill="#0d0708"/>
  <circle cx="34.2" cy="18.8" r="1" fill="white"/><circle cx="48.2" cy="18.8" r="1" fill="white"/>
  <path d="M33,30 Q40,37 47,30" fill="none" stroke="#704020" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="30" cy="29" r="5" fill="#c08040" opacity="0.5"/>
  <circle cx="50" cy="29" r="5" fill="#c08040" opacity="0.5"/>
  <rect x="34" y="42" width="12" height="8" rx="3" fill="{skin}"/>
  <rect x="24" y="50" width="32" height="28" rx="6" fill="{shirt}"/>
  <line x1="26" y1="57" x2="10" y2="36" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="8" cy="34" r="5.5" fill="{skin}"/>
  <line x1="54" y1="57" x2="70" y2="36" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="72" cy="34" r="5.5" fill="{skin}"/>
  <line x1="34" y1="78" x2="28" y2="102" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="25" cy="106" rx="11" ry="6" fill="{shoe}"/>
  <line x1="46" y1="78" x2="52" y2="102" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="55" cy="106" rx="11" ry="6" fill="{shoe}"/>
</svg>"""

def boy_jump(skin="#C8874A", hair="#DAA520", shirt="#FF8C42", shoe="#c05010"):
    return f"""<svg viewBox="0 0 80 118" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="40" cy="17" rx="22" ry="17" fill="{hair}"/>
  <circle cx="40" cy="24" r="18" fill="{skin}"/>
  <circle cx="33" cy="20" r="3.2" fill="#2C1810"/><circle cx="47" cy="20" r="3.2" fill="#2C1810"/>
  <circle cx="34.2" cy="18.8" r="1" fill="white"/><circle cx="48.2" cy="18.8" r="1" fill="white"/>
  <path d="M33,30 Q40,37 47,30" fill="none" stroke="#904020" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="30" cy="29" r="5" fill="#e09060" opacity="0.5"/>
  <circle cx="50" cy="29" r="5" fill="#e09060" opacity="0.5"/>
  <rect x="34" y="42" width="12" height="8" rx="3" fill="{skin}"/>
  <rect x="24" y="50" width="32" height="28" rx="6" fill="{shirt}"/>
  <line x1="26" y1="57" x2="5" y2="38" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="3" cy="36" r="5.5" fill="{skin}"/>
  <line x1="54" y1="57" x2="75" y2="38" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="77" cy="36" r="5.5" fill="{skin}"/>
  <line x1="34" y1="78" x2="22" y2="100" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="19" cy="104" rx="11" ry="6" fill="{shoe}"/>
  <line x1="46" y1="78" x2="58" y2="100" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="61" cy="104" rx="11" ry="6" fill="{shoe}"/>
</svg>"""

def boy_heart(skin="#C8874A", hair="#2C1810", shirt="#FFD700", shoe="#e0a020"):
    return f"""<svg viewBox="0 0 90 118" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="45" cy="17" rx="21" ry="16" fill="{hair}"/>
  <circle cx="45" cy="24" r="18" fill="{skin}"/>
  <circle cx="38" cy="21" r="3.2" fill="#1a0e08"/><circle cx="52" cy="21" r="3.2" fill="#1a0e08"/>
  <circle cx="39.2" cy="19.8" r="1" fill="white"/><circle cx="53.2" cy="19.8" r="1" fill="white"/>
  <path d="M38,31 Q45,38 52,31" fill="none" stroke="#804020" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="34" cy="30" r="5" fill="#e09060" opacity="0.5"/>
  <circle cx="56" cy="30" r="5" fill="#e09060" opacity="0.5"/>
  <rect x="38" y="41" width="14" height="7" rx="3" fill="{skin}"/>
  <rect x="28" y="48" width="34" height="26" rx="6" fill="{shirt}"/>
  <path d="M28,57 Q28,47 37,47 Q41,47 45,52 Q49,47 53,47 Q62,47 62,57 Q62,66 45,76 Q28,66 28,57Z" fill="#FF3355"/>
  <line x1="30" y1="60" x2="16" y2="75" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="14" cy="78" r="5" fill="{skin}"/>
  <line x1="62" y1="60" x2="76" y2="75" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="78" cy="78" r="5" fill="{skin}"/>
  <line x1="36" y1="74" x2="29" y2="98" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="26" cy="102" rx="10" ry="6" fill="{shoe}"/>
  <line x1="54" y1="74" x2="61" y2="98" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="64" cy="102" rx="10" ry="6" fill="{shoe}"/>
</svg>"""

def girl_spread(skin="#FDDBB4", hair="#DAA520", outfit="#7FD07F", shoe="#5caa5c"):
    return f"""<svg viewBox="0 0 130 108" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="65" cy="16" rx="23" ry="17" fill="{hair}"/>
  <circle cx="65" cy="23" r="19" fill="{skin}"/>
  <circle cx="57" cy="19" r="3.5" fill="#2C1810"/><circle cx="73" cy="19" r="3.5" fill="#2C1810"/>
  <circle cx="58.5" cy="17.5" r="1.2" fill="white"/><circle cx="74.5" cy="17.5" r="1.2" fill="white"/>
  <path d="M57,29 Q65,37 73,29" fill="none" stroke="#C0665A" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="53" cy="28" r="5.5" fill="#FF9999" opacity="0.5"/>
  <circle cx="77" cy="28" r="5.5" fill="#FF9999" opacity="0.5"/>
  <rect x="58" y="41" width="14" height="8" rx="4" fill="{skin}"/>
  <rect x="48" y="49" width="34" height="27" rx="7" fill="{outfit}"/>
  <line x1="50" y1="58" x2="6" y2="53" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="3" cy="52" r="5.5" fill="{skin}"/>
  <line x1="80" y1="58" x2="124" y2="53" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="127" cy="52" r="5.5" fill="{skin}"/>
  <line x1="57" y1="76" x2="46" y2="98" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="42" cy="102" rx="12" ry="6.5" fill="{shoe}"/>
  <line x1="73" y1="76" x2="84" y2="98" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="88" cy="102" rx="12" ry="6.5" fill="{shoe}"/>
</svg>"""

def girl_dance(skin="#FDDBB4", hair="#7B3F00", dress="#A855F7", shoe="#7a30b5"):
    return f"""<svg viewBox="0 0 80 118" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="40" cy="17" rx="23" ry="18" fill="{hair}"/>
  <circle cx="40" cy="24" r="19" fill="{skin}"/>
  <circle cx="33" cy="20" r="3.5" fill="#2C1810"/><circle cx="47" cy="20" r="3.5" fill="#2C1810"/>
  <circle cx="34.5" cy="18.5" r="1.2" fill="white"/><circle cx="48.5" cy="18.5" r="1.2" fill="white"/>
  <path d="M32,30 Q40,38 48,30" fill="none" stroke="#C0665A" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="29" cy="29" r="5.5" fill="#FF9999" opacity="0.5"/>
  <circle cx="51" cy="29" r="5.5" fill="#FF9999" opacity="0.5"/>
  <rect x="34" y="42" width="12" height="8" rx="4" fill="{skin}"/>
  <path d="M23,50 L26,80 L54,80 L57,50 Q49,44 40,44 Q31,44 23,50Z" fill="{dress}"/>
  <line x1="25" y1="57" x2="10" y2="68" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="8" cy="71" r="5.5" fill="{skin}"/>
  <line x1="55" y1="57" x2="72" y2="36" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="74" cy="34" r="5.5" fill="{skin}"/>
  <line x1="33" y1="80" x2="22" y2="102" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="19" cy="106" rx="11" ry="6" fill="{shoe}"/>
  <line x1="47" y1="80" x2="56" y2="100" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="59" cy="104" rx="11" ry="6" fill="{shoe}"/>
</svg>"""

def boy_dance(skin="#8B5A2B", hair="#1a0e08", shirt="#FF8C42", shoe="#c05010"):
    return f"""<svg viewBox="0 0 90 115" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <ellipse cx="45" cy="15" rx="22" ry="14" fill="{hair}"/>
  <ellipse cx="25" cy="22" rx="9" ry="10" fill="{hair}"/>
  <ellipse cx="65" cy="22" rx="9" ry="10" fill="{hair}"/>
  <circle cx="45" cy="23" r="17" fill="{skin}"/>
  <circle cx="38" cy="20" r="3" fill="#0d0708"/><circle cx="52" cy="20" r="3" fill="#0d0708"/>
  <circle cx="39.2" cy="18.8" r="1" fill="white"/><circle cx="53.2" cy="18.8" r="1" fill="white"/>
  <path d="M38,30 Q45,37 52,30" fill="none" stroke="#704020" stroke-width="2" stroke-linecap="round"/>
  <circle cx="34" cy="29" r="4.5" fill="#c08040" opacity="0.5"/>
  <circle cx="56" cy="29" r="4.5" fill="#c08040" opacity="0.5"/>
  <rect x="38" y="40" width="14" height="7" rx="3" fill="{skin}"/>
  <rect x="28" y="47" width="34" height="26" rx="6" fill="{shirt}"/>
  <line x1="30" y1="55" x2="12" y2="36" stroke="{skin}" stroke-width="6.5" stroke-linecap="round"/>
  <circle cx="10" cy="34" r="5" fill="{skin}"/>
  <line x1="62" y1="55" x2="78" y2="65" stroke="{skin}" stroke-width="6.5" stroke-linecap="round"/>
  <circle cx="81" cy="68" r="5" fill="{skin}"/>
  <line x1="38" y1="73" x2="26" y2="97" stroke="{skin}" stroke-width="7.5" stroke-linecap="round"/>
  <ellipse cx="22" cy="101" rx="11" ry="5.5" fill="{shoe}"/>
  <line x1="52" y1="73" x2="62" y2="95" stroke="{skin}" stroke-width="7.5" stroke-linecap="round"/>
  <ellipse cx="66" cy="99" rx="11" ry="5.5" fill="{shoe}"/>
</svg>"""

# ── Rainbow SVG (decorative) ──────────────────────────────────────────────────
RAINBOW = """<svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <path d="M5,100 Q100,5 195,100"  fill="none" stroke="#FF4444" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
  <path d="M15,100 Q100,18 185,100" fill="none" stroke="#FF8800" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
  <path d="M25,100 Q100,31 175,100" fill="none" stroke="#FFD700" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
  <path d="M35,100 Q100,44 165,100" fill="none" stroke="#44BB44" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
  <path d="M45,100 Q100,57 155,100" fill="none" stroke="#4488FF" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
  <path d="M55,100 Q100,70 145,100" fill="none" stroke="#9933CC" stroke-width="7" stroke-linecap="round" opacity="0.7"/>
</svg>"""

# ── Simple dove SVG ───────────────────────────────────────────────────────────
DOVE = """<svg viewBox="0 0 70 50" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <path d="M35,25 Q20,10 5,18 Q15,22 18,28 Q10,30 8,38 Q20,32 28,36 Q34,42 42,38 Q55,45 65,35 Q55,28 50,20 Q58,12 62,8 Q50,10 42,18 Q38,14 35,25Z" fill="white" stroke="#ddd" stroke-width="1"/>
  <circle cx="42" cy="20" r="2.5" fill="#555"/>
  <path d="M44,20 Q52,14 62,8" fill="none" stroke="#eee" stroke-width="2" stroke-linecap="round"/>
</svg>"""

# ── Compose HTML ─────────────────────────────────────────────────────────────
S0_GIRL  = girl_arms_up()
S0_BOY   = boy_arms_up()
S0_GIRL2 = girl_arms_up(skin="#C8874A", hair="#DAA520", dress="#FFD700", shoe="#d4a000")
S1_KID   = boy_jump()
S2_KID   = boy_heart()
S3_KID   = girl_spread()
S4_BOY   = boy_dance()
S4_GIRL  = girl_dance()

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@700;800&display=swap" rel="stylesheet"/>
<style>
  @page {{ size: 25.4cm 14.29cm; margin: 0; }}
  *, *::before, *::after {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ width:25.4cm; font-family:'Nunito',Arial,sans-serif; }}
  .slide {{
    width:25.4cm; height:14.29cm;
    position:relative; overflow:hidden;
    break-after:page;
  }}
  .slide:last-child {{ break-after:avoid; }}

  #s0 {{ background: linear-gradient(135deg,#ffe4f8 0%,#e8d5ff 40%,#d5eaff 100%); }}
  #s1 {{ background: linear-gradient(135deg,#fff5cc 0%,#ffe8a0 60%,#ffd0b0 100%); }}
  #s2 {{ background: linear-gradient(135deg,#ccebff 0%,#b5d5ff 60%,#d5eeff 100%); }}
  #s3 {{ background: linear-gradient(135deg,#d5ffd5 0%,#b0f0c0 60%,#e0fff0 100%); }}
  #s4 {{ background: linear-gradient(135deg,#fffab0 0%,#ffe060 50%,#ffb870 100%); }}

  .deco {{
    position:absolute; font-size:0.85cm; opacity:0.55;
    font-family:'Segoe UI Emoji','Apple Color Emoji',sans-serif;
  }}
  .label {{
    font-size:0.40cm; font-weight:800;
    letter-spacing:0.10cm; text-transform:uppercase; color:#9945cc;
    margin-bottom:0.2cm;
  }}
  h1.title {{
    font-family:'Fredoka One',Arial,sans-serif;
    font-size:1.55cm; color:#6622aa;
    text-shadow:0.05cm 0.06cm 0 rgba(255,255,255,0.85);
    line-height:1.2; text-align:center;
  }}
  .card {{
    background:rgba(255,255,255,0.50);
    border-radius:0.5cm;
    padding:0.55cm 1.1cm;
    box-shadow:0 0.12cm 0.5cm rgba(0,0,0,0.10);
  }}
  .lyric {{
    font-family:'Fredoka One',Arial,sans-serif;
    font-size:1.18cm; line-height:1.45; text-align:center;
  }}
  #s1 .lyric {{ color:#7a3500; }}
  #s2 .lyric {{ color:#0a3d7a; }}
  #s3 .lyric {{ color:#1a5c1a; }}
  #s4 .lyric {{ color:#7a3000; font-size:1.85cm; }}
  .badge {{
    display:block; background:#ff6baa; color:white;
    font-size:0.36cm; font-weight:800;
    letter-spacing:0.03cm;
    padding:0.1cm 0.45cm; border-radius:0.8cm;
    margin-bottom:0.3cm; text-align:center;
  }}
</style>
</head>
<body>

<!-- ══════════════════════ SLIDE 0 — TÍTULO ══════════════════════ -->
<div class="slide" id="s0">
  <!-- Rainbow behind children -->
  <div style="position:absolute;bottom:0;left:20%;width:15cm;opacity:0.25;">{RAINBOW}</div>

  <!-- Decorations -->
  <span class="deco" style="top:5%;left:4%">⭐</span>
  <span class="deco" style="top:7%;left:17%">🎵</span>
  <span class="deco" style="top:5%;right:4%">⭐</span>
  <span class="deco" style="top:7%;right:17%">🎶</span>
  <span class="deco" style="top:48%;left:3%">✨</span>
  <span class="deco" style="top:48%;right:3%">✨</span>

  <!-- Title -->
  <div style="position:absolute;top:9%;left:0;right:0;text-align:center;">
    <p class="label">Himno para niños</p>
    <h1 class="title">Adentro, afuera,<br>arriba, abajo</h1>
  </div>

  <!-- Three children -->
  <div style="position:absolute;bottom:0;left:8%;width:3.1cm;">{S0_GIRL}</div>
  <div style="position:absolute;bottom:0;left:43%;width:3.1cm;">{S0_BOY}</div>
  <div style="position:absolute;bottom:0;right:8%;width:3.1cm;">{S0_GIRL2}</div>
</div>

<!-- ══════════════════════ SLIDE 1 ══════════════════════ -->
<div class="slide" id="s1">
  <span class="deco" style="top:6%;left:5%">🎵</span>
  <span class="deco" style="top:7%;right:6%">🎶</span>
  <span class="deco" style="bottom:9%;left:5%">⭐</span>

  <!-- Direction arrows -->
  <span style="position:absolute;right:5%;top:35%;font-size:1.0cm;opacity:0.40;color:#7a3500;">⬆</span>
  <span style="position:absolute;right:5%;top:52%;font-size:1.0cm;opacity:0.40;color:#7a3500;">⬇</span>

  <!-- Lyric card left -->
  <div style="position:absolute;left:4%;top:50%;transform:translateY(-50%);width:54%;">
    <div class="card">
      <span class="badge">🔁 Se repite dos veces</span>
      <p class="lyric">Adentro, afuera,<br>arriba, abajo<br>¡qué feliz estoy!</p>
    </div>
  </div>

  <!-- Jumping child right -->
  <div style="position:absolute;right:1%;bottom:0;width:4.3cm;">{S1_KID}</div>
</div>

<!-- ══════════════════════ SLIDE 2 ══════════════════════ -->
<div class="slide" id="s2">
  <!-- Dove top-right -->
  <div style="position:absolute;top:6%;right:5%;width:1.8cm;opacity:0.55;">{DOVE}</div>

  <span class="deco" style="top:6%;left:5%">🕊️</span>
  <span class="deco" style="bottom:8%;right:6%">💙</span>

  <!-- Boy with heart left -->
  <div style="position:absolute;left:1%;bottom:0;width:4.6cm;">{S2_KID}</div>

  <!-- Floating hearts -->
  <span class="deco" style="left:37%;top:28%">❤️</span>
  <span class="deco" style="left:33%;top:58%">💛</span>

  <!-- Lyric card right -->
  <div style="position:absolute;right:3%;top:50%;transform:translateY(-50%);width:50%;">
    <div class="card">
      <p class="lyric">Pues Cristo me salvó<br>y mi corazón limpió</p>
    </div>
  </div>
</div>

<!-- ══════════════════════ SLIDE 3 ══════════════════════ -->
<div class="slide" id="s3">
  <span class="deco" style="top:6%;left:5%">🌿</span>
  <span class="deco" style="top:6%;right:5%">🌿</span>
  <span class="deco" style="bottom:9%;left:5%">✨</span>
  <span class="deco" style="bottom:9%;right:5%">✨</span>

  <!-- Arrows -->
  <span style="position:absolute;top:8%;left:50%;transform:translateX(-50%);font-size:0.9cm;opacity:0.38;color:#1a5c1a;">⬆</span>
  <span style="position:absolute;bottom:9%;left:50%;transform:translateX(-50%);font-size:0.9cm;opacity:0.38;color:#1a5c1a;">⬇</span>
  <span style="position:absolute;top:50%;left:6%;transform:translateY(-50%);font-size:0.9cm;opacity:0.38;color:#1a5c1a;">⬅</span>
  <span style="position:absolute;top:50%;right:6%;transform:translateY(-50%);font-size:0.9cm;opacity:0.38;color:#1a5c1a;">➡</span>

  <!-- Lyric card top -->
  <div style="position:absolute;top:8%;left:50%;transform:translateX(-50%);width:62%;">
    <div class="card">
      <p class="lyric">Adentro, afuera,<br>arriba, abajo</p>
    </div>
  </div>

  <!-- Child spread arms, centered bottom -->
  <div style="position:absolute;bottom:0;left:50%;transform:translateX(-50%);width:7cm;">{S3_KID}</div>
</div>

<!-- ══════════════════════ SLIDE 4 ══════════════════════ -->
<div class="slide" id="s4">
  <span class="deco" style="top:6%;left:5%">🎉</span>
  <span class="deco" style="top:6%;right:5%">🎊</span>
  <span class="deco" style="top:38%;left:4%">🌟</span>
  <span class="deco" style="top:38%;right:4%">⭐</span>

  <!-- Musical notes -->
  <span style="position:absolute;left:44%;top:28%;font-size:1.6cm;opacity:0.65;color:#FF6B9D;">♪</span>
  <span style="position:absolute;left:51%;top:50%;font-size:1.1cm;opacity:0.65;color:#cc8800;">♫</span>

  <!-- Dancing children -->
  <div style="position:absolute;left:1%;bottom:0;width:4.5cm;">{S4_BOY}</div>
  <div style="position:absolute;right:1%;bottom:0;width:4.1cm;">{S4_GIRL}</div>

  <!-- Big text -->
  <div style="position:absolute;top:12%;left:50%;transform:translateX(-50%);width:48%;">
    <div class="card">
      <p class="lyric">¡qué feliz<br>estoy!</p>
    </div>
  </div>
</div>

</body>
</html>"""

output = '/home/user/Cantosninos/adentro-afuera.pdf'
HTML(string=html).write_pdf(output)
print(f"PDF generado: {output}")
