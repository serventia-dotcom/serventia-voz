# Gera um index.html self-contained (logos embutidos) para o frontend Serventia.ai
# Modelo Transkriptor: sem resumo; lista de arquivos transcritos + download Word/TXT com timestamps.
from brand import LOGO_POSITIVO, AVATAR_BRANCO

HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Serventia.ai — Áudio e Vídeo</title>
<link rel="icon" href="data:image/png;base64,__AVATAR__">
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#833178">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Serventia Voz">
<link rel="apple-touch-icon" href="icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600;9..144,700&family=Nunito:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root{
    --purple:#833178; --purple-600:#6f2966; --purple-800:#4a1a43; --purple-950:#17121c;
    --lavender:#c79dbf; --lavender-soft:#e7d3e3;
    --gray:#606062; --gray-2:#8a8a8d; --ink:#221c27;
    --paper:#faf7f9; --paper-2:#f2ecf1; --card:#ffffff; --line:#ece3ea;
    --green:#2f9e6f; --teal:#2b8fa6; --amber:#c98a2b; --danger:#b23b3b;
    --shadow:0 1px 2px rgba(74,26,67,.04), 0 12px 34px -18px rgba(74,26,67,.28);
    --shadow-lg:0 30px 70px -34px rgba(74,26,67,.5);
    --r:18px;
    /* aliases legados (o restante do CSS/markup usa esses nomes) */
    --roxo:#833178; --roxo-esc:#4a1a43; --roxo-vivo:#a6459a; --lilas:#c79dbf;
    --cinza:#221c27; --bg:#faf7f9;
  }
  *{ margin:0; padding:0; box-sizing:border-box; }
  html{ scroll-behavior:smooth; }
  body{ background:var(--paper); color:var(--ink);
    font-family:'Nunito',system-ui,-apple-system,sans-serif; line-height:1.55;
    -webkit-font-smoothing:antialiased; overflow-x:hidden; }
  a{ color:inherit; text-decoration:none; }
  .wrap{ max-width:1100px; margin:0 auto; padding:0 20px 56px; }

  /* ===================== TOPO (dark, sticky) ===================== */
  nav{ position:sticky; top:0; z-index:50;
    background:rgba(23,18,28,.72); backdrop-filter:saturate(1.4) blur(12px);
    border-bottom:1px solid rgba(255,255,255,.06); }
  .navwrap{ max-width:1100px; margin:0 auto; padding:0 20px; height:62px;
    display:flex; align-items:center; justify-content:space-between; gap:16px; }
  .brand{ display:flex; align-items:center; gap:11px; }
  .brand img{ height:28px; display:block; filter:drop-shadow(0 3px 8px rgba(0,0,0,.35)); }
  .brand-name{ color:#fff; font-weight:800; font-size:18px; letter-spacing:-.01em; }
  .brand-name span{ color:var(--lavender); }
  .selo{ font-family:'JetBrains Mono',monospace; font-size:11px; font-weight:600; letter-spacing:.08em;
    color:var(--lavender-soft); background:rgba(199,157,191,.10);
    border:1px solid rgba(199,157,191,.34); padding:6px 12px; border-radius:999px; }

  /* ===================== HERÓI (dark) ===================== */
  .hero{ position:relative; overflow:hidden; text-align:center; color:#fff;
    padding:52px 26px 46px; border-radius:24px; margin:22px 0;
    background:
      radial-gradient(900px 420px at 78% -20%, rgba(131,49,120,.55), transparent 60%),
      radial-gradient(620px 360px at 6% 6%, rgba(74,26,67,.7), transparent 62%),
      linear-gradient(180deg,#17121c 0%,#1d1622 60%,#231a29 100%);
    border:1px solid rgba(255,255,255,.06);
    box-shadow:0 40px 80px -46px rgba(0,0,0,.7); }
  .hero::before{ content:""; position:absolute; inset:0; pointer-events:none;
    background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),
      linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);
    background-size:48px 48px;
    -webkit-mask-image:radial-gradient(120% 95% at 60% 0%,#000 28%,transparent 76%);
    mask-image:radial-gradient(120% 95% at 60% 0%,#000 28%,transparent 76%); }
  .hero::after{ content:""; position:absolute; left:0; right:0; top:0; height:170px; pointer-events:none;
    background:linear-gradient(180deg,rgba(199,157,191,.16),transparent);
    animation:scan 7s ease-in-out infinite; }
  @keyframes scan{ 0%,100%{ transform:translateY(-30px); opacity:.18 } 50%{ transform:translateY(240px); opacity:.5 } }
  .hero > *{ position:relative; z-index:2; }
  .hero img{ height:50px; margin-bottom:14px; filter:drop-shadow(0 8px 18px rgba(0,0,0,.4)); }
  .hero h1{ font-family:'Fraunces',serif; font-weight:600; letter-spacing:-.015em;
    font-size:clamp(28px,5vw,46px); line-height:1.05; margin-bottom:12px; }
  .hero h1 span{ color:var(--lavender); font-style:italic; font-weight:500; }
  .hero p{ font-size:clamp(15px,2vw,17px); color:#d9cdd6; font-weight:500;
    max-width:600px; margin:0 auto 16px; line-height:1.5; }
  .chips{ display:flex; gap:8px; justify-content:center; flex-wrap:wrap; }
  .chip{ font-size:12.5px; font-weight:700; padding:7px 14px; border-radius:999px;
    color:var(--lavender-soft); background:rgba(199,157,191,.12);
    border:1px solid rgba(199,157,191,.34); }
  .chip.conf{ background:rgba(199,157,191,.22); color:#fff; }
  .conform{ margin-top:14px; font-size:12.5px; color:#b6a7b3; max-width:620px;
    margin-left:auto; margin-right:auto; line-height:1.5; }
  .conform b{ color:#d9cdd6; }

  /* ===================== GRID DE CARDS ===================== */
  .grid{ display:grid; grid-template-columns:1fr 1fr; gap:22px; }
  @media(max-width:820px){ .grid{ grid-template-columns:1fr; } }
  .card{ background:var(--card); border:1.5px solid var(--line); border-radius:var(--r);
    padding:24px; box-shadow:var(--shadow); }
  .titulo{ font-weight:800; color:var(--ink); font-size:15px; margin-bottom:14px;
    display:flex; align-items:center; gap:9px; letter-spacing:-.01em; }
  .num{ background:linear-gradient(150deg,var(--purple),var(--purple-600)); color:#fff;
    width:23px; height:23px; border-radius:50%; display:inline-flex; align-items:center;
    justify-content:center; font-size:12px; font-weight:800; flex-shrink:0; }

  /* barra de identidade (e-mail + saldo + planos) */
  .idbar{ display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:16px; }
  input[type=email], input[type=text]{ font-family:inherit; font-size:14.5px; color:var(--ink);
    background:#fff; border:1.5px solid var(--line); border-radius:12px; padding:12px 14px; width:100%;
    transition:.18s; }
  input[type=email]{ flex:1 1 220px; width:auto; }
  input::placeholder{ color:var(--gray-2); }
  input[type=email]:focus, input[type=text]:focus{ outline:0; border-color:var(--purple);
    box-shadow:0 0 0 4px rgba(131,49,120,.1); }
  .saldo{ font-family:'JetBrains Mono',monospace; font-size:12.5px; font-weight:600; color:var(--purple);
    background:var(--paper-2); border:1px solid var(--line); border-radius:999px; padding:8px 13px; white-space:nowrap; }
  .btn-planos{ font-family:inherit; font-weight:800; font-size:13.5px; cursor:pointer; white-space:nowrap;
    color:var(--purple); background:#fff; border:1.5px solid var(--purple); border-radius:11px; padding:10px 15px;
    transition:.18s; }
  .btn-planos:hover{ background:var(--purple); color:#fff; }

  /* área de upload */
  .drop{ border:2px dashed #d9c2db; border-radius:16px; padding:30px 16px; text-align:center;
    color:var(--gray); cursor:pointer; transition:.18s; background:var(--paper); }
  .drop:hover, .drop.over{ border-color:var(--purple); background:#fbf4fa; color:var(--purple); }
  .drop .ico{ font-size:26px; }
  .drop b{ color:var(--purple); }
  .formatos{ font-family:'JetBrains Mono',monospace; font-size:10.5px; color:var(--gray-2);
    margin-top:8px; line-height:1.5; word-break:break-word; }
  .arq{ font-weight:700; font-size:13px; color:var(--purple); margin-top:8px; }

  /* fila de vários áudios */
  .fila-audios{ list-style:none; margin:12px 0 0; padding:0; display:none; }
  .fila-item{ display:flex; align-items:center; gap:8px; background:#fff; border:1.5px solid var(--line);
    border-radius:12px; padding:9px 11px; margin:8px 0; box-shadow:var(--shadow); }
  .fila-num{ flex:0 0 24px; height:24px; border-radius:50%;
    background:linear-gradient(150deg,var(--purple),var(--purple-600)); color:#fff;
    font-size:12px; font-weight:800; display:flex; align-items:center; justify-content:center; }
  .fila-nome{ flex:1; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;
    font-size:13px; font-weight:600; color:var(--ink); }
  .fila-acoes{ display:flex; gap:4px; }
  .fila-mini{ border:1.5px solid var(--line); background:#fff; color:var(--purple); border-radius:8px;
    width:30px; height:28px; cursor:pointer; font-size:13px; transition:.15s; }
  .fila-mini:hover{ background:#f6eaf8; border-color:var(--lavender); }
  .fila-mini:disabled{ opacity:.35; cursor:default; }
  .fila-mini.fila-rem{ color:var(--danger); }
  .fila-dica{ display:none; font-size:12px; color:var(--gray); margin:8px 2px 0; }

  .ou{ text-align:center; color:var(--gray-2); font-weight:700; font-size:12px;
    letter-spacing:.1em; margin:16px 0 6px; }
  .opcoes{ margin:14px 0 4px; display:flex; flex-direction:column; gap:10px; }
  .op{ display:flex; align-items:center; gap:8px; font-size:14px; font-weight:600;
    color:var(--gray); cursor:pointer; }
  .op input{ width:16px; height:16px; accent-color:var(--purple); flex-shrink:0; }
  .op-dobro{ font-size:11.5px; font-weight:700; color:var(--purple); background:rgba(131,49,120,.08);
    border:1px solid rgba(131,49,120,.2); border-radius:999px; padding:2px 9px; }

  /* botão principal */
  .btn{ width:100%; margin-top:16px; font-family:inherit; font-weight:800; font-size:15.5px; cursor:pointer;
    color:#fff; border:0; border-radius:13px; padding:15px 20px;
    background:linear-gradient(135deg,var(--purple),var(--purple-600));
    box-shadow:0 14px 28px -14px rgba(131,49,120,.7); transition:.2s; }
  .btn:hover{ transform:translateY(-2px); box-shadow:0 18px 34px -14px rgba(131,49,120,.8); }
  .btn:disabled{ opacity:.7; cursor:default; transform:none; }
  .btn.processando{ opacity:.85; }

  /* saída da transcrição */
  .saida{ background:#fff; border:1.5px solid var(--line); border-radius:14px; padding:16px 18px;
    min-height:220px; max-height:520px; overflow:auto; font-size:14px; line-height:1.6; color:var(--ink); }
  .saida.vazio{ color:var(--gray-2); display:flex; align-items:center; justify-content:center;
    text-align:center; font-weight:500; }
  .tempo{ font-family:'JetBrains Mono',monospace; font-size:12px; font-weight:600; color:var(--purple); }
  .hash-linha{ margin-top:14px; padding:8px 10px; background:var(--paper-2); border:1px solid var(--line);
    border-radius:9px; font-family:'JetBrains Mono',monospace; font-size:10.5px; color:var(--gray);
    word-break:break-all; }
  .hash-linha span{ color:var(--purple); }
  .bloco-audio{ margin:0 0 14px; padding:0 0 12px; border-bottom:1px dashed var(--line); }
  .bloco-audio:last-child{ border-bottom:0; }
  .bloco-tit{ font-weight:800; color:var(--purple); font-size:13.5px; margin-bottom:6px; letter-spacing:-.01em; }
  .bloco-hash{ font-weight:500; font-size:11px; color:var(--gray-2); font-family:'JetBrains Mono',monospace; }

  /* progresso */
  .carregando{ display:flex; align-items:center; gap:12px; color:var(--gray); font-weight:600; font-size:14px; }
  .spin{ width:22px; height:22px; border:3px solid var(--line); border-top-color:var(--purple);
    border-radius:50%; animation:spin .8s linear infinite; flex-shrink:0; }
  @keyframes spin{ to{ transform:rotate(360deg); } }
  .barra{ margin-top:14px; height:6px; background:var(--paper-2); border-radius:999px; overflow:hidden; }
  .barra i{ display:block; height:100%; width:40%; border-radius:999px;
    background:linear-gradient(90deg,var(--purple),var(--lavender)); animation:slide 1.4s ease-in-out infinite; }
  @keyframes slide{ 0%{ margin-left:-40% } 100%{ margin-left:100% } }

  /* botões de download */
  .baixar{ display:flex; gap:9px; flex-wrap:wrap; margin-top:14px; }
  .bx{ font-family:inherit; font-weight:700; font-size:13px; cursor:pointer; padding:10px 14px;
    border-radius:10px; border:1.5px solid var(--line); background:#fff; color:var(--gray); transition:.15s; }
  .bx:hover:not(:disabled){ border-color:var(--lavender); color:var(--purple); transform:translateY(-1px); }
  .bx:disabled{ opacity:.45; cursor:default; }
  .bx-minuta{ border-color:rgba(131,49,120,.3); color:var(--purple); background:rgba(131,49,120,.05); }
  .bx-audio{ border-color:rgba(47,158,111,.35); color:#1e7a50; background:rgba(47,158,111,.10); font-weight:800; }
  .bx-audio:hover:not(:disabled){ border-color:var(--green); color:#166b45; }
  .bloco-baixar{ display:inline-flex; align-items:center; gap:6px; margin-top:8px; font-size:12px; font-weight:800;
    color:#1e7a50; background:rgba(47,158,111,.10); border:1px solid rgba(47,158,111,.35);
    border-radius:9px; padding:5px 10px; cursor:pointer; }
  .bloco-baixar:hover{ background:rgba(47,158,111,.18); }

  /* Chamada: Qualificar requerentes com IA */
  .qualifica-card{ background:
      radial-gradient(500px 200px at 90% 0%,rgba(199,157,191,.18),transparent 60%),
      linear-gradient(135deg,var(--purple-800),var(--purple) 70%,var(--purple-600));
    color:#fff; border-radius:20px; padding:22px 24px; margin:20px 0; display:flex;
    align-items:center; gap:18px; flex-wrap:wrap; box-shadow:0 24px 50px -30px rgba(74,26,67,.7); }
  .qualifica-txt{ flex:1 1 260px; }
  .qualifica-tit{ font-weight:800; font-size:18px; letter-spacing:-.01em; }
  .qualifica-sub{ font-size:14px; opacity:.92; margin-top:5px; line-height:1.5; }
  .qualifica-btn{ flex:0 0 auto; background:#fff; color:var(--purple); font-weight:800; font-size:15px;
    text-decoration:none; padding:14px 22px; border-radius:12px; transition:.18s; white-space:nowrap; cursor:pointer; }
  .qualifica-btn:hover{ transform:translateY(-2px); box-shadow:0 12px 26px -12px rgba(0,0,0,.5); }

  /* ===================== MODAL DE PLANOS ===================== */
  .modal-planos{ position:fixed; inset:0; z-index:100; display:none; align-items:flex-start;
    justify-content:center; padding:6vh 16px 16px; }
  .modal-planos.aberto{ display:flex; }
  .modal-fundo{ position:absolute; inset:0; background:rgba(23,18,28,.55); backdrop-filter:blur(6px); }
  .modal-caixa{ position:relative; width:100%; max-width:620px; background:var(--card);
    border:1px solid var(--line); border-radius:20px; padding:24px; max-height:88vh; overflow:auto;
    box-shadow:0 40px 90px -30px rgba(0,0,0,.55); animation:pop .18s ease; }
  @keyframes pop{ from{ transform:translateY(-8px) scale(.985); opacity:0 } }
  .modal-x{ position:absolute; top:14px; right:14px; width:34px; height:34px; border-radius:10px;
    border:1px solid var(--line); background:#fff; color:var(--gray); cursor:pointer; font-size:15px; }
  .modal-x:hover{ background:var(--paper-2); color:var(--ink); }
  .cupons{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:6px 0 8px; }
  @media(max-width:520px){ .cupons{ grid-template-columns:1fr; } }
  .cupom-info{ font-size:12.5px; font-weight:700; color:var(--green); min-height:16px; margin:2px 2px 8px; }
  .periodo-toggle, .metodo-toggle{ display:inline-flex; background:var(--paper-2); border:1px solid var(--line);
    border-radius:12px; padding:4px; gap:4px; margin:6px 0; }
  .per-op, .met-op{ font-family:inherit; font-weight:700; font-size:13.5px; cursor:pointer; border:0;
    background:transparent; color:var(--gray); padding:9px 16px; border-radius:9px; transition:.15s; }
  .per-op.ativo, .met-op.ativo{ background:#fff; color:var(--purple); box-shadow:var(--shadow); }
  .per-op span{ color:var(--green); font-weight:800; font-size:11px; }
  .pacotes{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin:12px 0; }
  @media(max-width:560px){ .pacotes{ grid-template-columns:1fr; } }
  .pacote{ position:relative; background:#fff; border:1.5px solid var(--line); border-radius:16px; padding:22px 16px 18px;
    text-align:center; box-shadow:var(--shadow); transition:.18s; }
  .pacote:hover{ border-color:var(--lavender); transform:translateY(-3px); box-shadow:var(--shadow-lg); }
  .pacote.destaque{ border-color:var(--purple); box-shadow:0 20px 44px -24px rgba(131,49,120,.55); }
  .pkg-badge{ position:absolute; top:-11px; left:50%; transform:translateX(-50%); white-space:nowrap;
    font-family:'JetBrains Mono',monospace; font-size:10px; font-weight:700; letter-spacing:.06em; text-transform:uppercase;
    color:#fff; background:linear-gradient(135deg,var(--purple),var(--purple-600)); padding:4px 12px; border-radius:999px;
    box-shadow:0 6px 14px -6px rgba(131,49,120,.7); }
  .pkg-badge.verde{ background:linear-gradient(135deg,var(--green),#1e9d55); }
  .pacote .min{ font-family:'Fraunces',serif; font-weight:600; font-size:30px; color:var(--ink); line-height:1; }
  .pacote .min small{ font-family:'Nunito',sans-serif; font-size:13px; font-weight:700; color:var(--gray-2); }
  .pacote .preco-cheio{ font-size:12.5px; color:var(--gray-2); text-decoration:line-through; margin-top:8px; }
  .pacote .preco{ font-weight:800; font-size:18px; color:var(--purple); margin-top:2px; }
  .pacote .preco-min{ font-size:11px; color:var(--gray-2); font-weight:700; margin-top:3px; }
  .pacote .preco-obs{ font-size:11.5px; color:var(--gray-2); margin-top:2px; }
  .tag-cnb{ font-family:'JetBrains Mono',monospace; font-size:10px; font-weight:700; color:var(--green);
    background:rgba(47,158,111,.12); border-radius:6px; padding:2px 6px; margin-left:4px; }
  .pacote button{ width:100%; margin-top:12px; font-family:inherit; font-weight:800; font-size:14px; cursor:pointer;
    color:#fff; border:0; border-radius:11px; padding:11px; background:linear-gradient(135deg,var(--purple),var(--purple-600));
    transition:.18s; }
  .pacote button:hover{ transform:translateY(-1px); box-shadow:0 12px 22px -12px rgba(131,49,120,.7); }
  /* checkout profissional */
  .co-head{ display:flex; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap; margin:0 4px 2px; }
  .co-sub{ font-size:12.5px; color:var(--gray); margin:0 4px 14px; }
  .co-seguro{ display:inline-flex; align-items:center; gap:6px; font-size:11.5px; font-weight:800; color:var(--green);
    background:rgba(47,158,111,.10); border:1px solid rgba(47,158,111,.3); border-radius:999px; padding:5px 11px; }
  .co-step{ font-family:'JetBrains Mono',monospace; font-size:11px; font-weight:700; letter-spacing:.1em; text-transform:uppercase;
    color:var(--purple); margin:18px 4px 10px; }
  .co-trust{ display:flex; align-items:center; justify-content:center; gap:8px 16px; flex-wrap:wrap; margin-top:14px;
    padding-top:14px; border-top:1px solid var(--line); font-size:11.5px; color:var(--gray-2); }
  .co-trust b{ color:var(--ink); }
  .co-trust .mp{ font-weight:800; color:#009ee3; }
  .notas-planos{ font-size:12px; color:var(--gray); line-height:1.7; background:var(--paper-2);
    border:1px solid var(--line); border-radius:12px; padding:12px 14px; margin-top:6px; }
  .boleto-form{ display:none; margin-top:12px; }
  .boleto-form.aberto{ display:block; }
  .bf-aviso{ font-size:12.5px; color:var(--gray); margin-bottom:8px; }
  .bf-grid{ display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  .bf-2col{ grid-column:1/-1; }
  @media(max-width:520px){ .bf-grid{ grid-template-columns:1fr; } .bf-2col{ grid-column:auto; } }
  .pixbox{ margin-top:14px; text-align:center; display:none; }
  #pixvalor{ font-weight:800; color:var(--ink); margin:2px 0 10px; }
  #pixqr{ width:210px; max-width:80%; border-radius:12px; border:1px solid var(--line); }
  .pixcopia{ display:flex; gap:8px; margin-top:10px; }
  .pixcopia input{ flex:1; }
  .pixcopia button{ font-family:inherit; font-weight:700; font-size:13px; cursor:pointer; border:0; color:#fff;
    background:var(--purple); border-radius:10px; padding:0 16px; }
  .boleto-abrir{ display:inline-block; font-weight:800; color:var(--purple); background:rgba(131,49,120,.06);
    border:1.5px solid rgba(131,49,120,.3); border-radius:11px; padding:12px 18px; }
  #pixespera{ font-size:13px; color:var(--gray); margin-top:14px; display:flex; align-items:center;
    justify-content:center; gap:9px; }
  .pixspin{ width:16px; height:16px; border:2px solid var(--line); border-top-color:var(--purple);
    border-radius:50%; display:inline-block; animation:spin .8s linear infinite; }
  .pixatualizar{ margin-top:16px; font-family:inherit; font-weight:800; font-size:14px; cursor:pointer; color:#fff;
    border:0; border-radius:11px; padding:12px 20px; background:linear-gradient(135deg,var(--green),#1e9d55); }
  #pixsucesso{ text-align:center; padding:10px; }
  #pixsucesso .ok-ic{ font-size:44px; }
  #pixsucesso .ok-tit{ font-family:'Fraunces',serif; font-weight:600; font-size:22px; color:var(--ink); margin-top:8px; }
  #pixsucesso .ok-sub{ color:var(--gray); font-size:14px; margin-top:6px; }

  /* ===================== LISTA DE ARQUIVOS ===================== */
  .lista{ margin-top:26px; }
  .vazia-lista{ text-align:center; color:var(--gray); padding:26px 16px; font-weight:500; }
  .linha{ display:grid; grid-template-columns:18px minmax(0,1fr) 56px 92px 336px; align-items:center;
    column-gap:14px; padding:11px 6px; border-bottom:1px solid var(--line); }
  .linha:last-child{ border-bottom:0; }
  .play{ color:var(--purple); font-size:13px; text-align:center; }
  .linha-nome{ display:flex; align-items:center; gap:8px; min-width:0; }
  .linha .nome{ font-weight:700; font-size:14px; color:var(--ink); min-width:0;
    overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
  .ref-cliente{ flex:0 0 auto; font-size:11px; font-weight:700; color:var(--teal); background:rgba(43,143,166,.1);
    border-radius:999px; padding:3px 9px; white-space:nowrap; }
  .min-usado{ font-family:'JetBrains Mono',monospace; font-size:11.5px; color:var(--gray);
    text-align:right; white-space:nowrap; }
  .linha .data{ font-family:'JetBrains Mono',monospace; font-size:11.5px; color:var(--gray-2);
    text-align:right; white-space:nowrap; }
  /* cada botão em uma coluna fixa — alinha em grade e reserva o lugar do "Áudio" */
  .acoes{ display:grid; grid-template-columns:58px 52px 72px 100px 30px; gap:6px; align-items:center; }
  .mini{ font-family:inherit; font-weight:700; font-size:12px; cursor:pointer; border:1.5px solid var(--line);
    background:#fff; color:var(--gray); border-radius:9px; height:30px; width:100%; min-width:0; padding:0 6px;
    display:inline-flex; align-items:center; justify-content:center; gap:4px; white-space:nowrap; transition:.15s; }
  .mini:hover{ border-color:var(--lavender); color:var(--purple); }
  .mini-vazio{ display:block; }
  .mini-minuta{ color:var(--purple); border-color:rgba(131,49,120,.3); }
  .mini-audio{ color:#1e7a50; border-color:rgba(47,158,111,.35); background:rgba(47,158,111,.08); }
  .mini-audio:hover{ background:rgba(47,158,111,.16); border-color:var(--green); }
  .mini-del{ color:var(--danger); padding:0; }
  @media(max-width:680px){
    .linha{ display:flex; flex-wrap:wrap; align-items:center; gap:6px 12px; }
    .play{ display:none; }
    .linha-nome{ flex:1 1 100%; }
    .min-usado, .linha .data{ text-align:left; }
    .acoes{ display:flex; width:100%; justify-content:flex-start; flex-wrap:wrap; gap:6px; margin-top:4px; }
    .mini{ width:auto; min-width:54px; padding:0 12px; }
    .mini-del{ width:34px; min-width:0; }
    .mini-vazio{ display:none; }
  }

  /* ===================== PASSOS ===================== */
  .passos{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; margin:30px 0; }
  @media(max-width:760px){ .passos{ grid-template-columns:1fr; } }
  .passo{ background:var(--card); border:1.5px solid var(--line); border-radius:16px; padding:22px;
    box-shadow:var(--shadow); }
  .passo .n{ font-family:'JetBrains Mono',monospace; font-size:13px; font-weight:600; color:var(--purple);
    background:var(--paper-2); border:1px solid var(--line); width:40px; height:40px; border-radius:11px;
    display:flex; align-items:center; justify-content:center; margin-bottom:12px; }
  .passo h3{ font-size:16px; font-weight:800; color:var(--ink); margin-bottom:6px; letter-spacing:-.01em; }
  .passo p{ font-size:13.5px; color:var(--gray); font-weight:500; line-height:1.5; }

  /* aviso de privacidade */
  .aviso{ background:linear-gradient(120deg,rgba(131,49,120,.06),rgba(199,157,191,.12));
    border:1.5px dashed var(--lavender); border-radius:16px; padding:18px 22px; margin:24px 0;
    font-size:13.5px; color:var(--gray); font-weight:500; line-height:1.6; }
  .aviso b{ color:var(--ink); }

  /* buscador da lista */
  #buscaArquivos{ background:#fff; }

  /* ===================== RODAPÉ ===================== */
  footer{ background:var(--purple-950); color:#c9bcc6; border-radius:22px; padding:30px 26px; margin-top:10px;
    text-align:center; font-size:13.5px; line-height:1.7; }
  footer a{ color:var(--lavender-soft); font-weight:700; }
  footer a:hover{ color:#fff; }

  /* ===================== FAB WHATSAPP ===================== */
  .whats-flut{ position:fixed; right:22px; bottom:22px; z-index:80; display:flex; align-items:center; gap:8px;
    background:linear-gradient(135deg,#2fb96b,#1e9d55); color:#fff; font-weight:800; font-size:14px;
    padding:12px 18px; border-radius:999px; box-shadow:0 16px 34px -12px rgba(30,157,85,.7); transition:.22s; }
  .whats-flut:hover{ transform:translateY(-2px); box-shadow:0 20px 40px -12px rgba(30,157,85,.85); }
  .whats-flut svg{ width:24px; height:24px; }
  @media(max-width:520px){ .whats-flut span{ display:none; } .whats-flut{ padding:14px; } }

  @media (prefers-reduced-motion: reduce){
    *{ animation:none!important; transition:none!important; }
  }
</style>
</head>
<body>
<nav>
  <div class="navwrap">
    <a class="brand" href="#">
      <img src="data:image/png;base64,__AVATAR__" alt="Serventia.ai">
      <span class="brand-name">Serventia<span>.ai</span></span>
    </a>
    <span class="selo">⚡ Transcrição com IA</span>
  </div>
</nav>

<div class="wrap">
  <section class="hero">
    <img src="data:image/png;base64,__AVATAR__" alt="Serventia">
    <h1>Áudio e vídeo viram <span>texto com tempo</span></h1>
    <p>Transcreva áudios do WhatsApp, vídeos do YouTube e qualquer gravação — com marcação
       de tempo do diálogo e download em Word e TXT. Feito para cartórios e serventias.</p>
    <div class="chips">
      <span class="chip">🎧 Whisper large-v3</span>
      <span class="chip">⏱️ Tempo do diálogo</span>
      <span class="chip">📄 Word &amp; TXT · Pré-minuta</span>
      <span class="chip conf">⚖️ Provimento CNJ 149/2023</span>
      <span class="chip conf">🔒 LGPD</span>
    </div>
    <div class="conform">Pensado para o foro extrajudicial: em conformidade com a LGPD e alinhado às
      normas do <b>Provimento CNJ nº 149/2023</b> (Código Nacional de Normas — Foro Extrajudicial).</div>
  </section>

  <div class="grid">
    <div class="card">
      <div class="idbar">
        <input type="email" id="email" placeholder="Seu e-mail (identifica seu saldo)">
        <span class="saldo" id="saldo">Saldo: — min</span>
        <button class="btn-planos" type="button" onclick="abrirPlanos()">💳 Pacotes e planos</button>
      </div>
      <div class="titulo"><span class="num">1</span> Enviar áudio(s) ou vídeo</div>
      <div class="drop" id="drop">
        <div class="ico">⬆️</div>
        <div>Arraste o(s) áudio(s) aqui<br>ou <b>clique para escolher</b> (pode selecionar vários)</div>
        <div class="formatos">MP3, MP4, WAV, AAC, M4A, WEBM, FLAC, OPUS, AVI, M4V, MPEG, MOV,
          OGV, MPG, WMV, OGM, OGG, AU, WMA, AIFF, OGA, AMR, MKV…</div>
        <div class="arq" id="nomeArq"></div>
        <input type="file" id="arquivo" hidden multiple accept="audio/*,video/*,.mp3,.mp4,.wav,.aac,.m4a,.webm,.flac,.opus,.avi,.m4v,.mpeg,.mov,.ogv,.mpg,.wmv,.ogm,.ogg,.au,.wma,.aiff,.oga,.amr,.mkv">
      </div>
      <ul class="fila-audios" id="filaAudios"></ul>
      <div class="fila-dica" id="filaDica">📄 Vários áudios viram <b>uma única ata notarial</b>, transcritos na ordem acima (arraste com ▲▼).</div>
      <div class="ou">— OU —</div>
      <div class="titulo" style="margin-top:6px"><span class="num">2</span> Colar link do YouTube</div>
      <input type="text" id="url" placeholder="https://www.youtube.com/watch?v=...">
      <input type="text" id="referencia" style="margin-top:12px"
             placeholder="Referência do cliente (opcional) — CPF, telefone ou nome">
      <div class="opcoes">
        <label class="op"><input type="checkbox" id="ts" checked> Marcação de tempo do diálogo</label>
        <label class="op op-melhorar"><input type="checkbox" id="melhorar"> 🎚️ Melhorar áudio (reduzir ruídos) <span class="op-dobro">gasta o dobro dos minutos</span></label>
      </div>
      <button class="btn" id="btn">Transcrever agora</button>
    </div>

    <div class="card">
      <div class="titulo">📝 Transcrição</div>
      <div class="saida vazio" id="transc">A transcrição, com o tempo de cada fala, aparece aqui...</div>
      <div class="baixar">
        <button class="bx bx-copiar" id="bxCopiar" disabled>📋 Copiar</button>
        <button class="bx bx-word" id="bxWord" disabled>⬇ Word</button>
        <button class="bx bx-txt" id="bxTxt" disabled>⬇ TXT</button>
        <button class="bx bx-minuta" id="bxMinuta" disabled>📄 Pré-minuta</button>
        <button class="bx bx-audio" id="bxAudio" style="display:none">🎧 Baixar áudio melhorado</button>
      </div>
    </div>
  </div>

  <!-- CHAMADA: QUALIFICAR REQUERENTES COM IA (comercial) -->
  <div class="qualifica-card">
    <div class="qualifica-txt">
      <div class="qualifica-tit">✨ Qualifique os requerentes com IA</div>
      <div class="qualifica-sub">Precisa qualificar as partes de uma ata ou escritura com apoio de
        inteligência artificial? Fale agora com o nosso time comercial pelo WhatsApp.</div>
    </div>
    <a class="qualifica-btn" id="btnQualificar" target="_blank" rel="noopener">
      Qualificar os requerentes com IA
    </a>
  </div>

  <!-- MODAL: PACOTES E PLANOS -->
  <div class="modal-planos" id="modalPlanos" aria-hidden="true">
    <div class="modal-fundo" onclick="fecharPlanos()"></div>
    <div class="modal-caixa">
      <button class="modal-x" type="button" onclick="fecharPlanos()" aria-label="Fechar">✕</button>
      <div class="titulo" style="margin:0 4px 4px">💳 Finalizar compra</div>
      <div class="co-sub"><span class="co-seguro">🔒 Pagamento seguro</span> &nbsp; Créditos de minutos para transcrição — sem fidelidade, sem mensalidade obrigatória.</div>

      <div class="co-step">Passo 1 — Escolha o pacote</div>
      <div class="cupons">
        <input type="text" id="cns" placeholder="CNS do cartório (opcional)">
        <input type="text" id="promo" placeholder="Código de desconto da associação (opcional)">
      </div>
      <div id="cupomInfo" class="cupom-info"></div>
      <div class="periodo-toggle" id="periodoToggle">
        <button type="button" class="per-op ativo" data-periodo="mensal">Mensal</button>
        <button type="button" class="per-op" data-periodo="anual">Anual <span>−30%</span></button>
      </div>
      <div class="pacotes" id="pacotes">
        <div class="pacote" data-pacote="avulso" data-min="30" data-base="39.90">
          <div class="min">30<small> min</small></div>
          <div class="preco-cheio" style="display:none"></div>
          <div class="preco"></div>
          <div class="preco-min"></div>
          <div class="preco-obs"></div>
          <button onclick="comprar('avulso')">Comprar</button></div>
        <div class="pacote destaque" data-pacote="padrao" data-min="150" data-base="169.90">
          <span class="pkg-badge">★ Popular</span>
          <div class="min">150<small> min</small></div>
          <div class="preco-cheio" style="display:none"></div>
          <div class="preco"></div>
          <div class="preco-min"></div>
          <div class="preco-obs"></div>
          <button onclick="comprar('padrao')">Comprar</button></div>
        <div class="pacote" data-pacote="serventia" data-min="500" data-base="499.90">
          <span class="pkg-badge verde">Melhor valor</span>
          <div class="min">500<small> min</small></div>
          <div class="preco-cheio" style="display:none"></div>
          <div class="preco"></div>
          <div class="preco-min"></div>
          <div class="preco-obs"></div>
          <button onclick="comprar('serventia')">Comprar</button></div>
      </div>
      <div class="notas-planos">
        🤝 <b>Associados</b> (CNB e parceiros): informe o <b>código da sua associação</b> para o desconto.
        &nbsp;·&nbsp; 📅 <b>Anual</b>: −30%, renova a cada 30 dias por 12 meses (não acumula).
        &nbsp;·&nbsp; ⏳ <b>Mensal</b>: créditos válidos por 30 dias (renova a cada compra).
        &nbsp;·&nbsp; 🧾 <b>NF</b>: solicite por <b>contato@serventia.ai</b>.
      </div>

      <!-- Forma de pagamento -->
      <div class="co-step">Passo 2 — Forma de pagamento</div>
      <div class="metodo-toggle" id="metodoToggle">
        <button type="button" class="met-op ativo" data-metodo="pix">⚡ Pix (na hora)</button>
        <button type="button" class="met-op" data-metodo="boleto">🧾 Boleto</button>
      </div>
      <div class="boleto-form" id="boletoForm">
        <div class="bf-aviso">Dados do pagador (exigidos pelo banco para o boleto):</div>
        <div class="bf-grid">
          <input type="text" id="bf_nome" placeholder="Nome">
          <input type="text" id="bf_sobrenome" placeholder="Sobrenome">
          <input type="text" id="bf_doc" placeholder="CPF ou CNPJ">
          <input type="text" id="bf_cep" placeholder="CEP">
          <input type="text" id="bf_rua" placeholder="Rua / logradouro" class="bf-2col">
          <input type="text" id="bf_numero" placeholder="Número">
          <input type="text" id="bf_bairro" placeholder="Bairro">
          <input type="text" id="bf_cidade" placeholder="Cidade">
          <input type="text" id="bf_uf" placeholder="UF" maxlength="2">
        </div>
        <div class="bf-aviso" style="margin-top:6px">O boleto pode levar até <b>3 dias úteis</b> para
          compensar. Os minutos entram assim que o pagamento for confirmado.</div>
      </div>

      <div class="pixbox" id="pixbox">
        <div id="pixpendente">
          <div id="pixvalor" style="font-weight:700;color:var(--cinza);margin:2px 0 10px"></div>
          <!-- Pix -->
          <div id="viewPix">
            <p style="font-weight:600;color:var(--roxo);margin-bottom:8px">Pague com Pix para creditar na hora:</p>
            <img id="pixqr" alt="QR Pix">
            <div class="pixcopia">
              <input type="text" id="pixcola" readonly>
              <button onclick="copiarPix()">Copiar</button>
            </div>
          </div>
          <!-- Boleto -->
          <div id="viewBoleto" style="display:none">
            <p style="font-weight:600;color:var(--roxo);margin-bottom:8px">Seu boleto foi gerado:</p>
            <a id="boletoLink" class="boleto-abrir" target="_blank" rel="noopener">📄 Abrir / imprimir boleto</a>
            <div class="pixcopia" style="margin-top:10px">
              <input type="text" id="boletoLinha" readonly placeholder="Linha digitável">
              <button onclick="copiarBoleto()">Copiar</button>
            </div>
          </div>
          <div id="pixespera"><span class="pixspin"></span> Aguardando a confirmação do pagamento… a tela fecha sozinha assim que cair.</div>
          <button class="pixatualizar" onclick="atualizarSaldo()">✓ Já paguei — atualizar meu saldo</button>
        </div>
        <div id="pixsucesso" style="display:none"></div>
      </div>
      <div style="font-size:12px;color:#9a7f9c;margin-top:10px">Ao confirmar o pagamento, seus minutos são
        creditados automaticamente.</div>
      <div class="co-trust">
        <span>🔒 <b>Ambiente seguro</b></span>
        <span>Processado por <span class="mp">Mercado&nbsp;Pago</span></span>
        <span>⚡ Pix na hora · 🧾 Boleto</span>
        <span>🧾 Nota fiscal sob solicitação</span>
      </div>
    </div>
  </div>

  <!-- LISTA DE ARQUIVOS TRANSCRITOS -->
  <div class="lista">
    <div class="titulo" style="margin:0 4px 10px">📁 Arquivos transcritos</div>
    <div style="margin:0 0 10px">
      <input type="text" id="buscaArquivos"
             placeholder="🔎 Buscar por referência (CPF, telefone, nome) ou nome do arquivo">
    </div>
    <div class="card">
      <div id="listaArquivos">
        <div class="vazia-lista" id="listaVazia">Nenhum arquivo transcrito ainda. Envie um áudio acima para começar.</div>
      </div>
    </div>
    <div style="font-size:12px;color:#9a7f9c;margin:8px 4px 0">🔒 Por segurança, os arquivos são
      apagados automaticamente após <b>24 horas</b>. Você pode apagar antes clicando no <b>✕</b>.</div>
  </div>

  <div class="passos">
    <div class="passo"><div class="n">01</div><h3>Você envia</h3>
      <p>Um áudio do WhatsApp, um link do YouTube ou qualquer arquivo de áudio/vídeo.</p></div>
    <div class="passo"><div class="n">02</div><h3>A IA transcreve</h3>
      <p>O motor Whisper converte a fala em texto com o tempo de cada diálogo.</p></div>
    <div class="passo"><div class="n">03</div><h3>Você baixa</h3>
      <p>Cada arquivo fica na lista, pronto para baixar em Word ou TXT com os tempos.</p></div>
  </div>

  <div class="aviso">🔒 <b>Privacidade:</b> esta versão de entrada envia o áudio para um serviço
    na nuvem para transcrição e, <b>se você escolher "Melhorar áudio"</b>, também para o serviço
    de melhoria de áudio (Auphonic). Não use com áudios sigilosos de cartório até ativarmos a
    versão local — veja o documento de privacidade do projeto.</div>

  <footer>
    Ao usar, você concorda com os
    <a href="termos.html" target="_blank">Termos de Uso, Segurança e Privacidade (LGPD)</a>.<br>
    Serventia.ai · Tecnologia para serventias extrajudiciais · <b>Versão de entrada</b>
  </footer>
</div>

<!-- Botão flutuante de WhatsApp (suporte) -->
<a class="whats-flut" id="whatsSuporte" target="_blank" rel="noopener"
   aria-label="Falar com o suporte no WhatsApp">
  <svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.71.306 1.263.489 1.695.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893A11.821 11.821 0 0020.885 3.488"/></svg>
  <span>Suporte</span>
</a>

<script>
  // Endereço do backend (Cloudflare Worker) — cole aqui a URL do seu Worker após o deploy.
  // Ex.: "https://serventia-voz-worker.SEU-usuario.workers.dev"
  const SERVENTIA_API = "https://serventia-voz-worker.serventias-ia.workers.dev";
  const emailEl = () => document.getElementById('email').value.trim();

  // ---- Login por código no e-mail (protege o saldo) ----
  // O servidor só pede o código quando o login está ligado (responde 401 com login:true).
  // A "chave de sessão" fica guardada neste aparelho, junto com o e-mail a que pertence.
  function sessaoSalva(){
    try { const s = JSON.parse(localStorage.getItem('serventia_sessao') || 'null');
          return (s && s.token && s.email && s.email.toLowerCase() === emailEl().toLowerCase()) ? s.token : null;
    } catch(e){ return null; }
  }
  function esquecerSessao(){ try { localStorage.removeItem('serventia_sessao'); } catch(e){} }
  async function fazerLogin(){
    const email = emailEl();
    if (!email){ alert('Informe seu e-mail.'); return false; }
    const r1 = await fetch(SERVENTIA_API + '/api/entrar', { method:'POST',
      headers:{'Content-Type':'application/json'}, body: JSON.stringify({ email }) });
    const d1 = await r1.json().catch(() => ({}));
    if (!r1.ok){ alert(d1.error || 'Não consegui enviar o código.'); return false; }
    for (let tent = 0; tent < 3; tent++){
      const codigo = prompt('Para proteger seu saldo, enviamos um código de 6 dígitos para ' + email
        + '.\nDigite o código abaixo (confira também a caixa de spam):');
      if (codigo === null) return false;
      const r2 = await fetch(SERVENTIA_API + '/api/confirmar', { method:'POST',
        headers:{'Content-Type':'application/json'}, body: JSON.stringify({ email, codigo }) });
      const d2 = await r2.json().catch(() => ({}));
      if (r2.ok && d2.token){
        try { localStorage.setItem('serventia_sessao', JSON.stringify({ email, token: d2.token })); } catch(e){}
        return true;
      }
      alert(d2.error || 'Código incorreto.');
      if (/vencido/i.test(d2.error || '')) return false;
    }
    return false;
  }
  // fetch para o servidor com a chave de sessão; se o servidor pedir login, faz e tenta de novo
  async function apiFetch(caminho, opcoes = {}, podeLogar = true){
    const montar = () => {
      const o = Object.assign({}, opcoes, { headers: Object.assign({}, opcoes.headers || {}) });
      const t = sessaoSalva(); if (t) o.headers['Authorization'] = 'Bearer ' + t;
      return o;
    };
    let r = await fetch(SERVENTIA_API + caminho, montar());
    if (r.status === 401 && podeLogar){
      const d = await r.clone().json().catch(() => ({}));
      if (d.login){ esquecerSessao(); if (await fazerLogin()) r = await fetch(SERVENTIA_API + caminho, montar()); }
    }
    return r;
  }

  // ---- WhatsApp (suporte + comercial) ----
  const WHATSAPP = "5531998250077"; // +55 31 99825-0077
  const waLink = (msg) => "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(msg);
  (function(){
    const sup = document.getElementById('whatsSuporte');
    if (sup) sup.href = waLink("Olá! Preciso de suporte no Serventia.ai.");
    const qual = document.getElementById('btnQualificar');
    if (qual) qual.href = waLink("Olá! Tenho interesse em qualificar os requerentes com IA. Podem me explicar?");
  })();

  const drop = document.getElementById('drop');
  const inputArq = document.getElementById('arquivo');
  const nomeArq = document.getElementById('nomeArq');
  const btn = document.getElementById('btn');
  const transc = document.getElementById('transc');
  const bxWord = document.getElementById('bxWord');
  const bxTxt = document.getElementById('bxTxt');
  const bxCopiar = document.getElementById('bxCopiar');
  const bxMinuta = document.getElementById('bxMinuta');
  const bxAudio = document.getElementById('bxAudio');
  const listaArquivos = document.getElementById('listaArquivos');
  const listaVazia = document.getElementById('listaVazia');

  // Baixa o áudio melhorado (o Worker faz a ponte segura com o Auphonic)
  function baixarAudioMelhorado(uuid){
    if (!uuid || !SERVENTIA_API) return;
    const a = document.createElement('a');
    a.href = SERVENTIA_API + '/api/audio-melhorado?uuid=' + encodeURIComponent(uuid);
    a.target = '_blank'; a.rel = 'noopener';
    document.body.appendChild(a); a.click(); a.remove();
  }

  let textoAtual = "";        // transcrição atual (com tempos)
  let arquivos = [];          // histórico: {nome, data, texto, ...}
  let filaAudios = [];        // fila de áudios da ata atual: {id, file, nome}
  let seqAudio = 0;
  const filaEl = document.getElementById('filaAudios');
  const filaDicaEl = document.getElementById('filaDica');

  drop.addEventListener('click', () => inputArq.click());
  drop.addEventListener('dragover', e => { e.preventDefault(); drop.classList.add('over'); });
  drop.addEventListener('dragleave', () => drop.classList.remove('over'));
  drop.addEventListener('drop', e => {
    e.preventDefault(); drop.classList.remove('over');
    if (e.dataTransfer.files.length){ adicionarArquivos(e.dataTransfer.files); }
  });
  inputArq.addEventListener('change', () => { adicionarArquivos(inputArq.files); inputArq.value = ''; });

  // Acrescenta arquivos à fila (não substitui) — assim dá para montar uma ata com vários áudios.
  function adicionarArquivos(fileList){
    for (const f of Array.from(fileList || [])){
      filaAudios.push({ id: ++seqAudio, file: f, nome: f.name });
    }
    renderFila();
  }
  function moverAudio(id, dir){
    const i = filaAudios.findIndex(x => x.id === id), j = i + dir;
    if (i < 0 || j < 0 || j >= filaAudios.length) return;
    const tmp = filaAudios[i]; filaAudios[i] = filaAudios[j]; filaAudios[j] = tmp;
    renderFila();
  }
  function removerAudio(id){ filaAudios = filaAudios.filter(x => x.id !== id); renderFila(); }
  function atualizarRotuloBtn(){
    if (filaAudios.length >= 2) btn.textContent = 'Transcrever ' + filaAudios.length + ' áudios e gerar ata';
    else btn.textContent = 'Transcrever agora';
  }
  function renderFila(){
    if (nomeArq) nomeArq.textContent = '';
    if (!filaEl) return;
    filaEl.innerHTML = '';
    if (!filaAudios.length){
      filaEl.style.display = 'none';
      if (filaDicaEl) filaDicaEl.style.display = 'none';
      atualizarRotuloBtn(); return;
    }
    filaEl.style.display = 'block';
    if (filaDicaEl) filaDicaEl.style.display = filaAudios.length >= 2 ? 'block' : 'none';
    filaAudios.forEach((a, idx) => {
      const li = document.createElement('li'); li.className = 'fila-item';
      li.innerHTML =
        '<span class="fila-num">' + (idx + 1) + '</span>'
        + '<span class="fila-nome" title="' + escapar(a.nome) + '">' + escapar(a.nome) + '</span>'
        + '<span class="fila-acoes">'
        +   '<button type="button" class="fila-mini" data-up="' + a.id + '" ' + (idx === 0 ? 'disabled' : '') + ' title="Subir">▲</button>'
        +   '<button type="button" class="fila-mini" data-down="' + a.id + '" ' + (idx === filaAudios.length - 1 ? 'disabled' : '') + ' title="Descer">▼</button>'
        +   '<button type="button" class="fila-mini fila-rem" data-rem="' + a.id + '" title="Remover">✕</button>'
        + '</span>';
      filaEl.appendChild(li);
    });
    filaEl.querySelectorAll('[data-up]').forEach(b => b.onclick = () => moverAudio(+b.dataset.up, -1));
    filaEl.querySelectorAll('[data-down]').forEach(b => b.onclick = () => moverAudio(+b.dataset.down, +1));
    filaEl.querySelectorAll('[data-rem]').forEach(b => b.onclick = () => removerAudio(+b.dataset.rem));
    atualizarRotuloBtn();
  }

  function hoje(){ const d = new Date();
    return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+d.getFullYear(); }

  // ---- geração de arquivos no navegador ----
  function baixarTxt(nome, texto){
    const blob = new Blob([texto], {type:'text/plain;charset=utf-8'});
    baixarBlob(blob, nome.replace(/\.[^.]+$/,'') + '.txt');
  }
  function baixarWord(nome, texto){
    // .doc simples que o Word abre (HTML com cabeçalho Word)
    const linhas = texto.split('\n').map(l => {
      const m = l.match(/^\[(\d\d:\d\d)\]\s*(.*)$/);
      if (m) return '<p><b style="color:#833178">['+m[1]+']</b> '+escapar(m[2])+'</p>';
      return '<p>'+escapar(l)+'</p>';
    }).join('');
    const html = '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8">'
      + '<style>body{font-family:Calibri,Arial;font-size:12pt}h2{color:#833178}</style></head><body>'
      + '<h2>Transcrição — Serventia.ai</h2><p><i>Arquivo: '+escapar(nome)+'</i></p><hr>'+linhas+'</body></html>';
    const blob = new Blob(['\ufeff', html], {type:'application/msword'});
    baixarBlob(blob, nome.replace(/\.[^.]+$/,'') + '.doc');
  }

  // ---- pr\u00e9-minuta: encaixa a transcri\u00e7\u00e3o dentro de um modelo de Ata Notarial ----
  function baixarPreMinuta(nome, texto, hash){
    // transcri\u00e7\u00e3o em par\u00e1grafos (com destaque no tempo)
    const trans = texto.split('\n').map(l => {
      const m = l.match(/^\[(\d\d:\d\d)\]\s*(.*)$/);
      if (m) return '<p style="margin:4px 0"><b>['+m[1]+']</b> '+escapar(m[2])+'</p>';
      const t = escapar(l);
      return t ? '<p style="margin:4px 0">'+t+'</p>' : '';
    }).join('');

    const temHash = hash && hash.length === 64;
    const hashTxt = temHash ? hash
      : '[resumo criptogr\u00e1fico n\u00e3o dispon\u00edvel \u2014 conte\u00fado obtido por link/URL]';

    const P = 'margin:0 0 10pt 0;text-align:justify;text-indent:1.25cm';
    const html =
      '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8">'
      + '<style>'
      + '@page{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}'
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000}'
      + 'h1{font-size:12pt;text-align:center;font-weight:bold;margin:0 0 14pt 0}'
      + 'p{'+P+'}'
      + '.c{text-align:center;text-indent:0}'
      + '.sel{text-align:center;text-indent:0;font-weight:bold;margin:14pt 0}'
      + '.trans{border:1px solid #999;padding:10pt 12pt;margin:0 0 12pt 0;text-indent:0}'
      + '.trans p{text-indent:0;text-align:left}'
      + '.aviso{font-style:italic}'
      + '.hashbox{border:1px solid #999;padding:8pt 12pt;margin:0 0 12pt 0;text-indent:0;'
      +   'font-family:"Courier New",monospace;font-size:10.5pt;word-break:break-all}'
      + '.assin{text-align:center;text-indent:0;margin-top:36pt}'
      + '</style></head><body>'

      + '<h1>ATA NOTARIAL</h1>'

      + '<p>SAIBAM quantos esta ata notarial virem que, aos [____] dias do m\u00eas de '
      + '[__________] do ano de [______] ([_____________]), nesta cidade de [Cidade], '
      + 'Estado de [Estado], no [Nome da Serventia / Of\u00edcio de Notas], perante mim, '
      + '[Nome do Tabeli\u00e3o / Substituto], [Tabeli\u00e3o de Notas / Escrevente Substituto], '
      + 'compareceu como REQUERENTE: [nome completo], [nacionalidade], [estado civil], '
      + '[profiss\u00e3o], portador(a) da C\u00e9dula de Identidade n\u00ba [________], inscrito(a) no '
      + 'CPF sob o n\u00ba [___.___.___-__], residente e domiciliado(a) em [endere\u00e7o completo]; '
      + 'reconhecido(a) por mim como o(a) pr\u00f3prio(a), do que dou f\u00e9.</p>'

      + '<p>E, por ele(a) REQUERENTE, me foi solicitada a lavratura da presente ATA '
      + 'NOTARIAL, para o fim de fazer constar, de forma aut\u00eantica, o conte\u00fado do(s) '
      + 'arquivo(s) de \u00e1udio a mim apresentado(s), o(s) qual(is) fica(m) arquivado(s) '
      + 'nesta serventia. Nos termos dos artigos 215 e 217 do C\u00f3digo Civil, do artigo '
      + '384 do C\u00f3digo de Processo Civil e do artigo 6\u00ba, inciso III, da Lei n\u00ba '
      + '8.935/1994, passo a transcrever, com fidelidade, o teor do(s) \u00e1udio(s) '
      + 'apresentado(s), relativo(s) ao arquivo <b>' + escapar(nome) + '</b>.</p>'

      + '<p>Para fins de identifica\u00e7\u00e3o e de aferi\u00e7\u00e3o da integridade do conte\u00fado '
      + 'apresentado, fa\u00e7o constar que sobre o referido arquivo foi calculado o '
      + 'respectivo resumo criptogr\u00e1fico (fun\u00e7\u00e3o hash SHA-256), a seguir transcrito, '
      + 'o qual permite verificar, a qualquer tempo, se o arquivo examinado \u00e9 id\u00eantico '
      + 'ao que me foi apresentado:</p>'

      + '<div class="hashbox"><b>Arquivo:</b> ' + escapar(nome) + '<br>'
      +   '<b>Hash SHA-256:</b> ' + escapar(hashTxt) + '</div>'

      + '<p>Passo, ent\u00e3o, \u00e0 transcri\u00e7\u00e3o do conte\u00fado sonoro:</p>'

      + '<div class="trans">' + (trans || '<p>[transcri\u00e7\u00e3o]</p>') + '</div>'

      + '<p>NADA MAIS havia a transcrever do(s) referido(s) \u00e1udio(s). A transcri\u00e7\u00e3o '
      + 'acima reproduz fielmente o conte\u00fado sonoro apresentado, tal como por mim ouvido, '
      + 'ressalvando-se eventuais trechos inaud\u00edveis ou de dif\u00edcil compreens\u00e3o, que, '
      + 'quando existentes, foram assim assinalados.</p>'

      + '<p class="c" style="font-weight:bold;margin:14pt 0">ADVERT\u00caNCIA AO APRESENTANTE</p>'

      + '<p>Fica o(a) apresentante ciente e advertido(a) de que:</p>'
      + '<p>a) a presente ata notarial limita-se a documentar, de forma fiel, o conte\u00fado '
      + 'do(s) \u00e1udio(s) apresentado(s), n\u00e3o cabendo ao tabeli\u00e3o emitir ju\u00edzo de valor '
      + 'sobre a veracidade, a licitude ou o m\u00e9rito das declara\u00e7\u00f5es nele(s) contidas;</p>'
      + '<p>b) a responsabilidade pela origem, pela obten\u00e7\u00e3o e pela integridade do(s) '
      + '\u00e1udio(s) apresentado(s) \u00e9 exclusiva do(a) apresentante;</p>'
      + '<p>c) o tabeli\u00e3o n\u00e3o atesta a identidade das vozes constantes do(s) \u00e1udio(s), '
      + 'salvo quando expressamente reconhecidas e declaradas pelo(a) pr\u00f3prio(a) '
      + 'apresentante;</p>'
      + '<p>d) a transcri\u00e7\u00e3o reproduz o que foi poss\u00edvel compreender do conte\u00fado sonoro, '
      + 'podendo haver trechos inaud\u00edveis, sobrepostos ou de dif\u00edcil identifica\u00e7\u00e3o;</p>'
      + '<p>e) a capta\u00e7\u00e3o de \u00e1udios e a sua utiliza\u00e7\u00e3o devem observar a legisla\u00e7\u00e3o '
      + 'vigente, notadamente a Lei Geral de Prote\u00e7\u00e3o de Dados (Lei n\u00ba 13.709/2018) e as '
      + 'normas relativas \u00e0 privacidade e \u00e0 intimidade;</p>'
      + '<p>f) a presente ata n\u00e3o convalida eventual ilicitude na obten\u00e7\u00e3o da prova, '
      + 'cuja aprecia\u00e7\u00e3o compete exclusivamente ao Poder Judici\u00e1rio;</p>'
      + '<p>g) o valor probat\u00f3rio da presente ata ser\u00e1 apreciado pelo ju\u00edzo competente, '
      + 'nos termos da legisla\u00e7\u00e3o processual em vigor;</p>'
      + '<p>h) esta ata n\u00e3o substitui per\u00edcia t\u00e9cnica de autenticidade do \u00e1udio, quando '
      + 'esta se fizer necess\u00e1ria;</p>'
      + '<p>i) o(a) apresentante declara estar ciente de todas as advert\u00eancias acima e '
      + 'assume inteira responsabilidade pelas informa\u00e7\u00f5es e pelo material apresentados.</p>'

      + '<p>Assim o disse, do que dou f\u00e9. Lida esta ata ao(\u00e0) apresentante, foi por '
      + 'ele(a) achada conforme, aceita e assinada. Eu, [Nome do Tabeli\u00e3o / Substituto], '
      + 'a lavrei, subscrevo e assino em p\u00fablico e raso.</p>'

      + '<p class="sel">SELO DE FISCALIZA\u00c7\u00c3O N\u00ba [_______________]</p>'

      + '<p class="assin">_____________________________________________<br>'
      + 'Apresentante / Requerente</p>'
      + '<p class="assin" style="margin-top:24pt">_____________________________________________<br>'
      + '[Nome do Tabeli\u00e3o / Escrevente Substituto]</p>'

      + '</body></html>';

    const blob = new Blob(['\ufeff', html], {type:'application/msword'});
    baixarBlob(blob, 'pre-minuta-' + nome.replace(/\.[^.]+$/,'') + '.doc');
  }

  function escapar(s){ return (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
  function baixarBlob(blob, nome){
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = nome;
    document.body.appendChild(a); a.click(); a.remove();
  }
  // Resumo criptográfico (SHA-256) do arquivo lido — para a integridade na ata
  async function hashArquivo(file){
    try {
      if (!file || !(crypto && crypto.subtle)) return '';
      const buf = await file.arrayBuffer();
      const h = await crypto.subtle.digest('SHA-256', buf);
      return Array.from(new Uint8Array(h)).map(b => b.toString(16).padStart(2,'0')).join('');
    } catch(e){ return ''; }
  }

  // ---- lista de arquivos (com busca por referência) ----
  function renderLista(){
    const termo = (document.getElementById('buscaArquivos').value || '').toLowerCase().trim();
    const lista = termo
      ? arquivos.filter(f => ((f.referencia||'') + ' ' + (f.nome||'')).toLowerCase().includes(termo))
      : arquivos;
    listaArquivos.innerHTML = '';
    if (!lista.length){
      const vazio = document.createElement('div'); vazio.className = 'vazia-lista';
      vazio.textContent = arquivos.length
        ? 'Nenhum arquivo encontrado para essa busca.'
        : 'Nenhum arquivo transcrito ainda. Envie um áudio acima para começar.';
      listaArquivos.appendChild(vazio); return;
    }
    lista.forEach((f) => {
      const linha = document.createElement('div'); linha.className = 'linha';
      const ref = f.referencia
        ? '<span class="ref-cliente" title="Referência do cliente">👤 '+escapar(f.referencia)+'</span>' : '';
      // Áudio(s) melhorado(s) desta transcrição (1 no fluxo simples; vários na ata)
      const audioUuids = f.audioUuid ? [f.audioUuid]
        : (f.partes ? f.partes.map(p => p.audioUuid).filter(Boolean) : []);
      linha.innerHTML =
        '<span class="play">▶️</span>'
        + '<span class="linha-nome"><span class="nome" title="'+escapar(f.nome)+'">'+escapar(f.nome)+'</span>'+ ref +'</span>'
        + '<span class="min-usado">'+(f.minutos!=null?f.minutos:'—')+' min</span>'
        + '<span class="data">'+f.data+'</span>'
        + '<span class="acoes">'
        +   '<button class="mini mini-word">Word</button>'
        +   '<button class="mini mini-txt">TXT</button>'
        +   '<button class="mini mini-minuta">Minuta</button>'
        +   (audioUuids.length ? '<button class="mini mini-audio" title="Baixar o áudio tratado (redução de ruído)">🎧 Áudio' + (audioUuids.length > 1 ? ' (' + audioUuids.length + ')' : '') + '</button>' : '<span class="mini-vazio"></span>')
        +   '<button class="mini mini-del">✕</button>'
        + '</span>';
      linha.querySelector('.mini-word').onclick = () => baixarWord(f.nome, f.texto);
      linha.querySelector('.mini-txt').onclick  = () => baixarTxt(f.nome, f.texto);
      linha.querySelector('.mini-minuta').onclick = () =>
        (f.partes ? baixarPreMinutaMulti(f.partes) : baixarPreMinuta(f.nome, f.texto, f.hash));
      const bAudio = linha.querySelector('.mini-audio');
      if (bAudio) bAudio.onclick = () => audioUuids.forEach((u, i) => setTimeout(() => baixarAudioMelhorado(u), i * 500));
      linha.querySelector('.mini-del').onclick  = async () => {
        if (!confirm('Apagar esta transcrição agora? O(s) áudio(s) também será(ão) removido(s) do servidor.')) return;
        const ids = f.orderId ? [f.orderId]
          : (f.partes ? f.partes.map(p => p.orderId).filter(Boolean) : []);
        if (ids.length && SERVENTIA_API) {
          for (const oid of ids){
            try {
              await apiFetch('/api/apagar', {
                method: 'POST', headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ order_id: oid })
              });
            } catch (e) {}
          }
        }
        const idx = arquivos.indexOf(f); if (idx >= 0) arquivos.splice(idx, 1);
        salvarHistorico(); renderLista();
      };
      listaArquivos.appendChild(linha);
    });
  }
  document.getElementById('buscaArquivos').addEventListener('input', renderLista);

  // Carrega o histórico salvo neste aparelho
  try { arquivos = JSON.parse(localStorage.getItem('serventia_historico') || '[]'); } catch(e){ arquivos = []; }
  renderLista();

  function estimarMinutos(texto){
    let ult = 0; const re = /\[(\d\d):(\d\d)\]/g; let m;
    while ((m = re.exec(texto))) ult = Math.max(ult, (+m[1]) * 60 + (+m[2]));
    return Math.max(1, Math.ceil((ult + 1) / 60));
  }

  function definirResultado(nome, texto, minutos, orderId, referencia, hash, audioUuid){
    textoAtual = texto;
    hash = hash || '';
    if (minutos == null) minutos = estimarMinutos(texto);
    transc.classList.remove('vazio'); transc.innerHTML =
      texto.split('\n').map(l => l.replace(/^\[(\d\d:\d\d)\]/, '<span class="tempo">[$1]</span>')).join('<br>');
    if (hash){
      transc.innerHTML += '<div class="hash-linha" title="Resumo criptográfico do arquivo lido">'
        + '🔒 SHA-256: <span>' + escapar(hash) + '</span></div>';
    }
    bxWord.disabled = false; bxTxt.disabled = false; bxCopiar.disabled = false; bxMinuta.disabled = false;
    bxWord.onclick = () => baixarWord(nome, texto);
    bxTxt.onclick  = () => baixarTxt(nome, texto);
    bxMinuta.onclick = () => baixarPreMinuta(nome, texto, hash);
    bxCopiar.onclick = () => {
      navigator.clipboard.writeText(texto);
      const antes = bxCopiar.textContent; bxCopiar.textContent = '✓ Copiado!';
      setTimeout(() => bxCopiar.textContent = antes, 1500);
    };
    if (audioUuid){
      bxAudio.style.display = ''; bxAudio.disabled = false;
      bxAudio.onclick = () => baixarAudioMelhorado(audioUuid);
    } else {
      bxAudio.style.display = 'none';
    }
    arquivos.unshift({ nome: nome, data: hoje(), texto: texto, minutos: minutos,
                       orderId: orderId, referencia: (referencia || ''), hash: hash,
                       audioUuid: (audioUuid || null) });
    salvarHistorico();
    renderLista();
  }

  // Histórico no próprio aparelho (privacidade: não fica no nosso servidor)
  function salvarHistorico(){
    try { localStorage.setItem('serventia_historico', JSON.stringify(arquivos)); } catch(e){}
  }

  // ---- Ata com VÁRIOS áudios ----
  const numExtensoLista = ['zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez',
    'onze','doze','treze','quatorze','quinze','dezesseis','dezessete','dezoito','dezenove','vinte'];
  function numExtenso(n){ return numExtensoLista[n] || String(n); }

  // transcrição -> parágrafos (com destaque no tempo), reaproveitada na pré-minuta
  function transParaHtml(texto){
    return (texto || '').split('\n').map(l => {
      const m = l.match(/^\[(\d\d:\d\d)\]\s*(.*)$/);
      if (m) return '<p style="margin:4px 0"><b>[' + m[1] + ']</b> ' + escapar(m[2]) + '</p>';
      const t = escapar(l);
      return t ? '<p style="margin:4px 0">' + t + '</p>' : '';
    }).join('');
  }

  // Recebe um array de partes {nome, texto, hash, minutos, orderId} e monta a ata única.
  function definirResultadoMulti(partes, referencia){
    const combinado = partes.map((p, i) =>
      '===== ÁUDIO ' + (i + 1) + ' — ' + p.nome + ' =====\n' + p.texto
    ).join('\n\n');
    textoAtual = combinado;
    const somaMin = partes.reduce((s, p) => s + (p.minutos || 0), 0);

    transc.classList.remove('vazio');
    transc.innerHTML = partes.map((p, i) =>
      '<div class="bloco-audio"><div class="bloco-tit">🎧 Áudio ' + (i + 1) + ' — ' + escapar(p.nome)
      + (p.hash && p.hash.length === 64
          ? ' <span class="bloco-hash" title="Resumo SHA-256 do arquivo">🔒 ' + escapar(p.hash.slice(0, 16)) + '…</span>' : '')
      + '</div>'
      + p.texto.split('\n').map(l => l.replace(/^\[(\d\d:\d\d)\]/, '<span class="tempo">[$1]</span>')).join('<br>')
      + (p.audioUuid ? '<div><button type="button" class="bloco-baixar" data-audio="' + escapar(p.audioUuid) + '">🎧 Baixar áudio melhorado</button></div>' : '')
      + '</div>'
    ).join('');
    transc.querySelectorAll('[data-audio]').forEach(b => b.onclick = () => baixarAudioMelhorado(b.dataset.audio));

    // no modo "vários áudios" o download é por bloco (cada áudio tem o seu), então escondo o botão único
    bxAudio.style.display = 'none';
    bxWord.disabled = false; bxTxt.disabled = false; bxCopiar.disabled = false; bxMinuta.disabled = false;
    const nomeAta = 'ata-' + partes.length + '-audios';
    bxWord.onclick = () => baixarWord(nomeAta, combinado);
    bxTxt.onclick  = () => baixarTxt(nomeAta, combinado);
    bxMinuta.onclick = () => baixarPreMinutaMulti(partes);
    bxCopiar.onclick = () => {
      navigator.clipboard.writeText(combinado);
      const antes = bxCopiar.textContent; bxCopiar.textContent = '✓ Copiado!';
      setTimeout(() => bxCopiar.textContent = antes, 1500);
    };

    arquivos.unshift({ nome: 'Ata — ' + partes.length + ' áudios', data: hoje(), texto: combinado,
      minutos: somaMin, orderId: null, referencia: (referencia || ''), hash: null, partes: partes });
    salvarHistorico();
    renderLista();
  }

  // Pré-minuta (Ata Notarial) reunindo vários áudios: um bloco de hash por arquivo.
  function baixarPreMinutaMulti(partes){
    const n = partes.length;
    const nomes = partes.map(p => '<b>' + escapar(p.nome) + '</b>').join('; ');
    const hashboxes = partes.map((p, i) => {
      const temHash = p.hash && p.hash.length === 64;
      const hashTxt = temHash ? p.hash
        : '[resumo criptogr\u00e1fico n\u00e3o dispon\u00edvel \u2014 conte\u00fado obtido por link/URL]';
      return '<div class="hashbox"><b>\u00c1udio ' + (i + 1) + ' \u2014 Arquivo:</b> ' + escapar(p.nome) + '<br>'
           + '<b>Hash SHA-256:</b> ' + escapar(hashTxt) + '</div>';
    }).join('');
    const transcricoes = partes.map((p, i) =>
      '<p class="subaudio">\u00c1UDIO ' + (i + 1) + ' \u2014 ' + escapar(p.nome) + '</p>'
      + '<div class="trans">' + (transParaHtml(p.texto) || '<p>[transcri\u00e7\u00e3o]</p>') + '</div>'
    ).join('');

    const P = 'margin:0 0 10pt 0;text-align:justify;text-indent:1.25cm';
    const html =
      '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8">'
      + '<style>'
      + '@page{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}'
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000}'
      + 'h1{font-size:12pt;text-align:center;font-weight:bold;margin:0 0 14pt 0}'
      + 'p{' + P + '}'
      + '.c{text-align:center;text-indent:0}'
      + '.sel{text-align:center;text-indent:0;font-weight:bold;margin:14pt 0}'
      + '.subaudio{text-align:center;text-indent:0;font-weight:bold;margin:14pt 0 6pt 0}'
      + '.trans{border:1px solid #999;padding:10pt 12pt;margin:0 0 12pt 0;text-indent:0}'
      + '.trans p{text-indent:0;text-align:left}'
      + '.hashbox{border:1px solid #999;padding:8pt 12pt;margin:0 0 10pt 0;text-indent:0;'
      +   'font-family:"Courier New",monospace;font-size:10.5pt;word-break:break-all}'
      + '.assin{text-align:center;text-indent:0;margin-top:36pt}'
      + '</style></head><body>'

      + '<h1>ATA NOTARIAL</h1>'

      + '<p>SAIBAM quantos esta ata notarial virem que, aos [____] dias do m\u00eas de '
      + '[__________] do ano de [______] ([_____________]), nesta cidade de [Cidade], '
      + 'Estado de [Estado], no [Nome da Serventia / Of\u00edcio de Notas], perante mim, '
      + '[Nome do Tabeli\u00e3o / Substituto], [Tabeli\u00e3o de Notas / Escrevente Substituto], '
      + 'compareceu como REQUERENTE: [nome completo], [nacionalidade], [estado civil], '
      + '[profiss\u00e3o], portador(a) da C\u00e9dula de Identidade n\u00ba [________], inscrito(a) no '
      + 'CPF sob o n\u00ba [___.___.___-__], residente e domiciliado(a) em [endere\u00e7o completo]; '
      + 'reconhecido(a) por mim como o(a) pr\u00f3prio(a), do que dou f\u00e9.</p>'

      + '<p>E, por ele(a) REQUERENTE, me foi solicitada a lavratura da presente ATA '
      + 'NOTARIAL, para o fim de fazer constar, de forma aut\u00eantica, o conte\u00fado dos <b>'
      + n + ' (' + numExtenso(n) + ') arquivos de \u00e1udio</b> a mim apresentados, os quais '
      + 'ficam arquivados nesta serventia. Nos termos dos artigos 215 e 217 do C\u00f3digo Civil, '
      + 'do artigo 384 do C\u00f3digo de Processo Civil e do artigo 6\u00ba, inciso III, da Lei n\u00ba '
      + '8.935/1994, passo a transcrever, com fidelidade, o teor dos \u00e1udios apresentados, '
      + 'relativos aos arquivos ' + nomes + '.</p>'

      + '<p>Para fins de identifica\u00e7\u00e3o e de aferi\u00e7\u00e3o da integridade do conte\u00fado '
      + 'apresentado, fa\u00e7o constar que sobre cada um dos arquivos foi calculado o respectivo '
      + 'resumo criptogr\u00e1fico (fun\u00e7\u00e3o hash SHA-256), a seguir transcritos, os quais permitem '
      + 'verificar, a qualquer tempo, se os arquivos examinados s\u00e3o id\u00eanticos aos que me '
      + 'foram apresentados:</p>'

      + hashboxes

      + '<p>Passo, ent\u00e3o, \u00e0 transcri\u00e7\u00e3o do conte\u00fado sonoro, na ordem em que '
      + 'apresentado:</p>'

      + transcricoes

      + '<p>NADA MAIS havia a transcrever dos referidos \u00e1udios. A transcri\u00e7\u00e3o acima '
      + 'reproduz fielmente o conte\u00fado sonoro apresentado, tal como por mim ouvido, '
      + 'ressalvando-se eventuais trechos inaud\u00edveis ou de dif\u00edcil compreens\u00e3o, que, '
      + 'quando existentes, foram assim assinalados.</p>'

      + '<p class="c" style="font-weight:bold;margin:14pt 0">ADVERT\u00caNCIA AO APRESENTANTE</p>'

      + '<p>Fica o(a) apresentante ciente e advertido(a) de que:</p>'
      + '<p>a) a presente ata notarial limita-se a documentar, de forma fiel, o conte\u00fado '
      + 'dos \u00e1udios apresentados, n\u00e3o cabendo ao tabeli\u00e3o emitir ju\u00edzo de valor '
      + 'sobre a veracidade, a licitude ou o m\u00e9rito das declara\u00e7\u00f5es neles contidas;</p>'
      + '<p>b) a responsabilidade pela origem, pela obten\u00e7\u00e3o e pela integridade dos '
      + '\u00e1udios apresentados \u00e9 exclusiva do(a) apresentante;</p>'
      + '<p>c) o tabeli\u00e3o n\u00e3o atesta a identidade das vozes constantes dos \u00e1udios, '
      + 'salvo quando expressamente reconhecidas e declaradas pelo(a) pr\u00f3prio(a) '
      + 'apresentante;</p>'
      + '<p>d) a transcri\u00e7\u00e3o reproduz o que foi poss\u00edvel compreender do conte\u00fado sonoro, '
      + 'podendo haver trechos inaud\u00edveis, sobrepostos ou de dif\u00edcil identifica\u00e7\u00e3o, e que '
      + 'a identifica\u00e7\u00e3o de locutores \u00e9 feita de forma independente em cada \u00e1udio;</p>'
      + '<p>e) a capta\u00e7\u00e3o de \u00e1udios e a sua utiliza\u00e7\u00e3o devem observar a legisla\u00e7\u00e3o '
      + 'vigente, notadamente a Lei Geral de Prote\u00e7\u00e3o de Dados (Lei n\u00ba 13.709/2018) e as '
      + 'normas relativas \u00e0 privacidade e \u00e0 intimidade;</p>'
      + '<p>f) a presente ata n\u00e3o convalida eventual ilicitude na obten\u00e7\u00e3o da prova, '
      + 'cuja aprecia\u00e7\u00e3o compete exclusivamente ao Poder Judici\u00e1rio;</p>'
      + '<p>g) o valor probat\u00f3rio da presente ata ser\u00e1 apreciado pelo ju\u00edzo competente, '
      + 'nos termos da legisla\u00e7\u00e3o processual em vigor;</p>'
      + '<p>h) esta ata n\u00e3o substitui per\u00edcia t\u00e9cnica de autenticidade dos \u00e1udios, quando '
      + 'esta se fizer necess\u00e1ria;</p>'
      + '<p>i) o(a) apresentante declara estar ciente de todas as advert\u00eancias acima e '
      + 'assume inteira responsabilidade pelas informa\u00e7\u00f5es e pelo material apresentados.</p>'

      + '<p>Assim o disse, do que dou f\u00e9. Lida esta ata ao(\u00e0) apresentante, foi por '
      + 'ele(a) achada conforme, aceita e assinada. Eu, [Nome do Tabeli\u00e3o / Substituto], '
      + 'a lavrei, subscrevo e assino em p\u00fablico e raso.</p>'

      + '<p class="sel">SELO DE FISCALIZA\u00c7\u00c3O N\u00ba [_______________]</p>'

      + '<p class="assin">_____________________________________________<br>'
      + 'Apresentante / Requerente</p>'
      + '<p class="assin" style="margin-top:24pt">_____________________________________________<br>'
      + '[Nome do Tabeli\u00e3o / Escrevente Substituto]</p>'

      + '</body></html>';

    const blob = new Blob(['\ufeff', html], {type:'application/msword'});
    baixarBlob(blob, 'pre-minuta-ata-' + n + '-audios.doc');
  }

  // ---- utilitários de progresso (usados no envio de 1 ou vários áudios) ----
  let statusBase = '';
  function btnProcessando(on){
    btn.disabled = on;
    btn.classList.toggle('processando', on);
    if (on) btn.textContent = 'Transcrevendo…'; else atualizarRotuloBtn();
  }
  function transcMostrarProgresso(msg){
    statusBase = msg;
    transc.classList.remove('vazio');
    transc.innerHTML = '<div class="carregando"><div class="spin"></div>'
      + '<span id="statusTxt">' + escapar(msg) + '</span></div><div class="barra"><i></i></div>';
  }
  function progressoTimer(){
    let seg = 0;
    return setInterval(() => {
      seg++;
      const st = document.getElementById('statusTxt');
      if (st) st.textContent = statusBase + ' … ' + seg + 's (não feche a página)';
    }, 1000);
  }
  function transcVazio(){
    transc.classList.add('vazio');
    transc.textContent = 'A transcrição, com o tempo de cada fala, aparece aqui...';
  }

  const EXEMPLO =
    "[00:00] Bom dia, aqui é da serventia, tudo bem?\n"
  + "[00:04] Tudo ótimo, obrigado por retornar a ligação.\n"
  + "[00:08] Sobre a matrícula do imóvel, já conferi e está tudo certo.\n"
  + "[00:14] Perfeito. Então podemos seguir com o registro?\n"
  + "[00:18] Podemos sim. Vou preparar a documentação hoje.";

  btn.addEventListener('click', async () => {
    const url = document.getElementById('url').value.trim();
    const temFila = filaAudios.length > 0;
    if (!temFila && !url){ alert('Adicione um ou mais áudios, ou cole um link do YouTube.'); return; }

    // Modo demonstração (sem backend configurado): usa o diálogo de exemplo
    if (!SERVENTIA_API){
      if (temFila && filaAudios.length >= 2){
        const partes = [];
        for (const a of filaAudios){
          partes.push({ nome: a.nome, texto: EXEMPLO, hash: await hashArquivo(a.file),
                        minutos: estimarMinutos(EXEMPLO), orderId: null });
        }
        definirResultadoMulti(partes, document.getElementById('referencia').value.trim());
      } else {
        const arq = temFila ? filaAudios[0].file : null;
        const nome = arq ? arq.name : (url.split('=').pop() || 'video') + '.mp3';
        definirResultado(nome, EXEMPLO, null, null, '', arq ? await hashArquivo(arq) : '');
      }
      filaAudios = []; renderFila();
      return;
    }

    if (!emailEl()){ alert('Informe seu e-mail para identificar seu saldo.'); return; }

    // ===== Caminho 1 áudio (ou link do YouTube): fluxo tradicional =====
    if (!temFila || filaAudios.length === 1){
      const arq = temFila ? filaAudios[0].file : null;
      const nome = arq ? arq.name : (url.split('=').pop() || 'video') + '.mp3';
      btnProcessando(true);
      const querMelhorar = document.getElementById('melhorar').checked;
      transcMostrarProgresso(querMelhorar ? 'Melhorando o áudio (reduzindo ruídos) e transcrevendo' : 'Enviando o áudio');
      const timer = progressoTimer();
      const hashArq = arq ? await hashArquivo(arq) : '';
      try {
        const fd = new FormData();
        fd.append('email', emailEl());
        if (arq) fd.append('arquivo', arq);
        if (!arq && url) fd.append('url', url);
        fd.append('timestamps', document.getElementById('ts').checked);
        fd.append('melhorar', querMelhorar);
        const r = await apiFetch('/api/transcrever', { method:'POST', body: fd });
        const dados = await r.json();
        if (r.status === 402){ alert(dados.error || 'Sem saldo.'); transcVazio(); mostrarPacotes(); return; }
        if (dados.error) throw new Error(dados.error);
        const ref = document.getElementById('referencia').value.trim();
        definirResultado(nome, dados.transcricao || '(sem texto)', dados.minutos_usados, dados.order_id, ref, hashArq, dados.audio_melhorado_uuid);
        document.getElementById('referencia').value = '';
        if (typeof dados.saldo === 'number') pintarSaldo(dados.saldo);
        filaAudios = []; renderFila();
      } catch(e){
        transc.classList.remove('vazio'); transc.textContent = 'Erro ao transcrever: ' + e.message;
      } finally {
        clearInterval(timer); btnProcessando(false);
      }
      return;
    }

    // ===== Caminho vários áudios: transcreve em sequência e monta uma ata única =====
    btnProcessando(true);
    const querMelhorar = document.getElementById('melhorar').checked;
    const partes = [];
    let saldoFinal = null, faltouSaldo = false;
    const timer = progressoTimer();
    for (let i = 0; i < filaAudios.length; i++){
      const a = filaAudios[i];
      transcMostrarProgresso((querMelhorar ? 'Melhorando e transcrevendo' : 'Transcrevendo') + ' áudio ' + (i + 1) + ' de ' + filaAudios.length + ' — ' + a.nome);
      const hashArq = await hashArquivo(a.file);
      try {
        const fd = new FormData();
        fd.append('email', emailEl());
        fd.append('arquivo', a.file);
        fd.append('timestamps', document.getElementById('ts').checked);
        fd.append('melhorar', querMelhorar);
        const r = await apiFetch('/api/transcrever', { method:'POST', body: fd });
        const dados = await r.json();
        if (r.status === 402){ faltouSaldo = true; break; }
        if (dados.error) throw new Error(dados.error);
        partes.push({ nome: a.nome, texto: dados.transcricao || '(sem texto)', hash: hashArq,
                      minutos: dados.minutos_usados, orderId: dados.order_id, audioUuid: dados.audio_melhorado_uuid || null });
        if (typeof dados.saldo === 'number') saldoFinal = dados.saldo;
      } catch(e){
        clearInterval(timer); btnProcessando(false);
        if (saldoFinal != null) pintarSaldo(saldoFinal);
        if (partes.length){
          definirResultadoMulti(partes, document.getElementById('referencia').value.trim());
          alert('Erro ao transcrever o áudio ' + (i + 1) + ' (' + a.nome + '): ' + e.message
            + '\n\nGerei a ata com os ' + partes.length + ' áudio(s) anteriores. Você pode tentar de novo só com os que faltaram.');
        } else {
          transc.classList.remove('vazio');
          transc.textContent = 'Erro ao transcrever: ' + e.message;
        }
        return;
      }
    }
    clearInterval(timer); btnProcessando(false);
    if (saldoFinal != null) pintarSaldo(saldoFinal);
    if (!partes.length){ transcVazio(); alert('Sem saldo de minutos. Compre um pacote para continuar.'); mostrarPacotes(); return; }
    definirResultadoMulti(partes, document.getElementById('referencia').value.trim());
    document.getElementById('referencia').value = '';
    filaAudios = []; renderFila();
    if (faltouSaldo){
      alert('O saldo de minutos acabou durante o processo. Gerei a ata com os ' + partes.length
        + ' áudio(s) que deram certo. Compre mais minutos para incluir os demais.');
      mostrarPacotes();
    }
  });

  // ---- Créditos / Pagamento (Mercado Pago Pix) ----
  const saldoEl = document.getElementById('saldo');
  const pixbox = document.getElementById('pixbox');
  function pintarSaldo(min, expira, plano){
    let txt = 'Saldo: ' + min + ' min';
    if (plano){
      txt += ' · Plano Anual (renova a cada 30 dias)';
    } else if (min > 0 && expira){
      const d = new Date(String(expira).replace(' ', 'T') + 'Z');
      if (!isNaN(d)) txt += ' · válido até ' + String(d.getDate()).padStart(2,'0')
        + '/' + String(d.getMonth()+1).padStart(2,'0') + '/' + d.getFullYear();
    }
    saldoEl.textContent = txt;
  }
  function mostrarPacotes(){ abrirPlanos(); }

  async function buscarSaldo(){
    if (!SERVENTIA_API || !emailEl()) return;
    try{
      const r = await apiFetch('/api/saldo?email=' + encodeURIComponent(emailEl()), {}, false);
      const d = await r.json();
      if (r.status === 401){ saldoEl.textContent = 'Saldo: entre para ver'; return; }
      if (typeof d.minutos === 'number') pintarSaldo(d.minutos, d.expira_em, d.plano);
    }catch(e){}
  }
  document.getElementById('email').addEventListener('change', buscarSaldo);

  // ---- Modal de pacotes e planos ----
  function abrirPlanos(){ const m=document.getElementById('modalPlanos');
    m.classList.add('aberto'); m.setAttribute('aria-hidden','false'); }
  function fecharPlanos(){ const m=document.getElementById('modalPlanos');
    m.classList.remove('aberto'); m.setAttribute('aria-hidden','true'); }
  window.abrirPlanos = abrirPlanos; window.fecharPlanos = fecharPlanos;
  document.addEventListener('keydown', e => { if (e.key === 'Escape') fecharPlanos(); });

  // ---- Preços dinâmicos (mensal/anual + código de desconto validado no servidor) ----
  let periodoSel = "mensal";
  let cupomDesc = 0; // fração de desconto do código validado (0 = nenhum)
  const brl = (v) => Number(v).toLocaleString('pt-BR', { style:'currency', currency:'BRL' });

  function atualizarPrecos(){
    const anual = periodoSel === 'anual';
    document.querySelectorAll('.pacote').forEach(card => {
      const base = parseFloat(card.dataset.base);
      const minutos = parseInt(card.dataset.min, 10) || 1;
      const precoEl = card.querySelector('.preco');
      const cheioEl = card.querySelector('.preco-cheio');
      const obsEl = card.querySelector('.preco-obs');
      const minEl = card.querySelector('.preco-min');
      if (anual){
        cheioEl.textContent = brl(base * 12); cheioEl.style.display = 'block';
        precoEl.innerHTML = brl(base * 12 * 0.70) + ' <span class="tag-cnb">/ano −30%</span>';
        obsEl.textContent = 'pagamento único · renova a cada 30 dias (12 meses)';
        if (minEl) minEl.textContent = brl((base * 0.70) / minutos) + ' / min';
      } else if (cupomDesc > 0){
        cheioEl.textContent = brl(base); cheioEl.style.display = 'block';
        precoEl.innerHTML = brl(base * (1 - cupomDesc))
          + ' <span class="tag-cnb">−' + Math.round(cupomDesc * 100) + '%</span>';
        obsEl.textContent = 'validade de 30 dias';
        if (minEl) minEl.textContent = brl((base * (1 - cupomDesc)) / minutos) + ' / min';
      } else {
        cheioEl.style.display = 'none';
        precoEl.innerHTML = brl(base);
        obsEl.textContent = 'validade de 30 dias';
        if (minEl) minEl.textContent = brl(base / minutos) + ' / min';
      }
    });
  }

  // Valida o código no servidor — não revela os códigos existentes
  let promoTimer = null;
  async function validarCupom(){
    const info = document.getElementById('cupomInfo');
    const cod = (document.getElementById('promo').value || '').trim();
    if (!cod){ cupomDesc = 0; info.textContent = ''; info.className = 'cupom-info'; atualizarPrecos(); return; }
    if (!SERVENTIA_API) return;
    try{
      const r = await fetch(SERVENTIA_API + '/api/validar-cupom?codigo=' + encodeURIComponent(cod));
      const d = await r.json();
      if (d.valido){ cupomDesc = d.percentual / 100;
        info.textContent = '✓ Código válido — ' + d.percentual + '% de desconto'; info.className = 'cupom-info ok'; }
      else { cupomDesc = 0; info.textContent = 'Código não reconhecido.'; info.className = 'cupom-info err'; }
    }catch(e){ cupomDesc = 0; }
    atualizarPrecos();
  }
  document.getElementById('promo').addEventListener('input', () => {
    clearTimeout(promoTimer); promoTimer = setTimeout(validarCupom, 400);
  });
  document.querySelectorAll('#periodoToggle .per-op').forEach(b => {
    b.addEventListener('click', () => {
      document.querySelectorAll('#periodoToggle .per-op').forEach(x => x.classList.remove('ativo'));
      b.classList.add('ativo');
      periodoSel = b.dataset.periodo;
      const info = document.getElementById('cupomInfo');
      if (periodoSel === 'anual'){
        info.className = 'cupom-info';
        info.textContent = cupomDesc > 0 ? 'O plano anual já tem 30% — o código se aplica só no mensal.' : '';
      } else {
        validarCupom(); // restaura a mensagem do código no plano mensal
      }
      atualizarPrecos();
    });
  });
  atualizarPrecos();

  // ---- Forma de pagamento (Pix / Boleto) ----
  let metodoSel = "pix";
  document.querySelectorAll('#metodoToggle .met-op').forEach(b => {
    b.addEventListener('click', () => {
      document.querySelectorAll('#metodoToggle .met-op').forEach(x => x.classList.remove('ativo'));
      b.classList.add('ativo');
      metodoSel = b.dataset.metodo;
      document.getElementById('boletoForm').classList.toggle('aberto', metodoSel === 'boleto');
    });
  });
  function dadosBoleto(){
    return {
      nome: document.getElementById('bf_nome').value.trim(),
      sobrenome: document.getElementById('bf_sobrenome').value.trim(),
      doc: document.getElementById('bf_doc').value.trim(),
      cep: document.getElementById('bf_cep').value.trim(),
      rua: document.getElementById('bf_rua').value.trim(),
      numero: document.getElementById('bf_numero').value.trim(),
      bairro: document.getElementById('bf_bairro').value.trim(),
      cidade: document.getElementById('bf_cidade').value.trim(),
      uf: document.getElementById('bf_uf').value.trim(),
    };
  }
  function boletoIncompleto(p){
    const doc = (p.doc || '').replace(/\D/g,'');
    return !p.nome || !p.sobrenome || doc.length < 11 || !p.cep || !p.rua || !p.bairro || !p.cidade || !p.uf;
  }

  async function comprar(pacote){
    if (!SERVENTIA_API){ alert('Conecte o backend (SERVENTIA_API) para comprar.'); return; }
    if (!emailEl()){ alert('Informe seu e-mail antes de comprar.'); return; }
    const corpo = {
      email: emailEl(), pacote,
      cns: document.getElementById('cns').value.trim(),
      promo: document.getElementById('promo').value.trim(),
      periodo: periodoSel, metodo: metodoSel,
    };
    if (metodoSel === 'boleto'){
      const pag = dadosBoleto();
      if (boletoIncompleto(pag)){ alert('Para o boleto, preencha nome, sobrenome, CPF/CNPJ e o endereço completo.'); return; }
      corpo.pagador = pag;
    }
    try{
      const r = await fetch(SERVENTIA_API + '/api/comprar', {
        method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(corpo)
      });
      const d = await r.json();
      if (d.error) throw new Error(d.error);
      let rotulo = '';
      if (d.periodo === 'anual') rotulo = ' — Plano Anual (renova a cada 30 dias)';
      else if (d.percentual > 0) rotulo = ' (−' + d.percentual + '%)';
      const unidade = d.periodo === 'anual' ? ' min/mês' : ' min';
      document.getElementById('pixvalor').textContent = d.minutos + unidade + ' — ' + brl(d.valor) + rotulo;

      const ehBoleto = d.metodo === 'boleto';
      document.getElementById('viewPix').style.display = ehBoleto ? 'none' : 'block';
      document.getElementById('viewBoleto').style.display = ehBoleto ? 'block' : 'none';
      if (ehBoleto){
        document.getElementById('boletoLink').href = d.boleto_url || '#';
        document.getElementById('boletoLinha').value = d.linha_digitavel || '';
      } else {
        document.getElementById('pixqr').src = 'data:image/png;base64,' + d.qr_code_base64;
        document.getElementById('pixcola').value = d.copia_cola || '';
      }
      document.getElementById('pixpendente').style.display = 'block';
      document.getElementById('pixsucesso').style.display = 'none';
      pixbox.style.display = 'block';
      pixbox.scrollIntoView({behavior:'smooth'});
      // "escuta" o pagamento para fechar a tela sozinho quando confirmar
      pagamentoAtual = d.payment_id;
      iniciarPollPagamento(d.payment_id);
    }catch(e){ alert('Erro ao gerar o pagamento: ' + e.message); }
  }
  window.comprar = comprar;
  window.copiarPix = () => {
    const c = document.getElementById('pixcola'); c.select();
    navigator.clipboard.writeText(c.value); alert('Código Pix copiado!');
  };
  window.copiarBoleto = () => {
    const c = document.getElementById('boletoLinha'); c.select();
    navigator.clipboard.writeText(c.value); alert('Linha digitável copiada!');
  };

  // ---- Confirmação automática do pagamento (fecha a tela do Pix sozinha) ----
  let pollPix = null, pagamentoAtual = null;
  function pararPoll(){ if (pollPix){ clearInterval(pollPix); pollPix = null; } }

  async function checarPagamento(paymentId){
    try{
      const r = await fetch(SERVENTIA_API + '/api/pagamento?payment_id=' + encodeURIComponent(paymentId));
      const d = await r.json();
      if (d && d.status === 'paga'){
        if (typeof d.saldo === 'number') pintarSaldo(d.saldo);
        pagamentoConfirmado(d);
        return true;
      }
    }catch(e){}
    return false;
  }

  function iniciarPollPagamento(paymentId){
    pararPoll();
    const inicio = Date.now();
    pollPix = setInterval(async () => {
      if (Date.now() - inicio > 12 * 60 * 1000){ pararPoll(); return; } // desiste após 12 min
      if (pagamentoAtual !== paymentId){ pararPoll(); return; }
      await checarPagamento(paymentId);
    }, 4000);
  }

  function pagamentoConfirmado(d){
    pararPoll(); pagamentoAtual = null;
    const suc = document.getElementById('pixsucesso');
    suc.innerHTML = '<div class="ok-ic">✅</div>'
      + '<div class="ok-tit">Pagamento confirmado!</div>'
      + '<div class="ok-sub">' + (d.minutos != null ? d.minutos + ' minutos creditados. ' : '')
      + 'Saldo atual: <b>' + (d.saldo != null ? d.saldo : '—') + ' min</b>.</div>';
    document.getElementById('pixpendente').style.display = 'none';
    suc.style.display = 'block';
    buscarSaldo(); // atualiza o topo com a nova data de validade
    // fecha a caixa do Pix sozinha depois de alguns segundos
    setTimeout(() => { pixbox.style.display = 'none'; }, 5000);
  }

  window.atualizarSaldo = async () => {
    // botão "Já paguei": força uma checagem imediata do pagamento atual
    if (pagamentoAtual){
      const ok = await checarPagamento(pagamentoAtual);
      if (!ok) alert('O pagamento ainda não foi confirmado. Assim que cair, a tela fecha sozinha — pode aguardar.');
    } else {
      await buscarSaldo();
      alert('Saldo atualizado.');
    }
  };

  // ---- Lembrar o e-mail no aparelho (para não redigitar) ----
  (function(){
    const campo = document.getElementById('email');
    const salvo = localStorage.getItem('serventia_email');
    if (salvo){ campo.value = salvo; buscarSaldo(); }
    campo.addEventListener('change', () => localStorage.setItem('serventia_email', emailEl()));
  })();

  // ---- PWA: registrar o service worker ----
  if ('serviceWorker' in navigator){
    navigator.serviceWorker.register('sw.js').catch(()=>{});
  }

  // ---- Receber áudio COMPARTILHADO do WhatsApp/celular ----
  (async function(){
    if (!new URLSearchParams(location.search).get('compartilhado')) return;
    try {
      const cache = await caches.open('compartilhado');
      const resp = await cache.match('/__ultimo_audio');
      if (!resp) return;
      const blob = await resp.blob();
      const nome = decodeURIComponent(resp.headers.get('X-Nome') || 'audio_whatsapp.ogg');
      const file = new File([blob], nome, { type: blob.type || 'audio/ogg' });
      adicionarArquivos([file]);
      await cache.delete('/__ultimo_audio');
      history.replaceState({}, '', location.pathname);
      if (emailEl()) { btn.click(); }  // já transcreve se o e-mail estiver salvo
      else { alert('Recebi seu áudio! Digite seu e-mail e toque em Transcrever agora.'); }
    } catch(e){}
  })();
</script>
</body>
</html>"""

HTML = HTML.replace("__LOGO__", LOGO_POSITIVO).replace("__AVATAR__", AVATAR_BRANCO)

import os
# Gera na raiz e também na pasta "site/" (a que é publicada no Cloudflare Pages),
# para não correr o risco de editar e o site não atualizar.
destinos = ["index.html"]
if os.path.isdir("site"):
    destinos.append(os.path.join("site", "index.html"))
for destino in destinos:
    with open(destino, "w", encoding="utf-8") as f:
        f.write(HTML)
    print("gerado:", destino, round(os.path.getsize(destino)/1024, 1), "KB")
