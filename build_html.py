# Gera o index.html do Serventia Voz (logos embutidos).
# Telas: Transcrever (áudio/vídeo/YouTube), Conversa do WhatsApp (exportação inteira),
# Página ou vídeo por link (captura com foto, hash e pré-minuta) e Meus arquivos.
# Tema escuro (padrão) e claro. Não edite o index.html à mão: edite aqui e rode  python build_html.py
from brand import LOGO_POSITIVO, AVATAR_BRANCO, AVATAR_ROXO, AVATAR_ROSA

HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Serventia Voz — Transcrição de áudio, vídeo e conversas do WhatsApp</title>
<link rel="icon" href="data:image/png;base64,__AVATAR_ROXO__">
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#5B1A3A">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Serventia Voz">
<link rel="apple-touch-icon" href="icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,600&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<script>
  // Tema claro (padrão) ou escuro — aplicado antes de desenhar a página, para não piscar
  try { if (localStorage.getItem('serventia_tema') === 'escuro') document.documentElement.setAttribute('data-tema','escuro'); } catch(e){}
</script>
<style>
  /* ===================== CORES (claro = padrão; escuro via data-tema) ===================== */
  :root{
    --bg:#F6F1EA; --side:#FBF6EE; --panel:#FFFDF9; --sub:#F1E8DC; --line:#E6D8C4;
    --ink:#2A1E22; --mut:#5F4E52; --faint:#7E6B6F;
    --ac:#5B1A3A; --acbg:#F5ECE6; --acink:#FFF7EC;
    --ouro:#C9A86A; --ouro-cl:#E2C68E;
    --lat:#5B1A3A; --lat-ink:#FFF7EC; --lat-mut:#E3D2C2; --lat-hover:rgba(226,198,142,.14); --lat-line:rgba(226,198,142,.32);
    --ok:#2F6B3F; --okbg:#EAF3EA; --warn:#8A5A12; --warnbg:#FBF3E2; --erro:#A3271F;
    --serif:'Cormorant Garamond',Georgia,'Times New Roman',serif;
    --sh:0 1px 2px rgba(91,26,58,.05),0 20px 40px -24px rgba(91,26,58,.28);
    color-scheme:light;
  }
  :root[data-tema="escuro"]{
    --bg:#1A0D14; --side:#21101A; --panel:#26131D; --sub:#2F1824; --line:#40242F;
    --ink:#F6EDE2; --mut:#CDB9A8; --faint:#A88F80;
    --ac:#D4B47A; --acbg:#33202A; --acink:#1A0D14;
    --ouro:#C9A86A; --ouro-cl:#E2C68E;
    --lat:#22101A; --lat-ink:#F6EDE2; --lat-mut:#CDB9A8; --lat-hover:rgba(226,198,142,.12); --lat-line:rgba(226,198,142,.28);
    --ok:#7FC79A; --okbg:#16291E; --warn:#E8C27A; --warnbg:#2E2414; --erro:#F08C84;
    --sh:0 1px 2px rgba(0,0,0,.3),0 20px 40px -20px rgba(0,0,0,.7);
    color-scheme:dark;
  }
  *{ margin:0; padding:0; box-sizing:border-box; min-width:0; }
  body{ background:var(--bg); color:var(--ink); font:14px/1.5 'Inter',system-ui,-apple-system,sans-serif;
    -webkit-font-smoothing:antialiased; overflow-x:clip; }
  a{ color:inherit; text-decoration:none; }
  button{ font:inherit; color:inherit; cursor:pointer; }
  svg{ flex:none; }
  [hidden]{ display:none !important; }
  :focus-visible{ outline:2px solid var(--ac); outline-offset:2px; }

  /* ===================== ESTRUTURA: menu lateral + conteúdo ===================== */
  .app{ display:grid; grid-template-columns:240px minmax(0,1fr); min-height:100vh; }
  .side{ background:var(--side); border-right:1px solid var(--line); padding:12px; display:flex; flex-direction:column; gap:4px;
    position:sticky; top:0; height:100vh; overflow:auto; }
  .brand{ display:flex; align-items:center; gap:10px; padding:6px 8px 14px; }
  .brand img{ width:30px; height:30px; }
  .ic-escuro{ display:none; }
  :root[data-tema="escuro"] .ic-claro{ display:none; }
  :root[data-tema="escuro"] .ic-escuro{ display:block; }
  .brand b{ font-weight:600; font-size:14px; display:block; line-height:1.2; }
  .brand small{ color:var(--mut); font-size:12px; display:block; }
  .novo-btn{ display:flex; align-items:center; justify-content:center; gap:8px; background:var(--ac); color:var(--acink);
    border-radius:8px; height:36px; font-weight:600; margin-bottom:10px; }
  .novo-btn svg{ width:16px; height:16px; }
  .menu{ display:flex; flex-direction:column; gap:2px; }
  .nv{ display:flex; align-items:center; gap:10px; height:34px; padding:0 10px; border:0; background:none; border-radius:7px;
    color:var(--mut); font-weight:500; text-align:left; width:100%; }
  .nv svg{ width:17px; height:17px; }
  .nv:hover, .nv.ativo{ background:var(--sub); color:var(--ink); }
  .nv .cnt{ margin-left:auto; font-size:12px; color:var(--faint); }
  .conta{ margin-top:auto; border:1px solid var(--line); background:var(--panel); border-radius:10px; padding:12px;
    display:flex; flex-direction:column; gap:8px; }
  .conta label{ font-size:12px; color:var(--mut); font-weight:500; }
  .conta input{ height:32px; font-size:13px; padding:0 9px; }
  .saldo-linha{ display:flex; align-items:baseline; justify-content:space-between; gap:8px; }
  .saldo-num{ font-size:20px; font-weight:600; letter-spacing:-.02em; line-height:1.1; }
  .saldo-num small{ font-size:12.5px; font-weight:500; color:var(--mut); }
  .saldo{ font-size:12px; color:var(--mut); }
  .btn-planos{ height:32px; border:1px solid var(--line); background:var(--panel); border-radius:7px; font-weight:600; font-size:13px; }
  .btn-planos:hover{ border-color:var(--ac); color:var(--ac); }
  .tema{ display:flex; align-items:center; gap:8px; margin-top:6px; font-size:12.5px; color:var(--mut); background:none; border:0; padding:6px 8px; border-radius:7px; }
  .tema:hover{ background:var(--sub); color:var(--ink); }
  .tema svg{ width:15px; height:15px; }

  .main{ min-width:0; display:flex; flex-direction:column; }
  .top{ position:sticky; top:0; z-index:20; height:52px; border-bottom:1px solid var(--line); display:flex; align-items:center; gap:12px;
    padding:0 24px; background:color-mix(in srgb,var(--bg) 90%,transparent); backdrop-filter:blur(10px); }
  .crumb{ color:var(--mut); font-size:13.5px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .crumb b{ color:var(--ink); font-weight:500; }
  .top-acoes{ margin-left:auto; display:flex; gap:8px; align-items:center; }
  .ib-tut{ height:32px; padding:0 12px 0 10px; border:1px solid var(--line); border-radius:8px; background:var(--panel); color:var(--ac);
    display:inline-flex; align-items:center; gap:6px; font:600 13px Inter,system-ui,sans-serif; cursor:pointer; }
  .ib-tut svg{ width:12px; height:12px; }
  .ib-tut:hover{ border-color:var(--ouro); }
  :root[data-tema="escuro"] .ib-tut{ color:var(--ouro-cl); }
  .ib{ width:32px; height:32px; border:1px solid var(--line); border-radius:8px; background:var(--panel); display:grid; place-items:center; color:var(--mut); }
  .ib:hover{ color:var(--ink); }
  .ib svg{ width:16px; height:16px; }
  .marca-m{ display:none; }
  .view{ flex:1; }
  .page{ max-width:980px; margin:0 auto; padding:28px 28px 40px; }
  .cab h1{ font-size:24px; font-weight:600; letter-spacing:-.02em; line-height:1.2; }
  .cab p{ color:var(--mut); margin-top:4px; max-width:70ch; }

  /* ===================== CAMPOS E BOTÕES ===================== */
  input[type=email], input[type=text]{ font:inherit; font-size:14px; color:var(--ink); background:var(--panel);
    border:1px solid var(--line); border-radius:8px; padding:0 12px; height:38px; width:100%; transition:border-color .15s; }
  input::placeholder{ color:var(--faint); }
  input[type=email]:focus, input[type=text]:focus{ outline:0; border-color:var(--ac); box-shadow:0 0 0 3px color-mix(in srgb,var(--ac) 18%,transparent); }
  .card{ background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:20px; min-width:0; }
  .envio{ margin-top:20px; }
  .btn{ display:flex; align-items:center; justify-content:center; gap:8px; width:100%; margin-top:16px; height:42px; padding:0 18px;
    border-radius:8px; border:1px solid var(--ac); background:var(--ac); color:var(--acink); font-weight:600; font-size:15px; transition:filter .15s; }
  .btn:hover{ filter:brightness(1.08); }
  .btn:disabled{ opacity:.55; cursor:default; filter:none; }
  .link-btn{ background:none; border:0; color:var(--ac); font-weight:500; font-size:13.5px; padding:0; }
  .link-btn:hover{ text-decoration:underline; }
  .links{ display:flex; gap:16px; flex-wrap:wrap; margin-top:12px; }
  .campo-link{ margin-top:12px; }
  .opcoes{ margin:14px 0 0; display:flex; flex-wrap:wrap; gap:8px 22px; }
  .op{ display:flex; align-items:center; gap:8px; font-size:13.5px; cursor:pointer; flex-wrap:wrap; }
  .op input{ width:16px; height:16px; accent-color:var(--ac); flex-shrink:0; }
  .op-dobro{ font-size:12.5px; color:var(--faint); }
  .nota{ color:var(--faint); font-size:12.5px; margin-top:12px; }

  .drop{ border:1.5px dashed var(--line); border-radius:12px; padding:26px 16px; text-align:center; color:var(--mut);
    cursor:pointer; transition:.15s; display:flex; flex-direction:column; align-items:center; gap:6px; }
  .drop:hover, .drop.over{ border-color:var(--ac); background:var(--acbg); }
  .drop .ico{ width:40px; height:40px; border-radius:10px; display:grid; place-items:center; background:var(--acbg); color:var(--ac); margin-bottom:4px; }
  .drop .ico svg{ width:20px; height:20px; }
  .drop b{ color:var(--ink); font-weight:600; }
  .formatos{ font-size:12px; color:var(--faint); }
  .arq{ font-weight:600; font-size:13px; color:var(--ac); }

  .fila-audios{ list-style:none; margin:12px 0 0; padding:0; display:none; border:1px solid var(--line); border-radius:10px; overflow:hidden; }
  .fila-item{ display:flex; align-items:center; gap:10px; padding:8px 10px; border-top:1px solid var(--line); }
  .fila-item:first-child{ border-top:0; }
  .fila-num{ flex:0 0 22px; height:22px; border-radius:6px; background:var(--sub); color:var(--mut);
    font-size:12px; font-weight:600; display:flex; align-items:center; justify-content:center; }
  .fila-nome{ flex:1; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; font-size:13.5px; font-weight:500; }
  .fila-acoes{ display:flex; gap:4px; }
  .fila-mini{ border:1px solid var(--line); background:var(--panel); border-radius:6px; width:28px; height:26px; font-size:11px; color:var(--mut); }
  .fila-mini:hover{ color:var(--ink); }
  .fila-mini:disabled{ opacity:.35; cursor:default; }
  .fila-mini.fila-rem{ color:var(--erro); }
  .fila-dica{ display:none; font-size:12.5px; color:var(--mut); margin:8px 2px 0; }

  /* ===================== RESULTADO: documento + painel ===================== */
  .docwrap{ display:grid; grid-template-columns:minmax(0,1fr) 300px; border-top:1px solid var(--line); margin-top:28px; scroll-margin-top:52px; }
  .doc{ padding:24px 40px 40px; max-width:780px; width:100%; margin:0 auto; position:relative; }
  .dtitle{ font-size:22px; font-weight:600; letter-spacing:-.02em; }
  .abas{ display:flex; gap:2px; border-bottom:1px solid var(--line); margin:14px 0 8px; }
  .aba{ border:0; background:none; padding:8px 12px; color:var(--mut); font-weight:500; border-bottom:2px solid transparent; margin-bottom:-1px; }
  .aba.ativo{ color:var(--ink); border-bottom-color:var(--ink); }
  .aba:disabled{ opacity:.45; cursor:default; }
  .player{ position:sticky; top:60px; z-index:5; display:flex; align-items:center; gap:10px; margin:8px 0;
    background:color-mix(in srgb,var(--bg) 90%,transparent); backdrop-filter:blur(10px); border:1px solid var(--line); border-radius:10px; padding:6px 10px; }
  .player audio{ width:100%; height:36px; }
  .player span{ font-size:12px; color:var(--faint); white-space:nowrap; }
  .saida{ min-height:200px; font-size:15px; line-height:1.65; }
  .saida.vazio{ color:var(--faint); display:flex; align-items:center; justify-content:center; text-align:center; border:1.5px dashed var(--line); border-radius:12px; padding:20px; }
  .tl-linha{ display:grid; grid-template-columns:32px minmax(0,1fr); gap:12px; padding:10px; margin:2px -10px; border-radius:10px; }
  .tl-linha[data-t]{ cursor:pointer; }
  .tl-linha[data-t]:hover{ background:var(--side); }
  .tl-linha.agora{ background:var(--acbg); }
  .tl-linha.sel{ box-shadow:inset 3px 0 0 var(--ac); }
  .tl-linha .h{ display:flex; gap:10px; align-items:baseline; min-height:20px; }
  .tl-linha .h b{ font-weight:600; font-size:13.5px; }
  .tl-linha time{ color:var(--faint); font-size:12.5px; font-variant-numeric:tabular-nums; }
  .tl-linha p{ margin-top:1px; overflow-wrap:anywhere; }
  .av{ width:28px; height:28px; border-radius:50%; display:grid; place-items:center; color:#fff; font-weight:600; font-size:11.5px; flex:none; }
  .av.vazio{ background:var(--sub); }
  .mk{ margin-left:auto; border:1px solid transparent; background:none; color:var(--faint); border-radius:6px; padding:1px 8px;
    font-size:12px; font-weight:500; white-space:nowrap; opacity:0; transition:opacity .15s; }
  .tl-linha:hover .mk, .tl-linha.agora .mk, .mk.on, .mk:focus-visible{ opacity:1; }
  .mk:hover{ border-color:var(--line); color:var(--ink); }
  .mk.on{ color:var(--ac); background:var(--acbg); }
  @media (hover:none){ .mk{ opacity:1; } }
  .hash-linha{ margin-top:16px; padding-top:10px; border-top:1px solid var(--line);
    font:500 11px 'JetBrains Mono',ui-monospace,monospace; color:var(--faint); word-break:break-all; }
  .hash-linha span{ color:var(--mut); }
  .bloco-audio{ margin:0 0 18px; padding:0 0 14px; border-bottom:1px solid var(--line); }
  .bloco-audio:last-child{ border-bottom:0; }
  .bloco-tit{ font-weight:600; font-size:14px; margin:6px 0; }
  .bloco-hash{ font:500 11px 'JetBrains Mono',ui-monospace,monospace; color:var(--faint); }
  .bloco-audio audio{ width:100%; height:34px; margin:4px 0 6px; }
  .previa{ width:100%; height:640px; border:1px solid var(--line); border-radius:6px; background:#fff; box-shadow:var(--sh); margin-top:8px; }

  .rp{ border-left:1px solid var(--line); padding:22px 18px; background:var(--side); display:flex; flex-direction:column; gap:20px; }
  @media(min-width:1101px){ .rp{ position:sticky; top:52px; align-self:start; max-height:calc(100vh - 52px); overflow:auto; } .rp:empty{ display:none; } }
  .rp h4{ font-size:12.5px; font-weight:600; color:var(--faint); margin-bottom:8px; }
  .baixar{ display:flex; flex-direction:column; gap:8px; }
  .bx{ display:flex; align-items:center; justify-content:center; gap:8px; height:36px; padding:0 14px; border-radius:8px;
    border:1px solid var(--line); background:var(--panel); font-weight:500; white-space:nowrap; }
  .bx:hover:not(:disabled){ border-color:var(--ac); }
  .bx:disabled{ opacity:.45; cursor:default; }
  .bx-minuta{ background:var(--ac); color:var(--acink); border-color:var(--ac); font-weight:600; }
  .bx-linha{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; }
  .bx-audio{ color:var(--ok); }
  .bloco-baixar{ margin-top:8px; font-size:12.5px; font-weight:500; color:var(--ok); background:var(--okbg); border:0; border-radius:7px; padding:5px 10px; }
  .spk{ display:flex; flex-direction:column; gap:8px; font-size:13px; }
  .spk label{ display:grid; grid-template-columns:28px minmax(0,1fr) auto; align-items:center; gap:8px; }
  .spk input{ height:32px; font-size:13px; padding:0 9px; }
  .spk small{ color:var(--faint); font-size:12px; }
  .opt{ display:flex; flex-direction:column; gap:8px; font-size:13px; }
  .opt label{ display:flex; gap:8px; align-items:flex-start; cursor:pointer; }
  .opt input{ accent-color:var(--ac); margin-top:3px; }
  .opt small{ display:block; color:var(--faint); font-size:12px; }
  .note{ color:var(--warn); background:var(--warnbg); border-radius:8px; padding:8px 10px; font-size:12.5px; margin-top:10px; }
  .note b{ font-weight:600; }
  .hint{ color:var(--faint); font-size:12px; margin-top:6px; }

  .carregando{ display:flex; align-items:center; gap:12px; color:var(--mut); font-weight:500; }
  .spin{ width:20px; height:20px; border:2.5px solid var(--line); border-top-color:var(--ac); border-radius:50%; animation:spin .8s linear infinite; flex-shrink:0; }
  @keyframes spin{ to{ transform:rotate(360deg); } }
  .barra{ margin-top:14px; height:4px; background:var(--sub); border-radius:999px; overflow:hidden; }
  .barra i{ display:block; height:100%; width:40%; border-radius:999px; background:var(--ac); animation:slide 1.4s ease-in-out infinite; }
  @keyframes slide{ 0%{ margin-left:-40% } 100%{ margin-left:100% } }

  /* ===================== CONVERSA DO WHATSAPP ===================== */
  .passos-linha{ list-style:none; display:flex; flex-wrap:wrap; gap:6px 22px; margin-top:14px; color:var(--mut); font-size:13px; counter-reset:p; justify-content:center; }
  .passos-linha li{ counter-increment:p; }
  .passos-linha li::before{ content:counter(p) '. '; color:var(--ac); font-weight:600; }
  .conv-info{ font-size:13px; color:var(--mut); margin-top:10px; }
  .conv-info b{ color:var(--ink); }
  .resumo-linha{ color:var(--mut); font-size:13px; margin-bottom:12px; }
  .resumo-linha span{ color:var(--ink); font-weight:600; }
  .conv-tl{ display:flex; flex-direction:column; }
  .dia{ display:flex; align-items:center; gap:12px; color:var(--faint); font-size:12.5px; font-weight:500; margin:14px 0 4px; }
  .dia::before, .dia::after{ content:""; flex:1; height:1px; background:var(--line); }
  .sis{ align-self:center; font-size:12px; color:var(--faint); text-align:center; max-width:90%; margin:4px 0; }
  .msg{ display:grid; grid-template-columns:32px minmax(0,1fr); gap:12px; padding:9px 0; }
  .msg .h{ display:flex; gap:10px; align-items:baseline; flex-wrap:wrap; }
  .msg .h b{ font-weight:600; font-size:13.5px; }
  .msg .h time{ color:var(--faint); font-size:12.5px; }
  .msg .txt{ font-size:15px; white-space:pre-wrap; overflow-wrap:anywhere; margin-top:1px; }
  .msg .anexo{ margin-top:6px; border:1px solid var(--line); border-radius:10px; background:var(--panel); overflow:hidden; max-width:520px; }
  .msg .anexo audio, .msg .anexo video{ display:block; width:100%; }
  .msg .anexo audio{ height:40px; }
  .msg .anexo video{ max-height:260px; background:#000; }
  .msg .anexo img{ display:block; max-width:100%; max-height:260px; }
  .msg .anexo .pe{ padding:8px 12px; border-top:1px solid var(--line); }
  .msg q{ display:block; quotes:none; font-size:14.5px; line-height:1.6; margin-top:6px; white-space:pre-wrap; }
  .midia-st{ display:inline-flex; align-items:center; gap:6px; font-size:12px; color:var(--faint); }
  .midia-st.ok{ color:var(--ok); } .midia-st.erro{ color:var(--erro); } .midia-st.aviso{ color:var(--warn); }
  .midia-st .spin{ width:13px; height:13px; border-width:2px; }
  .alerta{ color:var(--warn); background:var(--warnbg); border-radius:8px; padding:9px 11px; font-size:13px; margin-bottom:12px; }
  .rp .btn{ margin-top:12px; height:38px; font-size:14px; }
  .rp .opcoes{ flex-direction:column; gap:8px; }
  .rp .op{ flex-wrap:nowrap; align-items:flex-start; }
  .rp .op input{ margin-top:2px; }
  .rp input[type=text]{ height:34px; font-size:13px; }
  .rp .hash-linha{ border:1px solid var(--line); background:var(--panel); border-radius:8px; padding:8px 10px; margin-top:0; }
  .rp .previa-btns{ margin-top:12px; }

  /* ===================== MEUS ARQUIVOS ===================== */
  .busca{ margin:18px 0 12px; }
  .tbl{ border:1px solid var(--line); border-radius:12px; overflow:hidden; background:var(--panel); }
  .vazia-lista{ text-align:center; color:var(--faint); padding:30px 16px; }
  .linha{ display:grid; grid-template-columns:minmax(0,1fr) 64px 90px auto; align-items:center; column-gap:14px; padding:10px 14px; border-top:1px solid var(--line); }
  .linha:first-child{ border-top:0; }
  .linha:hover{ background:var(--side); }
  .play{ display:none; }
  .linha-nome{ display:flex; align-items:center; gap:8px; min-width:0; }
  .linha .nome{ font-weight:500; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
  .ref-cliente{ flex:0 0 auto; font-size:12px; color:var(--mut); background:var(--sub); border-radius:999px; padding:1px 8px; white-space:nowrap; max-width:45%; overflow:hidden; text-overflow:ellipsis; }
  .min-usado, .linha .data{ font-size:12.5px; color:var(--mut); text-align:right; white-space:nowrap; font-variant-numeric:tabular-nums; }
  .acoes{ display:flex; gap:6px; align-items:center; }
  .mini{ font-weight:500; font-size:12.5px; border:1px solid var(--line); background:var(--panel); border-radius:7px; height:30px; padding:0 10px;
    display:inline-flex; align-items:center; justify-content:center; gap:4px; white-space:nowrap; }
  .mini:hover{ border-color:var(--ac); }
  .mini-vazio{ display:none; }
  .mini-minuta{ color:var(--ac); border-color:color-mix(in srgb,var(--ac) 40%,var(--line)); }
  .mini-audio{ color:var(--ok); }
  .mini-del{ color:var(--erro); width:30px; padding:0; }
  .nota-24h{ font-size:12.5px; color:var(--faint); margin:10px 4px 0; }

  footer{ color:var(--faint); font-size:12.5px; line-height:1.8; margin:20px auto 0; width:100%; max-width:980px; padding:16px 28px 28px; border-top:1px solid var(--line); }
  footer a{ color:var(--mut); font-weight:500; text-decoration:underline; text-underline-offset:2px; }

  .whats-flut{ position:fixed; right:20px; bottom:20px; z-index:80; display:flex; align-items:center; gap:8px;
    background:var(--panel); color:var(--ink); border:1px solid var(--line); font-weight:500; font-size:13px; padding:10px; border-radius:999px; box-shadow:var(--sh); }
  .whats-flut span{ display:none; }
  .whats-flut svg{ width:20px; height:20px; color:#16a34a; }

  /* ===================== COMPRA (modal) ===================== */
  .modal-planos{ position:fixed; inset:0; z-index:100; display:none; align-items:flex-start; justify-content:center; padding:5vh 14px 14px; }
  .modal-planos.aberto{ display:flex; }
  .modal-fundo{ position:absolute; inset:0; background:rgba(10,10,12,.45); backdrop-filter:blur(3px); }
  .modal-caixa{ position:relative; width:100%; max-width:920px; background:var(--bg); border:1px solid var(--line); border-radius:14px;
    padding:24px; max-height:90vh; overflow:auto; box-shadow:0 30px 80px -20px rgba(0,0,0,.45); animation:pop .16s ease; }
  @keyframes pop{ from{ transform:translateY(-6px); opacity:0 } }
  .modal-x{ position:absolute; top:14px; right:14px; width:32px; height:32px; border-radius:8px; border:1px solid var(--line); background:var(--panel); color:var(--mut); }
  .co-head h2{ font-size:20px; font-weight:600; letter-spacing:-.02em; }
  .co-sub{ font-size:13px; color:var(--mut); margin:4px 44px 18px 0; }
  .co-seguro{ font-size:12px; font-weight:500; color:var(--ok); background:var(--okbg); border-radius:999px; padding:2px 9px; margin-right:6px; }
  .co-grid{ display:grid; grid-template-columns:minmax(0,1.3fr) minmax(0,.9fr); border:1px solid var(--line); border-radius:12px; overflow:hidden; }
  .co-pane{ padding:20px; }
  .co-pane + .co-pane{ background:var(--side); border-left:1px solid var(--line); }
  .co-step{ font-weight:600; font-size:13.5px; margin:0 0 10px; display:flex; gap:8px; align-items:center; }
  .co-step i{ font-style:normal; width:20px; height:20px; border-radius:50%; background:var(--sub); color:var(--mut); display:inline-grid; place-items:center; font-size:11.5px; }
  .co-step.dois{ margin-top:20px; }
  .periodo-toggle, .metodo-toggle{ display:inline-flex; background:var(--sub); border-radius:8px; padding:3px; gap:2px; margin-bottom:12px; flex-wrap:wrap; }
  .per-op, .met-op{ font-weight:500; font-size:13px; border:0; background:transparent; color:var(--mut); padding:6px 12px; border-radius:6px; }
  .per-op.ativo, .met-op.ativo{ background:var(--panel); color:var(--ink); box-shadow:0 1px 2px rgba(0,0,0,.1); }
  .per-op span{ color:var(--ok); font-weight:600; font-size:11.5px; }
  .pacotes{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; }
  .pacote{ position:relative; border:1px solid var(--line); border-radius:10px; padding:18px 10px 12px; text-align:center; background:var(--panel); transition:.15s; }
  .pacote:hover{ border-color:var(--ac); }
  .pacote.destaque{ box-shadow:inset 0 0 0 1.5px var(--ac); border-color:var(--ac); background:var(--acbg); }
  .pkg-badge{ position:absolute; top:-9px; left:50%; transform:translateX(-50%); white-space:nowrap; font-size:11px; font-weight:600;
    color:var(--acink); background:var(--ac); padding:1px 8px; border-radius:999px; }
  .pkg-badge.verde{ background:var(--ok); color:#fff; }
  .pacote .min{ font-weight:600; font-size:22px; letter-spacing:-.02em; line-height:1.1; }
  .pacote .min small{ font-size:13px; font-weight:500; color:var(--mut); }
  .pacote .preco-cheio{ font-size:12px; color:var(--faint); text-decoration:line-through; margin-top:6px; }
  .pacote .preco{ font-weight:600; font-size:16px; margin-top:4px; }
  .pacote .preco-min{ font-size:12px; color:var(--mut); margin-top:2px; }
  .pacote .preco-obs{ font-size:11.5px; color:var(--faint); margin-top:2px; }
  .tag-cnb{ font-size:10.5px; font-weight:600; color:var(--ok); background:var(--okbg); border-radius:6px; padding:1px 5px; margin-left:3px; }
  .pacote button{ width:100%; margin-top:10px; font-weight:600; font-size:13.5px; border:1px solid var(--line); border-radius:8px; height:34px; background:var(--panel); }
  .pacote.destaque button{ background:var(--ac); color:var(--acink); border-color:var(--ac); }
  .pacote button:hover{ border-color:var(--ac); }
  .cupons{ display:grid; grid-template-columns:1fr 1fr; gap:8px; margin:12px 0 4px; }
  .cupom-info{ font-size:12.5px; font-weight:500; color:var(--ok); min-height:16px; margin:2px 2px 4px; }
  .cupom-info.err{ color:var(--erro); }
  .notas-planos{ font-size:12px; color:var(--faint); line-height:1.7; margin-top:12px; }
  .boleto-form{ display:none; margin-top:4px; }
  .boleto-form.aberto{ display:block; }
  .bf-aviso{ font-size:12.5px; color:var(--mut); margin-bottom:8px; }
  .bf-grid{ display:grid; grid-template-columns:1fr 1fr; gap:8px; }
  .bf-2col{ grid-column:1/-1; }
  .resumo-vazio{ color:var(--mut); font-size:13.5px; }
  .pixbox{ text-align:center; display:none; }
  #pixvalor{ font-weight:600; margin:2px 0 10px; font-size:16px; }
  #pixqr{ width:190px; max-width:80%; border-radius:10px; background:#fff; padding:6px; border:1px solid var(--line); }
  .pixcopia{ display:flex; gap:8px; margin-top:10px; }
  .pixcopia input{ flex:1; font-size:12.5px; }
  .pixcopia button{ font-weight:600; font-size:13px; border:0; color:var(--acink); background:var(--ac); border-radius:8px; padding:0 14px; }
  .boleto-abrir{ display:inline-block; font-weight:600; color:var(--acink); background:var(--ac); border-radius:8px; padding:10px 16px; }
  #pixespera{ font-size:13px; color:var(--mut); margin-top:14px; display:flex; align-items:center; justify-content:center; gap:9px; }
  .pixspin{ width:14px; height:14px; border:2px solid var(--line); border-top-color:var(--ok); border-radius:50%; display:inline-block; animation:spin .8s linear infinite; }
  .pixatualizar{ margin-top:14px; font-weight:600; font-size:13.5px; border:1px solid var(--line); border-radius:8px; padding:9px 16px; background:var(--panel); }
  #pixsucesso{ text-align:center; padding:10px; }
  #pixsucesso .ok-ic{ font-size:36px; }
  #pixsucesso .ok-tit{ font-weight:600; font-size:18px; margin-top:6px; }
  #pixsucesso .ok-sub{ color:var(--mut); font-size:13.5px; margin-top:6px; }
  .co-trust{ margin-top:16px; padding-top:12px; border-top:1px solid var(--line); font-size:12px; color:var(--faint); text-align:center; }

  /* dados da serventia, recentes */
  .dados-caixa{ max-width:560px; margin-top:6vh; }
  .dados-caixa h2{ font-size:19px; font-weight:600; }
  .dados-grid{ display:grid; grid-template-columns:1fr 1fr; gap:12px; }
  .dados-grid label{ display:flex; flex-direction:column; gap:5px; font-size:12.5px; font-weight:500; color:var(--mut); }
  .dados-2{ grid-column:1/-1; }
  .dados-acoes{ display:flex; justify-content:flex-end; gap:8px; margin-top:16px; }
  .dados-acoes .bx{ min-width:110px; }
  .note-dados{ font-size:12.5px; color:var(--mut); background:var(--panel); border:1px solid var(--line); border-radius:8px; padding:9px 11px; }
  .note-dados .link-btn{ font-size:12.5px; }
  .dados-m{ display:none; }
  .sech{ display:flex; align-items:center; justify-content:space-between; margin:30px 0 10px; }
  .sech h3{ font-size:15px; font-weight:600; }
  .drop-tudo{ position:fixed; inset:0; z-index:150; display:none; place-items:center; background:color-mix(in srgb,var(--ac) 12%,transparent);
    border:3px dashed var(--ac); pointer-events:none; font-size:18px; font-weight:600; color:var(--ac); }
  .drop-tudo.on{ display:grid; }
  @media(max-width:560px){ .dados-grid{ grid-template-columns:minmax(0,1fr); } }

  /* login por código */
  .tutorial-caixa{ max-width:960px; margin-top:4vh; padding:18px; }
  .tutorial-caixa h2{ font-family:var(--serif); font-size:27px; font-weight:600; margin:0 40px 4px 0; }
  .tutorial-caixa p{ color:var(--mut); margin:0 0 12px; font-size:14px; }
  .tutorial-caixa video{ display:block; width:100%; aspect-ratio:16/9; background:#2b0a14; border-radius:10px; }
  .btn-tutorial{ display:inline-flex; align-items:center; gap:9px; margin-top:16px; padding:9px 16px 9px 10px; border-radius:999px;
    border:1px solid var(--line); background:var(--panel); color:var(--ac); font:600 14px Inter,system-ui,sans-serif; cursor:pointer; }
  .btn-tutorial:hover{ border-color:var(--ouro); }
  .btn-tutorial .play{ width:26px; height:26px; border-radius:50%; background:var(--ac); color:var(--acink); display:grid; place-items:center; }
  .btn-tutorial .play svg{ width:12px; height:12px; margin-left:2px; }
  .btn-tutorial small{ color:var(--faint); font-weight:500; }
  .login-caixa{ max-width:400px; margin-top:8vh; text-align:center; }
  .login-ic{ width:44px; height:44px; border-radius:12px; display:grid; place-items:center; background:var(--acbg); color:var(--ac); margin:4px auto 12px; }
  .login-ic svg{ width:22px; height:22px; }
  .login-caixa h2{ font-size:19px; font-weight:600; letter-spacing:-.01em; }
  .login-sub{ color:var(--mut); font-size:13.5px; margin:6px 0 16px; overflow-wrap:anywhere; }
  .login-sub b{ color:var(--ink); font-weight:600; }
  #loginCodigo{ height:52px; text-align:center; font:600 24px/1 'JetBrains Mono',ui-monospace,monospace; letter-spacing:.35em; padding-left:.35em; }
  .login-msg{ min-height:20px; margin-top:8px; font-size:13px; color:var(--mut); }
  .login-msg.err{ color:var(--erro); } .login-msg.ok{ color:var(--ok); }
  .login-caixa .btn{ margin-top:10px; }

  /* ===================== ESTILO CARTÓRIO (vinho e dourado) ===================== */
  .cab h1, .dtitle, .co-head h2, .dados-caixa h2, .login-caixa h2, .sech h3{ font-family:var(--serif); font-weight:600; letter-spacing:0; }
  .cab h1{ font-size:40px; line-height:1.05; color:var(--ac); }
  :root[data-tema="escuro"] .cab h1{ color:var(--ink); }
  .dtitle{ font-size:30px; } .co-head h2{ font-size:28px; } .dados-caixa h2, .login-caixa h2{ font-size:27px; } .sech h3{ font-size:22px; }
  .hero{ padding:10px 0 4px; }
  .hero h1{ font-size:64px; line-height:.98; margin-top:14px; }
  .hero h1 em{ font-style:italic; color:var(--ouro); }
  :root:not([data-tema="escuro"]) .hero h1 em{ color:#9A7638; }
  .hero p{ font-size:16.5px; line-height:1.6; margin-top:14px; max-width:62ch; }
  .selo-topo{ display:inline-flex; align-items:center; gap:8px; font-size:12px; letter-spacing:.08em; text-transform:uppercase; font-weight:500;
    color:var(--mut); border:1px solid var(--line); background:var(--panel); border-radius:999px; padding:5px 12px; }
  .selo-topo i{ width:7px; height:7px; border-radius:50%; background:var(--ok); }
  .card{ border-radius:20px; box-shadow:var(--sh); }
  .envio{ padding:26px; margin-top:26px; }
  .drop{ border:1.5px dashed var(--ouro); background:color-mix(in srgb,var(--ouro) 7%,var(--panel)); border-radius:16px; padding:34px 18px; gap:8px; }
  .drop:hover, .drop.over{ border-color:var(--ac); background:var(--acbg); }
  .drop .ico{ width:60px; height:60px; border-radius:50%; background:var(--lat); color:var(--ouro-cl); }
  :root[data-tema="escuro"] .drop .ico{ background:#5B1A3A; }
  .drop .ico svg{ width:26px; height:26px; }
  .drop b{ font-family:var(--serif); font-size:25px; font-weight:600; line-height:1.15; }
  .formatos{ font-size:13px; color:var(--mut); }
  .btn{ height:52px; border-radius:12px; font-size:16px; box-shadow:inset 0 -2px 0 var(--ouro); }
  .bx-minuta, .pacote.destaque button, .pixcopia button, .boleto-abrir, .novo-btn{ box-shadow:inset 0 -2px 0 var(--ouro); }
  .garantias{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:20px; margin-top:26px; }
  .gar{ display:flex; gap:14px; align-items:flex-start; }
  .gar-ic{ width:40px; height:40px; border-radius:50%; border:1px solid var(--ouro); color:var(--ac); display:grid; place-items:center; flex:none; }
  .gar-ic svg{ width:18px; height:18px; }
  .gar b{ display:block; font-weight:600; font-size:14.5px; }
  .gar span{ display:block; font-size:13px; line-height:1.45; color:var(--mut); margin-top:2px; }
  .pkg-badge{ background:var(--ouro); color:#2A1E22; }
  .pacote .min{ font-family:var(--serif); font-size:30px; }
  .saldo-num{ font-family:var(--serif); font-size:30px; font-weight:600; }
  .saldo-num small{ font-family:'Inter',sans-serif; }
  /* menu lateral vinho (computador) */
  @media(min-width:861px){
    .side{ background:var(--lat); color:var(--lat-ink); border-right:1px solid var(--lat-line); padding:22px 16px; gap:6px; }
    .brand{ padding:4px 6px 20px; gap:12px; }
    .brand-selo{ width:42px; height:42px; border-radius:50%; border:1.5px solid var(--ouro); display:grid; place-items:center; flex:none; }
    .brand-selo img{ width:26px; height:26px; }
    .brand b{ font-family:var(--serif); font-size:22px; font-weight:600; }
    .brand small{ color:var(--lat-mut); font-size:10px; letter-spacing:.06em; text-transform:uppercase; margin-top:3px; }
    .novo-btn{ background:var(--ouro-cl); color:#2A1E22; height:42px; border-radius:10px; margin-bottom:14px; box-shadow:none; }
    .nv{ color:var(--lat-mut); height:42px; border-radius:10px; font-size:14.5px; }
    .nv:hover, .nv.ativo{ background:var(--lat-hover); color:var(--lat-ink); }
    .nv.ativo svg{ color:var(--ouro-cl); }
    .nv .cnt{ color:var(--lat-mut); }
    .conta{ background:transparent; border:1px solid var(--lat-line); border-radius:14px; padding:16px; }
    .conta label, .saldo{ color:var(--lat-mut); }
    .conta label{ font-size:10.5px; letter-spacing:.12em; text-transform:uppercase; }
    .conta input{ background:rgba(255,255,255,.08); border-color:var(--lat-line); color:var(--lat-ink); }
    .conta input::placeholder{ color:var(--lat-mut); opacity:.75; }
    .saldo-num{ color:var(--lat-ink); }
    .saldo-num small{ color:var(--lat-mut); font-family:'Inter',sans-serif; }
    .btn-planos{ background:transparent; color:var(--ouro-cl); border-color:var(--lat-line); }
    .btn-planos:hover{ border-color:var(--ouro-cl); color:var(--lat-ink); }
    .conta .link-btn{ color:var(--ouro-cl); }
    .tema{ color:var(--lat-mut); }
    .tema:hover{ background:var(--lat-hover); color:var(--lat-ink); }
    .page{ padding-top:40px; }
  }

  /* ===================== CELULAR E TABLET ===================== */
  @media(max-width:1100px){
    .docwrap{ grid-template-columns:minmax(0,1fr); }
    .rp{ border-left:0; border-top:1px solid var(--line); }
    .conv .rp{ order:-1; border-top:0; border-bottom:1px solid var(--line); }
  }
  @media(max-width:860px){
    .app{ grid-template-columns:minmax(0,1fr); }
    .side{ position:static; height:auto; padding:0; border:0; background:none; }
    .side .brand, .novo-btn, .tema, .conta label{ display:none; }
    .menu{ position:fixed; left:0; right:0; bottom:0; z-index:90; flex-direction:row; justify-content:space-around; gap:0;
      background:var(--bg); border-top:1px solid var(--line); padding:4px 4px calc(4px + env(safe-area-inset-bottom,0px)); }
    .nv{ flex-direction:column; gap:2px; height:auto; font-size:11px; padding:6px 2px; flex:1; justify-content:center; text-align:center; background:none !important; }
    .nv.ativo{ color:var(--ac); }
    .nv svg{ width:20px; height:20px; }
    .nv .cnt{ display:none; }
    .nv-dados{ display:none; }
    .dados-m{ display:inline; margin-left:auto; font-size:13px; }
    .conta{ margin:12px 16px 0; flex-direction:row; flex-wrap:wrap; align-items:center; }
    .conta input{ flex:1 1 170px; }
    .conta > div{ flex:0 0 auto; }
    .saldo{ display:none; }
    .btn-planos{ padding:0 12px; }
    .top{ padding:0 16px; }
    .marca-m{ display:flex; align-items:center; gap:8px; font-weight:600; }
    .marca-m img{ width:26px; height:26px; }
    .crumb{ display:none; }
    .page{ padding:20px 16px 24px; }
    .hero h1{ font-size:44px; }
    .hero p{ font-size:15px; }
    .garantias{ grid-template-columns:minmax(0,1fr); gap:14px; }
    .envio{ padding:16px; }
    .drop b{ font-size:21px; }
    .marca-m{ font-family:var(--serif); font-size:20px; }
    .doc{ padding:18px 16px 24px; }
    .rp{ padding:18px 16px; }
    .docwrap{ margin-top:20px; }
    .player{ top:56px; }
    .player span{ display:none; }
    #contaSlotM .conta{ margin:12px 16px 0; }
    footer{ padding:16px 16px 100px; }
    .whats-flut{ bottom:76px; padding:10px; }
    .whats-flut span{ display:none; }
    .linha{ grid-template-columns:minmax(0,1fr) auto; row-gap:6px; }
    .min-usado{ text-align:left; }
    .acoes{ grid-column:1/-1; flex-wrap:wrap; }
    .co-grid{ grid-template-columns:minmax(0,1fr); }
    .co-pane + .co-pane{ border-left:0; border-top:1px solid var(--line); }
    .previa{ height:480px; }
  }
  @media(max-width:560px){
    .pacotes, .cupons, .bf-grid{ grid-template-columns:minmax(0,1fr); }
    .bf-2col{ grid-column:auto; }
    .modal-caixa{ padding:18px 14px; }
  }
  @media (prefers-reduced-motion: reduce){ *{ animation:none!important; transition:none!important; } }

  /* ===================== PÁGINA OU VÍDEO POR LINK ===================== */
  .lk-campo{ display:flex; gap:10px; }
  .lk-campo input{ flex:1; font-size:16px; }
  .cap-img{ border:1px solid var(--line); border-radius:10px; overflow:auto; max-height:72vh; background:#fff; box-shadow:var(--sh); }
  .cap-img img{ width:100%; display:block; }
  .cap-legenda{ font-size:12.5px; color:var(--faint); margin-top:8px; }
  .lk-texto{ white-space:pre-wrap; font-size:14.5px; line-height:1.6; border:1px solid var(--line); border-radius:10px; padding:16px 18px; background:var(--panel); max-height:72vh; overflow:auto; overflow-wrap:anywhere; }
  .lk-reg{ display:grid; grid-template-columns:auto minmax(0,1fr); gap:4px 10px; font-size:12.5px; }
  .lk-reg dt{ color:var(--faint); }
  .lk-reg dd{ color:var(--ink); overflow-wrap:anywhere; }
  .lk-hash{ font:500 10.5px 'JetBrains Mono',ui-monospace,monospace; color:var(--faint); word-break:break-all; margin-bottom:8px; }
  .lk-hash b{ display:block; font:600 12px var(--sans, inherit); color:var(--mut); margin-bottom:1px; }
  .lk-video video{ width:100%; max-height:420px; border-radius:10px; background:#000; margin-bottom:10px; }
  .lk-vstatus{ font-size:13px; color:var(--mut); margin-bottom:8px; }
  .lk-vstatus b{ color:var(--ink); }
  .lk-ok{ color:var(--ok, #1f7a4d); font-weight:600; }
  .rp .bx + .bx{ margin-top:0; }
  .lk-sec{ display:flex; flex-direction:column; gap:8px; }
</style>
</head>
<body>
<div class="app">
  <aside class="side">
    <a class="brand" href="#transcrever"><span class="brand-selo"><img src="data:image/png;base64,__AVATAR__" alt=""></span><span><b>Serventia Voz</b><small id="nomeServentiaMenu">Transcrição para cartórios</small></span></a>
    <a class="novo-btn" href="#transcrever" id="novoBtn"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>Nova transcrição</a>
    <nav class="menu" aria-label="Menu">
      <a class="nv" href="#transcrever" data-view="transcrever">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>Transcrever</a>
      <a class="nv" href="#conversa" data-view="conversa">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg>WhatsApp</a>
      <a class="nv" href="#link" data-view="link">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>Vídeo ou página</a>
      <a class="nv" href="#arquivos" data-view="arquivos">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h6l2 2h8v11H4z"/></svg>Meus arquivos<span class="cnt" id="contaArquivos"></span></a>
      <button class="nv" type="button" onclick="abrirPlanos()">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/></svg>Planos e saldo</button>
      <button class="nv nv-dados" type="button" onclick="abrirDados()">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6M3 21h18"/></svg>Dados da serventia</button>
      <button class="nv" type="button" onclick="abrirTutorial()">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/></svg>Como usar (vídeo)</button>
    </nav>
    <div class="conta">
      <label for="email">Seu e-mail</label>
      <input type="email" id="email" placeholder="seu@email.com.br" autocomplete="email">
      <div><div class="saldo-num" id="saldoMin">— <small>min</small></div><div class="saldo" id="saldo">para ver o seu saldo</div></div>
      <button class="btn-planos" type="button" onclick="abrirPlanos()">Comprar minutos</button>
      <button class="link-btn dados-m" type="button" onclick="abrirDados()">Dados da serventia</button>
    </div>
    <button class="tema" id="temaBtn" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg><span>Modo escuro</span></button>
  </aside>

  <main class="main">
    <div class="top">
      <a class="marca-m" href="#transcrever"><img class="ic-claro" src="data:image/png;base64,__AVATAR_ROXO__" alt=""><img class="ic-escuro" src="data:image/png;base64,__AVATAR_ROSA__" alt="">Serventia Voz</a>
      <div class="crumb" id="crumb"></div>
      <div class="top-acoes">
        <button class="ib-tut" type="button" onclick="abrirTutorial()" aria-label="Ver o vídeo tutorial"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5l12 7-12 7z"/></svg>Tutorial</button>
        <button class="ib" type="button" id="temaBtnTopo" aria-label="Trocar tema claro ou escuro"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg></button>
      </div>
    </div>

    <div id="contaSlotM"></div>
    <!-- ===================== TRANSCREVER ===================== -->
    <section class="view" id="v-transcrever">
      <div class="page">
        <div class="cab hero"><span class="selo-topo"><i></i>Transcrição com cadeia de custódia</span>
          <h1>Voz vira texto.<br>Texto vira <em>ata.</em></h1>
          <p>Áudio, vídeo, link do YouTube ou a conversa inteira do WhatsApp. Você recebe o texto com o tempo de cada fala, o hash de integridade e a pré-minuta da ata notarial.</p>
          <button type="button" class="btn-tutorial" onclick="abrirTutorial()"><span class="play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 4l14 8-14 8z"/></svg></span>Veja como funciona <small>· vídeo de 2 min</small></button></div>
        <div class="card envio">
          <div class="drop" id="drop">
            <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5M5 20h14"/></svg></div>
            <div><b>Arraste os arquivos aqui ou toque para escolher</b></div>
            <div class="formatos">Pode escolher vários para uma ata só. MP3, OPUS e OGG do WhatsApp, M4A, WAV, MP4, MOV e outros.</div>
            <div class="arq" id="nomeArq"></div>
            <input type="file" id="arquivo" hidden multiple accept="audio/*,video/*,.mp3,.mp4,.wav,.aac,.m4a,.webm,.flac,.opus,.avi,.m4v,.mpeg,.mov,.ogv,.mpg,.wmv,.ogm,.ogg,.au,.wma,.aiff,.oga,.amr,.mkv">
          </div>
          <ul class="fila-audios" id="filaAudios"></ul>
          <div class="fila-dica" id="filaDica">Vários áudios viram <b>uma única ata notarial</b>, na ordem acima (use ▲▼ para mudar).</div>
          <div class="links"><button type="button" class="link-btn" id="mostrarLink">Colar um link do YouTube</button><a class="link-btn" href="#conversa">Transcrever uma conversa inteira do WhatsApp</a><a class="link-btn" href="#link">Ata de vídeo de rede social ou página da internet</a></div>
          <input type="text" id="url" class="campo-link" placeholder="https://www.youtube.com/watch?v=..." hidden>
          <input type="text" id="referencia" style="margin-top:14px" placeholder="Referência do cliente (opcional): CPF, telefone ou nome">
          <div class="opcoes">
            <label class="op"><input type="checkbox" id="ts" checked> Marcar o tempo de cada fala</label>
            <label class="op"><input type="checkbox" id="melhorar"> Melhorar o áudio (reduz ruídos) <span class="op-dobro">gasta o dobro</span></label>
          </div>
          <button class="btn" id="btn">Transcrever agora</button>
        </div>
        <div class="garantias">
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><div><b>Hash SHA-256</b><span>Cada arquivo recebe sua impressão digital antes de sair do computador.</span></div></div>
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><div><b>Tempo de cada fala</b><span>Marcação minuto a minuto, pronta para citar na ata.</span></div></div>
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg></span><div><b>Pré-minuta da ata</b><span>Com os dados da serventia já preenchidos, em Word.</span></div></div>
        </div>
        <div id="recentesBox" hidden>
          <div class="sech"><h3>Recentes</h3><a class="link-btn" href="#arquivos">Ver todos</a></div>
          <div class="tbl" id="listaRecentes"></div>
        </div>
      </div>

      <div class="docwrap" id="resultado" hidden>
        <div class="doc">
          <h2 class="dtitle" id="docTitulo">Transcrição</h2>
          <div class="abas" role="tablist">
            <button class="aba ativo" type="button" id="abaTexto">Transcrição</button>
            <button class="aba" type="button" id="abaPrevia" disabled>Pré-minuta da ata</button>
          </div>
          <div class="player" id="player" hidden><audio id="audioPlayer" controls preload="metadata"></audio><span>Toque numa fala para ouvir</span></div>
          <div class="saida vazio" id="transc">A transcrição aparece aqui.</div>
          <iframe class="previa" id="previa" title="Prévia da pré-minuta" sandbox="" hidden></iframe>
        </div>
        <aside class="rp">
          <div class="baixar">
            <button class="bx bx-minuta" id="bxMinuta" disabled>Baixar pré-minuta (Word)</button>
            <div class="bx-linha">
              <button class="bx bx-word" id="bxWord" disabled>Word</button>
              <button class="bx bx-txt" id="bxTxt" disabled>TXT</button>
              <button class="bx bx-copiar" id="bxCopiar" disabled>Copiar</button>
            </div>
            <button class="bx bx-audio" id="bxAudio" style="display:none">Baixar áudio melhorado</button>
          </div>
          <div class="note-dados" id="avisoDados" hidden>Para a ata sair com cidade, serventia e tabelião preenchidos, <button type="button" class="link-btn" onclick="abrirDados()">preencha os dados da serventia</button>.</div>
          <div id="painelAta" hidden>
            <div id="painelLocutores"></div>
            <div style="margin-top:20px">
              <h4>O que vai para a ata</h4>
              <div class="opt">
                <label><input type="radio" name="modoAta" value="todo" checked><span>Conversa inteira<small>Recomendado para prova</small></span></label>
                <label><input type="radio" name="modoAta" value="trechos"><span>Só os trechos marcados (<span id="nMarcados">0</span>)<small>Use “Marcar para a ata” em cada fala</small></span></label>
              </div>
              <div class="note" id="avisoTrechos" hidden><b>Atenção:</b> ata só com trechos pode ser questionada por tirar falas do contexto e prejudicar a prova. A ata vai indicar o que foi omitido e que a íntegra fica arquivada.</div>
            </div>
          </div>
        </aside>
      </div>
    </section>

    <!-- ===================== CONVERSA DO WHATSAPP ===================== -->
    <section class="view" id="v-conversa" hidden>
      <div class="page" id="convEntrada">
        <div class="cab"><h1>Conversa do WhatsApp</h1>
          <p>Envie a conversa exportada do WhatsApp. Textos, áudios, vídeos e fotos ficam na ordem, prontos para a ata.</p></div>
        <div class="card envio">
          <div class="drop" id="dropConversa">
            <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 5h16v11H9l-5 4z"/><path d="M12 7v6M9 10l3 3 3-3"/></svg></div>
            <div><b>Arraste aqui a conversa exportada ou toque para escolher</b></div>
            <div class="formatos">O arquivo .zip que o WhatsApp cria (ou o .txt com os áudios)</div>
            <input type="file" id="arqConversa" hidden multiple accept=".zip,.txt,application/zip,text/plain,audio/*,video/*,image/*">
          </div>
          <ol class="passos-linha" id="convComo"><li>Abra a conversa no WhatsApp</li><li>Mais › Exportar conversa › Incluir mídia</li><li>Escolha Serventia Voz (no iPhone, Salvar em Arquivos e envie aqui)</li></ol>
          <div class="conv-info" id="convLendo" hidden><span class="spin" style="display:inline-block;vertical-align:middle;margin-right:8px;width:16px;height:16px;border-width:2px"></span>Lendo a conversa…</div>
        </div>
      </div>

      <div class="docwrap conv" id="convArea" hidden style="margin-top:0;border-top:0">
        <div class="doc">
          <h2 class="dtitle" id="convTitulo">Conversa</h2>
          <p class="resumo-linha" style="margin-top:6px"><span id="cMsgs">0</span> mensagens · <span id="cAud">0</span> áudios · <span id="cVid">0</span> vídeos · <span id="cImg">0</span> fotos</p>
          <div class="conv-tl" id="convTl"></div>
          <iframe class="previa" id="convPrevia" title="Prévia da pré-minuta da conversa" sandbox="" hidden></iframe>
        </div>
        <aside class="rp">
          <div>
            <div id="convAlertas"></div>
            <div class="baixar">
              <button class="bx bx-minuta" id="convMinuta">Baixar pré-minuta (Word)</button>
              <div class="bx-linha">
                <button class="bx" id="convPrevBtn">Ver prévia</button>
                <button class="bx" id="convWord">Word</button>
                <button class="bx" id="convTxt">TXT</button>
              </div>
            </div>
          </div>
          <div>
            <h4>Transcrever áudios e vídeos</h4>
            <input type="text" id="convRef" placeholder="Referência do cliente (opcional)">
            <div class="opcoes">
              <label class="op"><input type="checkbox" id="convTs"> Marcar o tempo dentro de cada áudio</label>
              <label class="op"><input type="checkbox" id="convMelhorar"> Melhorar os áudios <span class="op-dobro">gasta o dobro</span></label>
            </div>
            <button class="btn" id="convBtn">Transcrever áudios e vídeos</button>
            <div class="conv-info" id="convEstimativa"></div>
          </div>
          <div>
            <h4>Integridade (SHA-256)</h4>
            <div class="hash-linha" id="convHash" hidden></div>
            <p class="nota">As fotos entram com nome e hash; a descrição fica com você. Textos e fotos não saem do seu aparelho.</p>
            <div class="links"><button type="button" class="link-btn" id="convNova">Abrir outra conversa</button></div>
          </div>
        </aside>
      </div>
    </section>

    <!-- ===================== PÁGINA OU VÍDEO POR LINK ===================== -->
    <section class="view" id="v-link" hidden>
      <div class="page" id="linkEntrada">
        <div class="cab"><h1>Vídeo de rede social ou página</h1>
          <p>Cole o link do vídeo ou da postagem (Instagram, TikTok, YouTube, Facebook, X, Kwai) ou de qualquer página. O sistema abre o link, registra a data e a hora, tira a foto da tela inteira, baixa e transcreve o vídeo e calcula o hash de tudo.</p></div>
        <div class="card envio">
          <div class="lk-campo"><input type="text" id="linkUrl" inputmode="url" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="https://www.instagram.com/reel/...  ·  https://www.tiktok.com/@.../video/...  ·  https://youtu.be/..."></div>
          <input type="text" id="linkRef" style="margin-top:12px" placeholder="Referência do cliente (opcional): CPF, telefone ou nome">
          <button class="btn" id="linkBtn">Capturar página</button>
          <ol class="passos-linha"><li>Cole o link</li><li>Confira a foto da postagem</li><li>Transcreva o vídeo</li><li>Baixe a pré-minuta e o pacote</li></ol>
          <div class="conv-info" id="linkInfo" style="text-align:center">Cada captura usa 1 minuto do saldo. A transcrição do vídeo é cobrada pela duração, como nos áudios.</div>
        </div>
        <div class="garantias">
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/></svg></span><div><b>Foto da página inteira</b><span>Do topo ao fim, como aparece no navegador, com data e hora do servidor.</span></div></div>
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><div><b>Hash de cada peça</b><span>Foto, código da página, texto e vídeo, com SHA-256.</span></div></div>
          <div class="gar"><span class="gar-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg></span><div><b>Pré-minuta e pacote</b><span>Ata em Word e um .zip com tudo para arquivar.</span></div></div>
        </div>
        <p class="nota" style="margin-top:18px;color:var(--faint);font-size:13px">Perfis fechados, grupos e stories que só abrem com login não aparecem para o sistema. Se o site não liberar o vídeo, baixe-o no celular (ou grave a tela) e envie o arquivo na tela seguinte: ele entra na mesma ata, com hash.</p>
      </div>

      <div class="docwrap" id="linkArea" hidden style="margin-top:0;border-top:0">
        <div class="doc">
          <h2 class="dtitle" id="linkTitulo">Página</h2>
          <p class="resumo-linha" style="margin-top:6px"><span id="linkHost"></span> · capturada em <span id="linkQuando"></span> (horário de Brasília)</p>
          <div class="abas" role="tablist">
            <button class="aba ativo" type="button" data-lk="captura">Foto da página</button>
            <button class="aba" type="button" data-lk="texto">Texto da página</button>
            <button class="aba" type="button" data-lk="video">Vídeo</button>
            <button class="aba" type="button" data-lk="previa">Pré-minuta da ata</button>
          </div>
          <div id="lkCaptura">
            <div class="note" id="linkAvisoNav" hidden></div>
            <div class="cap-img" id="linkImgBox"><img id="linkImg" alt="Foto da página capturada"></div>
            <div class="cap-legenda" id="linkImgLeg"></div>
          </div>
          <div id="lkTexto" hidden><div class="lk-texto" id="linkTexto"></div></div>
          <div id="lkVideo" class="lk-video" hidden>
            <video id="linkVideoPlayer" controls preload="metadata" hidden></video>
            <div class="lk-vstatus" id="linkVStatus"></div>
            <div class="saida" id="linkTransc" hidden></div>
          </div>
          <iframe class="previa" id="linkPrevia" title="Prévia da pré-minuta" sandbox="" hidden></iframe>
        </div>
        <aside class="rp">
          <div class="baixar">
            <button class="bx bx-minuta" id="linkMinuta">Baixar pré-minuta (Word)</button>
            <button class="bx" id="linkZip">Baixar pacote completo (.zip)</button>
            <div class="bx-linha">
              <button class="bx" id="linkBxImg">Foto</button>
              <button class="bx" id="linkBxTxt">Texto</button>
              <button class="bx" id="linkBxHtml">Código</button>
            </div>
            <label class="op" style="margin-top:4px"><input type="checkbox" id="linkComTexto" checked> Copiar o texto da página para a ata</label>
          </div>
          <div class="note-dados" id="linkAvisoDados" hidden>Para a ata sair com cidade, serventia e tabelião preenchidos, <button type="button" class="link-btn" onclick="abrirDados()">preencha os dados da serventia</button>.</div>
          <div class="lk-sec">
            <h4>Vídeo</h4>
            <div class="lk-vstatus" id="linkVResumo"></div>
            <button class="btn" id="linkVBtn" hidden>Transcrever o vídeo</button>
            <button class="bx" id="linkVArq" type="button">Enviar o arquivo do vídeo</button>
            <input type="file" id="linkVInput" hidden accept="video/*,audio/*,.mp4,.mov,.webm,.m4v,.mp3,.m4a,.ogg,.opus">
            <label class="op"><input type="checkbox" id="linkVTs" checked> Marcar o tempo de cada fala</label>
          </div>
          <div>
            <h4>Integridade (SHA-256)</h4>
            <div id="linkHashes"></div>
          </div>
          <div>
            <h4>Registro do acesso</h4>
            <dl class="lk-reg" id="linkReg"></dl>
          </div>
          <div class="links"><button type="button" class="link-btn" id="linkNova">Capturar outro link</button></div>
        </aside>
      </div>
    </section>

    <!-- ===================== MEUS ARQUIVOS ===================== -->
    <section class="view" id="v-arquivos" hidden>
      <div class="page">
        <div class="cab"><h1>Meus arquivos</h1><p>Transcrições feitas neste aparelho.</p></div>
        <div class="busca"><input type="text" id="buscaArquivos" placeholder="Buscar por referência (CPF, telefone, nome) ou nome do arquivo"></div>
        <div class="tbl">
          <div id="listaArquivos">
            <div class="vazia-lista" id="listaVazia">Nenhum arquivo transcrito ainda.</div>
          </div>
        </div>
        <div class="nota-24h">Por segurança, os arquivos são apagados do servidor em <b>24 horas</b>. Você pode apagar antes no ✕.</div>
      </div>
    </section>

    <footer>
      Os arquivos vão para a transcrição na nuvem e são apagados em 24 horas; o histórico fica só neste aparelho.
      <a href="termos.html" target="_blank">Termos e privacidade (LGPD)</a> ·
      <a id="btnQualificar" target="_blank" rel="noopener">Qualificar requerentes com IA</a>
    </footer>
  </main>
</div>

<!-- ===================== MODAL: PACOTES E PLANOS ===================== -->
<div class="modal-planos" id="modalPlanos" aria-hidden="true">
  <div class="modal-fundo" onclick="fecharPlanos()"></div>
  <div class="modal-caixa" role="dialog" aria-label="Comprar minutos">
    <button class="modal-x" type="button" onclick="fecharPlanos()" aria-label="Fechar">✕</button>
    <div class="co-head"><h2>Comprar minutos</h2></div>
    <div class="co-sub"><span class="co-seguro">Pagamento seguro</span>Sem fidelidade. Os minutos entram assim que o pagamento é confirmado.</div>
    <div class="co-grid">
      <div class="co-pane">
        <div class="co-step"><i>1</i>Escolha o pacote</div>
        <div class="periodo-toggle" id="periodoToggle">
          <button type="button" class="per-op ativo" data-periodo="mensal">Mensal</button>
          <button type="button" class="per-op" data-periodo="anual">Anual <span>−30%</span></button>
        </div>
        <div class="pacotes" id="pacotes">
          <div class="pacote" data-pacote="avulso" data-min="30" data-base="39.90">
            <div class="min">30<small> min</small></div>
            <div class="preco-cheio" style="display:none"></div>
            <div class="preco"></div><div class="preco-min"></div><div class="preco-obs"></div>
            <button onclick="comprar('avulso')">Comprar</button></div>
          <div class="pacote destaque" data-pacote="padrao" data-min="150" data-base="169.90">
            <span class="pkg-badge">Mais escolhido</span>
            <div class="min">150<small> min</small></div>
            <div class="preco-cheio" style="display:none"></div>
            <div class="preco"></div><div class="preco-min"></div><div class="preco-obs"></div>
            <button onclick="comprar('padrao')">Comprar</button></div>
          <div class="pacote" data-pacote="serventia" data-min="500" data-base="499.90">
            <span class="pkg-badge verde">Melhor valor</span>
            <div class="min">500<small> min</small></div>
            <div class="preco-cheio" style="display:none"></div>
            <div class="preco"></div><div class="preco-min"></div><div class="preco-obs"></div>
            <button onclick="comprar('serventia')">Comprar</button></div>
        </div>
        <div class="cupons">
          <input type="text" id="cns" placeholder="CNS do cartório (opcional)">
          <input type="text" id="promo" placeholder="Código da associação (opcional)">
        </div>
        <div id="cupomInfo" class="cupom-info"></div>

        <div class="co-step dois"><i>2</i>Forma de pagamento</div>
        <div class="metodo-toggle" id="metodoToggle">
          <button type="button" class="met-op ativo" data-metodo="pix">Pix, na hora</button>
          <button type="button" class="met-op" data-metodo="boleto">Boleto, até 3 dias úteis</button>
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
        </div>
        <div class="notas-planos">Anual: 30% menos, renova a cada 30 dias por 12 meses. Mensal: minutos válidos por 30 dias. Nota fiscal: contato@serventia.ai.</div>
      </div>

      <div class="co-pane">
        <div class="co-step">Resumo e pagamento</div>
        <div class="resumo-vazio" id="resumoVazio">Escolha um pacote e toque em <b>Comprar</b>. O Pix ou o boleto aparece aqui.</div>
        <div class="pixbox" id="pixbox">
          <div id="pixpendente">
            <div id="pixvalor"></div>
            <div id="viewPix">
              <p style="color:var(--mu);margin-bottom:8px;font-size:13.5px">Abra o app do banco, escolha Pix e leia o código:</p>
              <img id="pixqr" alt="QR Pix">
              <div class="pixcopia"><input type="text" id="pixcola" readonly><button onclick="copiarPix()">Copiar</button></div>
            </div>
            <div id="viewBoleto" style="display:none">
              <p style="color:var(--mu);margin-bottom:10px;font-size:13.5px">Seu boleto foi gerado:</p>
              <a id="boletoLink" class="boleto-abrir" target="_blank" rel="noopener">Abrir / imprimir boleto</a>
              <div class="pixcopia" style="margin-top:10px"><input type="text" id="boletoLinha" readonly placeholder="Linha digitável"><button onclick="copiarBoleto()">Copiar</button></div>
            </div>
            <div id="pixespera"><span class="pixspin"></span> Aguardando o pagamento. A tela atualiza sozinha.</div>
            <button class="pixatualizar" onclick="atualizarSaldo()">Já paguei, atualizar meu saldo</button>
          </div>
          <div id="pixsucesso" style="display:none"></div>
        </div>
        <div class="co-trust"><span>Processado pelo Mercado Pago</span></div>
      </div>
    </div>
  </div>
</div>

<div class="modal-planos" id="modalDados" aria-hidden="true">
  <div class="modal-fundo" data-fechar-dados></div>
  <div class="modal-caixa dados-caixa" role="dialog" aria-modal="true" aria-labelledby="dadosTit">
    <button class="modal-x" type="button" data-fechar-dados aria-label="Fechar">✕</button>
    <h2 id="dadosTit">Dados da serventia</h2>
    <p class="login-sub" style="text-align:left">Preencha uma vez. Eles entram sozinhos em todas as pré-minutas de ata. Ficam só neste aparelho.</p>
    <div class="dados-grid">
      <label class="dados-2">Nome da serventia<input type="text" id="dServentia" placeholder="2º Tabelionato de Notas de Belo Horizonte" maxlength="120"></label>
      <label>Cidade<input type="text" id="dCidade" placeholder="Belo Horizonte" maxlength="60"></label>
      <label>Estado<input type="text" id="dEstado" placeholder="Minas Gerais" maxlength="40"></label>
      <label>Quem assina a ata<input type="text" id="dNome" placeholder="Nome completo" maxlength="100"></label>
      <label>Cargo<input type="text" id="dCargo" placeholder="Tabelião de Notas" maxlength="60" list="cargos"></label>
    </div>
    <datalist id="cargos"><option value="Tabelião de Notas"><option value="Tabeliã de Notas"><option value="Tabelião Substituto"><option value="Tabeliã Substituta"><option value="Escrevente Autorizado"><option value="Escrevente Autorizada"></datalist>
    <p class="nota">A data e os dados do requerente continuam em branco na pré-minuta, para você completar em cada ata.</p>
    <div class="dados-acoes"><button type="button" class="bx" data-fechar-dados>Cancelar</button><button type="button" class="bx bx-minuta" id="dSalvar">Salvar</button></div>
  </div>
</div>

<div class="modal-planos" id="modalTutorial" aria-hidden="true">
  <div class="modal-fundo" data-fechar-tutorial></div>
  <div class="modal-caixa tutorial-caixa" role="dialog" aria-modal="true" aria-labelledby="tutorialTit">
    <button class="modal-x" type="button" data-fechar-tutorial aria-label="Fechar">✕</button>
    <h2 id="tutorialTit">Como transcrever um áudio</h2>
    <p>Em 2 minutos: entrar com o código do e-mail, enviar o áudio, conferir a transcrição e baixar a pré-minuta da ata.</p>
    <video id="tutorialVideo" controls playsinline preload="none" poster="tutorial-capa.jpg">
      <source src="tutorial-transcricao.mp4" type="video/mp4">
      <track kind="subtitles" src="tutorial-transcricao.vtt" srclang="pt-BR" label="Português">
    </video>
  </div>
</div>

<div class="modal-planos" id="modalLogin" aria-hidden="true">
  <div class="modal-fundo" data-fechar-login></div>
  <div class="modal-caixa login-caixa" role="dialog" aria-modal="true" aria-labelledby="loginTit">
    <button class="modal-x" type="button" data-fechar-login aria-label="Fechar">✕</button>
    <div class="login-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></div>
    <h2 id="loginTit">Confirme seu e-mail</h2>
    <p class="login-sub">Para proteger o seu saldo, enviamos um código de 6 números para <b id="loginEmail"></b>. Confira também a caixa de spam.</p>
    <input type="text" id="loginCodigo" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="000000" aria-label="Código de 6 números">
    <div class="login-msg" id="loginErro" role="status"></div>
    <button class="btn" type="button" id="loginOk">Entrar</button>
    <div class="links" style="justify-content:center"><button type="button" class="link-btn" id="loginReenviar">Reenviar código</button><button type="button" class="link-btn" data-fechar-login>Agora não</button></div>
  </div>
</div>

<div class="drop-tudo" id="dropTudo">Solte os arquivos para transcrever</div>

<a class="whats-flut" id="whatsSuporte" target="_blank" rel="noopener" aria-label="Falar com o suporte no WhatsApp">
  <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>
  <span>Suporte</span>
</a>

<script src="jszip.min.js"></script>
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
  // Login por código no e-mail (janela própria, no lugar do prompt do navegador)
  async function enviarCodigo(email){
    try {
      const r = await fetch(SERVENTIA_API + '/api/entrar', { method:'POST',
        headers:{'Content-Type':'application/json'}, body: JSON.stringify({ email }) });
      const d = await r.json().catch(() => ({}));
      return r.ok ? null : (d.error || 'Não consegui enviar o código.');
    } catch(e){ return 'Sem conexão. Confira a internet e toque em Reenviar código.'; }
  }
  let loginAberto = null;
  function fazerLogin(){
    const email = emailEl();
    if (!email){ alert('Informe seu e-mail.'); document.getElementById('email').focus(); return Promise.resolve(false); }
    if (loginAberto) return loginAberto;
    loginAberto = new Promise(resolve => {
      const m = document.getElementById('modalLogin'), inp = document.getElementById('loginCodigo'),
            erro = document.getElementById('loginErro'), ok = document.getElementById('loginOk'),
            reenv = document.getElementById('loginReenviar');
      let fim = false;
      const terminar = v => { if (fim) return; fim = true; m.classList.remove('aberto'); m.setAttribute('aria-hidden', 'true');
        document.removeEventListener('keydown', esc); loginAberto = null; resolve(v); };
      const esc = e => { if (e.key === 'Escape') terminar(false); };
      document.addEventListener('keydown', esc);
      document.getElementById('loginEmail').textContent = email;
      inp.value = ''; erro.className = 'login-msg'; erro.textContent = 'Enviando o código…';
      m.classList.add('aberto'); m.setAttribute('aria-hidden', 'false');
      enviarCodigo(email).then(e => { erro.className = 'login-msg' + (e ? ' err' : ''); erro.textContent = e || ''; inp.focus(); });
      ok.onclick = async () => {
        const codigo = inp.value.replace(/\D/g, '');
        if (codigo.length !== 6){ erro.className = 'login-msg err'; erro.textContent = 'Digite os 6 números do código.'; inp.focus(); return; }
        ok.disabled = true; ok.textContent = 'Conferindo…';
        let r2, d2 = {};
        try {
          r2 = await fetch(SERVENTIA_API + '/api/confirmar', { method:'POST',
            headers:{'Content-Type':'application/json'}, body: JSON.stringify({ email, codigo }) });
          d2 = await r2.json().catch(() => ({}));
        } catch(e){}
        ok.disabled = false; ok.textContent = 'Entrar';
        if (r2 && r2.ok && d2.token){
          try { localStorage.setItem('serventia_sessao', JSON.stringify({ email, token: d2.token })); } catch(e){}
          terminar(true); return;
        }
        erro.className = 'login-msg err';
        erro.textContent = (d2.error || (r2 ? 'Código incorreto.' : 'Sem conexão. Tente de novo.'))
          + (/vencido|tentativas/i.test(d2.error || '') ? ' Toque em Reenviar código.' : '');
        inp.select();
      };
      inp.onkeydown = e => { if (e.key === 'Enter') ok.click(); };
      reenv.onclick = async () => {
        erro.className = 'login-msg'; erro.textContent = 'Enviando um novo código…';
        const e = await enviarCodigo(email);
        erro.className = 'login-msg' + (e ? ' err' : ' ok'); erro.textContent = e || 'Pronto, enviamos um novo código.'; inp.focus();
      };
      m.querySelectorAll('[data-fechar-login]').forEach(b => b.onclick = () => terminar(false));
    });
    return loginAberto;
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
  function baixarPreMinuta(nome, texto, hash, opc){
    baixarBlob(new Blob(['\ufeff', montarPreMinuta(nome, texto, hash, opc)], {type:'application/msword'}),
      'pre-minuta-' + nome.replace(/\.[^.]+$/,'') + '.doc');
  }
  function montarPreMinuta(nome, texto, hash, opc){
    // transcri\u00e7\u00e3o em par\u00e1grafos, com nomes dos locutores e trechos escolhidos (se houver)
    const ta = transAta(texto, opc);
    const trans = ta.html;

    const temHash = hash && hash.length === 64;
    const hashTxt = temHash ? hash
      : '[resumo criptogr\u00e1fico n\u00e3o dispon\u00edvel \u2014 conte\u00fado obtido por link/URL]';

    const P = 'margin:0 0 10pt 0;text-align:justify;text-indent:1.25cm';
    const html =
      '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8">'
      + '<style>'
      + '@page{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}'
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000;background:#fff;padding:12px}'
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

      + (ta.parcial
          ? '<p>Passo, ent\u00e3o, \u00e0 transcri\u00e7\u00e3o do conte\u00fado sonoro, <b>restrita aos trechos indicados pelo(a) requerente</b>, '
            + 'assinalando-se os trechos n\u00e3o reproduzidos:</p>'
          : '<p>Passo, ent\u00e3o, \u00e0 transcri\u00e7\u00e3o integral do conte\u00fado sonoro:</p>')

      + '<div class="trans">' + (trans || '<p>[transcri\u00e7\u00e3o]</p>') + '</div>'

      + (ta.parcial
          ? '<p>Os trechos n\u00e3o reproduzidos foram omitidos a pedido do(a) requerente, que declarou estar ciente de que a '
            + 'reprodu\u00e7\u00e3o parcial pode retirar falas do seu contexto e comprometer o valor probat\u00f3rio desta ata. '
            + 'O arquivo original permanece \u00edntegro, podendo ser conferido pelo resumo criptogr\u00e1fico acima, '
            + 'e a transcri\u00e7\u00e3o integral fica arquivada nesta serventia.</p>' : '')
      + (ta.temNome
          ? '<p>A identifica\u00e7\u00e3o dos locutores por nome foi declarada pelo(a) requerente, sob sua exclusiva '
            + 'responsabilidade, n\u00e3o tendo sido feita por mim nem por meio t\u00e9cnico de reconhecimento de voz.</p>' : '')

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

    return comServentia(html);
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
    const cnt = document.getElementById('contaArquivos'); if (cnt) cnt.textContent = arquivos.length || '';
    if (!lista.length){
      const vazio = document.createElement('div'); vazio.className = 'vazia-lista';
      vazio.textContent = arquivos.length
        ? 'Nenhum arquivo encontrado para essa busca.'
        : 'Nenhum arquivo transcrito ainda. Comece em Transcrever ou em Conversa do WhatsApp.';
      listaArquivos.appendChild(vazio); return;
    }
    lista.forEach(f => listaArquivos.appendChild(criarLinha(f)));
    const rec = document.getElementById('listaRecentes');
    if (rec){
      rec.innerHTML = '';
      arquivos.slice(0, 5).forEach(f => rec.appendChild(criarLinha(f)));
      document.getElementById('recentesBox').hidden = !arquivos.length;
    }
  }
  function criarLinha(f){
    {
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
      const nomesF = (f.ata && f.ata.nomes) || {};
      linha.querySelector('.mini-word').onclick = () => baixarWord(f.nome, textoComNomes(f.texto, nomesF));
      linha.querySelector('.mini-txt').onclick  = () => baixarTxt(f.nome, textoComNomes(f.texto, nomesF));
      linha.querySelector('.mini-minuta').onclick = () =>
        (f.link ? baixarPreMinutaLink(f.link) : f.conversa ? baixarPreMinutaConversa(f.conversa) : f.partes ? baixarPreMinutaMulti(f.partes) : baixarPreMinuta(f.nome, f.texto, f.hash, f.ata));
      const bAudio = linha.querySelector('.mini-audio');
      if (bAudio) bAudio.onclick = () => audioUuids.forEach((u, i) => setTimeout(() => baixarAudioMelhorado(u), i * 500));
      linha.querySelector('.mini-del').onclick  = async () => {
        if (!confirm('Apagar esta transcrição agora? O(s) áudio(s) também será(ão) removido(s) do servidor.')) return;
        const ids = f.orderId ? [f.orderId]
          : (f.partes ? f.partes.map(p => p.orderId).filter(Boolean)
             : f.conversa ? f.conversa.itens.map(x => x.orderId).filter(Boolean)
             : f.link && f.link.video && f.link.video.orderId ? [f.link.video.orderId] : []);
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
      return linha;
    }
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
    ataAtual = { nome: nome, texto: texto, hash: hash, opc: { nomes: {}, sel: [], modo: 'todo' }, reg: null };
    abrirAba('texto');
    document.getElementById('docTitulo').textContent = nome;
    transc.classList.remove('vazio'); transc.innerHTML = linhasHtml(texto, true);
    if (hash){
      transc.innerHTML += '<div class="hash-linha" title="Resumo criptográfico do arquivo lido">'
        + '🔒 SHA-256: <span>' + escapar(hash) + '</span></div>';
    }
    prepararPlayer(arquivoPlayer); ligarLinhas(transc, arquivoPlayer ? audioPlayer : null); arquivoPlayer = null;
    mostrarPrevia(montarPreMinuta(nome, texto, hash, ataAtual.opc));
    bxWord.disabled = false; bxTxt.disabled = false; bxCopiar.disabled = false; bxMinuta.disabled = false;
    const opcAtual = ataAtual.opc;
    bxWord.onclick = () => baixarWord(nome, textoComNomes(texto, opcAtual.nomes));
    bxTxt.onclick  = () => baixarTxt(nome, textoComNomes(texto, opcAtual.nomes));
    bxMinuta.onclick = () => baixarPreMinuta(nome, texto, hash, opcAtual);
    bxCopiar.onclick = () => {
      navigator.clipboard.writeText(textoComNomes(texto, opcAtual.nomes));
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
                       audioUuid: (audioUuid || null), ata: ataAtual.opc });
    ataAtual.reg = arquivos[0];
    pintarPainelAta(true); pintarDados();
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
    ataAtual = null; pintarPainelAta(true);
    document.getElementById('docTitulo').textContent = 'Ata com ' + partes.length + ' áudios';
    const somaMin = partes.reduce((s, p) => s + (p.minutos || 0), 0);

    abrirAba('texto');
    transc.classList.remove('vazio');
    transc.innerHTML = partes.map((p, i) =>
      '<div class="bloco-audio"><div class="bloco-tit">🎧 Áudio ' + (i + 1) + ' — ' + escapar(p.nome)
      + (p.hash && p.hash.length === 64
          ? ' <span class="bloco-hash" title="Resumo SHA-256 do arquivo">🔒 ' + escapar(p.hash.slice(0, 16)) + '…</span>' : '')
      + '</div>'
      + (arquivosPlayerMulti[i] ? '<audio controls preload="metadata"></audio>' : '')
      + linhasHtml(p.texto)
      + (p.audioUuid ? '<div><button type="button" class="bloco-baixar" data-audio="' + escapar(p.audioUuid) + '">🎧 Baixar áudio melhorado</button></div>' : '')
      + '</div>'
    ).join('');
    transc.querySelectorAll('[data-audio]').forEach(b => b.onclick = () => baixarAudioMelhorado(b.dataset.audio));
    prepararPlayer(null); ligarPlayersMulti(); mostrarPrevia(montarPreMinutaMulti(partes));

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
    baixarBlob(new Blob(['\ufeff', montarPreMinutaMulti(partes)], {type:'application/msword'}),
      'pre-minuta-ata-' + partes.length + '-audios.doc');
  }
  function montarPreMinutaMulti(partes){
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
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000;background:#fff;padding:12px}'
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

    return comServentia(html);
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
    const novo = document.getElementById('resultado').hidden;
    abrirAba('texto');
    if (novo) setTimeout(() => document.getElementById('resultado').scrollIntoView({ behavior:'smooth', block:'start' }), 50);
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
    transc.textContent = 'A transcrição aparece aqui.';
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
        arquivoPlayer = arq;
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
    arquivosPlayerMulti = filaAudios.map(a => a.file);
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
    saldoEl.textContent = txt.replace(/^Saldo: -?\d+ min( · )?/, '') || 'minutos disponíveis';
    document.getElementById('saldoMin').innerHTML = escapar(String(min)) + ' <small>min</small>';
  }
  function mostrarPacotes(){ abrirPlanos(); }

  async function buscarSaldo(){
    if (!SERVENTIA_API || !emailEl()) return;
    try{
      const r = await apiFetch('/api/saldo?email=' + encodeURIComponent(emailEl()), {}, false);
      const d = await r.json();
      if (r.status === 401){
        document.getElementById('saldoMin').innerHTML = '— <small>min</small>';
        saldoEl.innerHTML = '<button type="button" class="link-btn" id="btnEntrar">Entrar para ver o saldo</button>';
        document.getElementById('btnEntrar').onclick = () => fazerLogin().then(ok => { if (ok) buscarSaldo(); });
        return;
      }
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
      document.getElementById('resumoVazio').hidden = true;
      pixbox.scrollIntoView({behavior:'smooth', block:'nearest'});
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
    setTimeout(() => { pixbox.style.display = 'none'; document.getElementById('resumoVazio').hidden = false; }, 5000);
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


  // =====================================================================
  //  NOVO LAYOUT: telas, tema, player sincronizado e prévia da pré-minuta
  // =====================================================================

  // ---- Dados da serventia: preenchidos uma vez, entram em todas as pré-minutas ----
  const CAMPOS_DADOS = { serventia:'dServentia', cidade:'dCidade', estado:'dEstado', nome:'dNome', cargo:'dCargo' };
  function lerDados(){ try { return JSON.parse(localStorage.getItem('serventia_dados') || '{}') || {}; } catch(e){ return {}; } }
  function temDados(){ const d = lerDados(); return !!(d.serventia || d.cidade || d.nome); }
  function comServentia(html){
    const d = lerDados(), v = k => (d[k] || '').trim();
    const troca = (txt, k) => { if (v(k)) html = html.split(txt).join(escapar(v(k))); };
    troca('[Cidade]', 'cidade');
    troca('[Estado]', 'estado');
    troca('[Nome da Serventia / Ofício de Notas]', 'serventia');
    troca('[Nome do Tabelião / Substituto]', 'nome');
    troca('[Nome do Tabelião / Escrevente Substituto]', 'nome');
    troca('[Tabelião de Notas / Escrevente Substituto]', 'cargo');
    return html;
  }
  function pintarDados(){
    const d = lerDados();
    document.getElementById('nomeServentiaMenu').textContent = (d.serventia || '').trim() || 'Transcrição para cartórios';
    const av = document.getElementById('avisoDados'); if (av) av.hidden = temDados();
    const al = document.getElementById('linkAvisoDados'); if (al) al.hidden = temDados();
  }
  function abrirDados(){
    const d = lerDados(), m = document.getElementById('modalDados');
    Object.entries(CAMPOS_DADOS).forEach(([k, id]) => document.getElementById(id).value = d[k] || '');
    m.classList.add('aberto'); m.setAttribute('aria-hidden', 'false');
    setTimeout(() => document.getElementById('dServentia').focus(), 50);
  }
  function fecharDados(){ const m = document.getElementById('modalDados'); m.classList.remove('aberto'); m.setAttribute('aria-hidden', 'true'); }
  document.querySelectorAll('[data-fechar-dados]').forEach(b => b.onclick = fecharDados);
  document.getElementById('dSalvar').onclick = () => {
    const d = {}; Object.entries(CAMPOS_DADOS).forEach(([k, id]) => d[k] = document.getElementById(id).value.trim());
    try { localStorage.setItem('serventia_dados', JSON.stringify(d)); } catch(e){}
    fecharDados(); pintarDados();
    if (ataAtual) mostrarPrevia(montarPreMinuta(ataAtual.nome, ataAtual.texto, ataAtual.hash, ataAtual.opc));
    const cp = document.getElementById('convPrevia'); if (cp && !cp.hidden) mostrarPreviaConversa(true);
    if (typeof linkAtualizarPrevia === 'function') linkAtualizarPrevia();
  };
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.getElementById('modalDados').classList.contains('aberto')) fecharDados(); });
  pintarDados();

  // ---- Vídeo tutorial ("Como usar") ----
  function abrirTutorial(){
    const m = document.getElementById('modalTutorial'), v = document.getElementById('tutorialVideo');
    m.classList.add('aberto'); m.setAttribute('aria-hidden', 'false');
    try { v.play().catch(() => {}); } catch(e){}
  }
  function fecharTutorial(){
    const m = document.getElementById('modalTutorial');
    m.classList.remove('aberto'); m.setAttribute('aria-hidden', 'true');
    try { document.getElementById('tutorialVideo').pause(); } catch(e){}
  }
  document.querySelectorAll('[data-fechar-tutorial]').forEach(b => b.onclick = fecharTutorial);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.getElementById('modalTutorial').classList.contains('aberto')) fecharTutorial(); });
  if (/[?&]tutorial\b/.test(location.search)) setTimeout(abrirTutorial, 300);

  // ---- Arrastar arquivos para qualquer lugar da página ----
  (function(){
    const capa = document.getElementById('dropTudo'); let n = 0;
    const tela = () => (location.hash || '#transcrever').replace('#', '');
    const temArq = e => e.dataTransfer && Array.from(e.dataTransfer.types || []).includes('Files');
    const pode = () => tela() === 'transcrever' || tela() === 'conversa' || tela() === 'arquivos';
    document.addEventListener('dragenter', e => { if (!temArq(e) || !pode()) return; n++;
      capa.textContent = tela() === 'conversa' ? 'Solte a conversa do WhatsApp' : 'Solte os arquivos para transcrever'; capa.classList.add('on'); });
    document.addEventListener('dragleave', () => { if (n > 0 && --n === 0) capa.classList.remove('on'); });
    document.addEventListener('dragover', e => { if (temArq(e) && pode()) e.preventDefault(); });
    document.addEventListener('drop', e => {
      n = 0; capa.classList.remove('on');
      if (!temArq(e) || !pode() || e.defaultPrevented) return;
      e.preventDefault();
      if (tela() === 'conversa') importarConversa(e.dataTransfer.files);
      else { if (tela() !== 'transcrever') location.hash = '#transcrever'; adicionarArquivos(e.dataTransfer.files); }
    });
  })();

  // ---- Telas (Transcrever / Conversa do WhatsApp / Meus arquivos) ----
  const TELAS = ['transcrever', 'conversa', 'link', 'arquivos'];
  function mostrarTela(){
    let v = (location.hash || '').replace('#', '');
    if (!TELAS.includes(v)) v = 'transcrever';
    TELAS.forEach(x => { document.getElementById('v-' + x).hidden = (x !== v); });
    document.querySelectorAll('.nv[data-view]').forEach(a => a.classList.toggle('ativo', a.dataset.view === v));
    document.getElementById('crumb').innerHTML = '<b>' + ({ transcrever:'Transcrever', conversa:'Conversa do WhatsApp', link:'Vídeo de rede social ou página', arquivos:'Meus arquivos' })[v] + '</b>';
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', mostrarTela);
  mostrarTela();

  // ---- Tema escuro / claro (fica guardado neste aparelho) ----
  const temaBtn = document.getElementById('temaBtn');
  function pintarTemaBtn(){
    const escuro = document.documentElement.getAttribute('data-tema') === 'escuro';
    temaBtn.querySelector('span').textContent = escuro ? 'Modo claro' : 'Modo escuro';
    document.querySelector('meta[name=theme-color]').setAttribute('content', escuro ? '#1A0D14' : '#5B1A3A');
  }
  function trocarTema(){
    const escuro = document.documentElement.getAttribute('data-tema') !== 'escuro';
    if (escuro) document.documentElement.setAttribute('data-tema', 'escuro');
    else document.documentElement.removeAttribute('data-tema');
    try { localStorage.setItem('serventia_tema', escuro ? 'escuro' : 'claro'); } catch(e){}
    pintarTemaBtn();
  }
  temaBtn.addEventListener('click', trocarTema);
  // No celular, o e-mail e o saldo ficam logo abaixo do topo
  (function(){
    const conta = document.querySelector('.conta'), lugarDesk = conta.parentNode, proximo = conta.nextSibling;
    const mq = matchMedia('(max-width:860px)');
    function mover(){ if (mq.matches) document.getElementById('contaSlotM').appendChild(conta); else lugarDesk.insertBefore(conta, proximo); }
    mq.addEventListener ? mq.addEventListener('change', mover) : mq.addListener(mover); mover();
  })();
  document.getElementById('temaBtnTopo').addEventListener('click', trocarTema);
  pintarTemaBtn();

  // ---- Linhas da transcrição: clicáveis e destacadas enquanto o áudio toca ----
  function segDe(t){ const p = t.split(':').map(Number);
    return p.length === 3 ? p[0] * 3600 + p[1] * 60 + p[2] : p[0] * 60 + p[1]; }
  // Uma fala: [tempo] Locutor N: texto  (tempo e locutor são opcionais)
  const RE_FALA = /^(?:\[(\d{1,3}:\d\d(?::\d\d)?)\]\s*)?(?:(Locutor \d+):\s*)?([\s\S]*)$/;
  const CORES_LOC = ['#833178', '#0e7490', '#b45309', '#4d7c0f', '#be123c', '#4338ca'];
  function corLoc(loc){ const n = +String(loc).replace(/\D/g, '') || 1; return CORES_LOC[(n - 1) % CORES_LOC.length]; }
  function falasDe(texto){ return (texto || '').split('\n').filter(l => l.trim()).map(l => l.match(RE_FALA)); }
  function nomeLoc(loc){
    const n = ataAtual && ataAtual.opc.nomes[loc];
    return (n && n.trim()) ? n.trim() : loc;
  }
  function linhasHtml(texto, comMarcas){
    return falasDe(texto).map((m, i) => {
      const t = m[1], loc = m[2];
      return '<div class="tl-linha"' + (t ? ' data-t="' + segDe(t) + '"' : '') + ' data-i="' + i + '">'
        + (loc ? '<span class="av" style="background:' + corLoc(loc) + '">L' + escapar(loc.replace(/\D/g, '')) + '</span>'
               : '<span class="av vazio"></span>')
        + '<div><div class="h">'
        + (loc ? '<b class="nm" data-loc="' + escapar(loc) + '">' + escapar(nomeLoc(loc)) + '</b>' : '')
        + (t ? '<time>' + t + '</time>' : '')
        + (comMarcas ? '<button type="button" class="mk" data-mk="' + i + '" aria-pressed="false">Marcar para a ata</button>' : '')
        + '</div><p>' + escapar(m[3]) + '</p></div></div>';
    }).join('');
  }
  // Troca "Locutor N:" pelo nome dado (para Word, TXT e copiar)
  function textoComNomes(texto, nomes){
    nomes = nomes || {};
    return (texto || '').split('\n').map(l => l.replace(/^((?:\[[\d:]+\]\s*)?)(Locutor \d+):/, (s, a, loc) =>
      (nomes[loc] && nomes[loc].trim()) ? a + nomes[loc].trim() + ':' : s)).join('\n');
  }
  // Transcrição para a ata: nomes declarados e (se escolhido) só os trechos marcados
  function transAta(texto, opc){
    opc = opc || {};
    const nomes = opc.nomes || {}, sel = new Set(opc.sel || []);
    const falas = falasDe(texto);
    const parcial = opc.modo === 'trechos' && sel.size > 0;
    const vistos = new Set();
    const linha = m => {
      let quem = '';
      if (m[2]){
        const nm = (nomes[m[2]] || '').trim();
        if (nm && !vistos.has(m[2])){ vistos.add(m[2]); quem = m[2] + ' (identificado pelo(a) requerente como ' + nm + ')'; }
        else quem = nm || m[2];
      }
      return '<p style="margin:4px 0">' + (m[1] ? '<b>[' + m[1] + ']</b> ' : '') + (quem ? escapar(quem) + ': ' : '') + escapar(m[3]) + '</p>';
    };
    const omit = (a, b) => {
      const ta = falas[a][1], tb = b == null ? null : falas[b][1];
      const qtd = (b == null ? falas.length : b + 1) - a;
      let onde;
      if (ta && b == null) onde = 'a partir de ' + ta + ' até o final';
      else if (ta && a === b) onde = 'em ' + ta;
      else if (ta && tb) onde = 'de ' + ta + ' a ' + tb;
      else onde = '(' + qtd + (qtd === 1 ? ' fala' : ' falas') + ')';
      return '<p style="margin:4px 0;font-style:italic">(…) trecho não reproduzido, ' + onde + ' (…)</p>';
    };
    let html = '', pulo = null;
    falas.forEach((m, i) => {
      if (!parcial || sel.has(i)){ if (pulo !== null){ html += omit(pulo, i - 1); pulo = null; } html += linha(m); }
      else if (pulo === null) pulo = i;
    });
    if (pulo !== null) html += omit(pulo, null);
    return { html: html, parcial: parcial, temNome: Object.values(nomes).some(v => v && v.trim()) };
  }

  // ---- Painel: dar nome aos locutores e escolher o que vai para a ata ----
  let ataAtual = null;
  const painelAta = document.getElementById('painelAta');
  function pintarPainelAta(refazer){
    if (!ataAtual){ painelAta.hidden = true; return; }
    painelAta.hidden = false;
    const o = ataAtual.opc;
    if (refazer){
      const falas = falasDe(ataAtual.texto), tam = {};
      let total = 0;
      falas.forEach(m => { if (m[2]){ tam[m[2]] = (tam[m[2]] || 0) + m[3].length; total += m[3].length; } });
      const locs = Object.keys(tam).sort((a, b) => (+a.replace(/\D/g, '')) - (+b.replace(/\D/g, '')));
      document.getElementById('painelLocutores').innerHTML = locs.length
        ? '<h4>Locutores</h4><div class="spk">' + locs.map(l =>
            '<label><span class="av" style="background:' + corLoc(l) + '">L' + escapar(l.replace(/\D/g, '')) + '</span>'
            + '<input type="text" data-nome="' + escapar(l) + '" value="' + escapar(o.nomes[l] || '') + '" placeholder="' + escapar(l) + ': dar nome" maxlength="80">'
            + '<small>' + Math.round(tam[l] / Math.max(total, 1) * 100) + '%</small></label>').join('') + '</div>'
          + '<div class="note" id="avisoNomes" hidden><b>Atenção:</b> o nome é informação do requerente, não do áudio. Se estiver errado, a ata pode ser contestada e a prova prejudicada. A ata vai dizer que o nome foi <i>declarado pelo requerente</i>.</div>'
          + '<div class="hint" id="dicaNomes">Só dê nome se o requerente confirmar quem fala.</div>'
        : '';
      painelAta.querySelectorAll('[data-nome]').forEach(inp => inp.addEventListener('change', () => {
        o.nomes[inp.dataset.nome] = inp.value.trim(); atualizarAta();
      }));
      painelAta.querySelectorAll('input[name=modoAta]').forEach(r => r.checked = (r.value === o.modo));
    }
    const temNome = Object.values(o.nomes).some(v => v && v.trim());
    const av = document.getElementById('avisoNomes'), di = document.getElementById('dicaNomes');
    if (av){ av.hidden = !temNome; di.hidden = temNome; }
    document.getElementById('nMarcados').textContent = o.sel.length;
    document.getElementById('avisoTrechos').hidden = o.modo !== 'trechos';
  }
  function atualizarAta(){
    if (!ataAtual) return;
    const o = ataAtual.opc, sel = new Set(o.sel);
    transc.querySelectorAll('.nm[data-loc]').forEach(b => b.textContent = nomeLoc(b.dataset.loc));
    transc.querySelectorAll('.tl-linha[data-i]').forEach(el => {
      const on = sel.has(+el.dataset.i), b = el.querySelector('.mk');
      el.classList.toggle('sel', on);
      if (b){ b.classList.toggle('on', on); b.textContent = on ? '✓ Na ata' : 'Marcar para a ata'; b.setAttribute('aria-pressed', on); }
    });
    painelAta.querySelectorAll('input[name=modoAta]').forEach(r => r.checked = (r.value === o.modo));
    pintarPainelAta(false);
    mostrarPrevia(montarPreMinuta(ataAtual.nome, ataAtual.texto, ataAtual.hash, o));
    if (ataAtual.reg){ ataAtual.reg.ata = o; salvarHistorico(); }
  }
  transc.addEventListener('click', e => {
    const b = e.target.closest('.mk'); if (!b || !ataAtual) return;
    e.stopPropagation();
    const o = ataAtual.opc, i = +b.dataset.mk, k = o.sel.indexOf(i);
    if (k >= 0) o.sel.splice(k, 1); else { o.sel.push(i); o.sel.sort((a, c) => a - c); if (o.modo === 'todo' && o.sel.length === 1) o.modo = 'trechos'; }
    if (!o.sel.length) o.modo = 'todo';
    atualizarAta();
  });
  painelAta.querySelectorAll('input[name=modoAta]').forEach(r => r.addEventListener('change', () => {
    if (!ataAtual || !r.checked) return;
    ataAtual.opc.modo = r.value; atualizarAta();
  }));
  const playerBox = document.getElementById('player');
  const audioPlayer = document.getElementById('audioPlayer');
  let playerUrl = null, temPlayer = false;
  function prepararPlayer(file){
    if (playerUrl){ URL.revokeObjectURL(playerUrl); playerUrl = null; }
    temPlayer = !!file;
    if (file){ playerUrl = URL.createObjectURL(file); audioPlayer.src = playerUrl; }
    else audioPlayer.removeAttribute('src');
    playerBox.hidden = !temPlayer;
  }
  function ligarLinhas(container, audio){
    const linhas = Array.from(container.querySelectorAll('.tl-linha[data-t]'));
    if (!audio) return;
    linhas.forEach(el => el.onclick = (ev) => {
      if (ev.target.closest('.mk')) return;
      audio.currentTime = +el.dataset.t; audio.play().catch(() => {});
    });
    audio.ontimeupdate = () => {
      const t = audio.currentTime; let atual = null;
      for (const el of linhas){ if (+el.dataset.t <= t + 0.25) atual = el; else break; }
      linhas.forEach(el => el.classList.toggle('agora', el === atual));
    };
  }
  // Arquivo(s) locais da última transcrição, para o player (ficam só na memória)
  let arquivoPlayer = null, arquivosPlayerMulti = [];
  const urlsMulti = [];
  function ligarPlayersMulti(){
    urlsMulti.splice(0).forEach(u => URL.revokeObjectURL(u));
    transc.querySelectorAll('.bloco-audio').forEach((bloco, i) => {
      const f = arquivosPlayerMulti[i], au = bloco.querySelector('audio');
      if (!f || !au){ if (au) au.remove(); return; }
      const u = URL.createObjectURL(f); urlsMulti.push(u); au.src = u;
      ligarLinhas(bloco, au);
    });
    arquivosPlayerMulti = [];
  }

  document.getElementById('mostrarLink').addEventListener('click', () => {
    const u = document.getElementById('url'); u.hidden = !u.hidden; if (!u.hidden) u.focus();
  });

  // ---- Abas: Transcrição | Prévia da pré-minuta ----
  const abaTexto = document.getElementById('abaTexto');
  const abaPrevia = document.getElementById('abaPrevia');
  const previa = document.getElementById('previa');
  function mostrarPrevia(html){ previa.srcdoc = html; abaPrevia.disabled = false; }
  function abrirAba(qual){
    const p = qual === 'previa';
    document.getElementById('resultado').hidden = false;
    abaTexto.classList.toggle('ativo', !p); abaPrevia.classList.toggle('ativo', p);
    previa.hidden = !p; transc.hidden = p; playerBox.hidden = p || !temPlayer;
  }
  abaTexto.addEventListener('click', () => abrirAba('texto'));
  abaPrevia.addEventListener('click', () => abrirAba('previa'));

  // ---- Tipos de arquivo ----
  const RE_AUD = /\.(opus|ogg|oga|m4a|mp3|aac|amr|wav|weba|flac|wma)$/i;
  const RE_VID = /\.(mp4|3gp|mov|mkv|webm|avi|m4v|mpeg|mpg)$/i;
  const RE_IMG = /\.(jpe?g|png|webp|gif|heic|bmp)$/i;
  function catDe(nome){
    nome = nome || '';
    if (RE_AUD.test(nome) || /^PTT-|-AUDIO-/i.test(nome)) return 'audio';
    if (RE_VID.test(nome)) return 'video';
    if (RE_IMG.test(nome)) return 'imagem';
    return 'outro';
  }
  function tipoPorNome(nome){
    const ext = (String(nome).split('.').pop() || '').toLowerCase();
    return ({ opus:'audio/ogg', ogg:'audio/ogg', oga:'audio/ogg', m4a:'audio/mp4', mp3:'audio/mpeg', aac:'audio/aac',
      amr:'audio/amr', wav:'audio/wav', mp4:'video/mp4', '3gp':'video/3gpp', mov:'video/quicktime', webm:'video/webm',
      mkv:'video/x-matroska', jpg:'image/jpeg', jpeg:'image/jpeg', png:'image/png', webp:'image/webp', gif:'image/gif',
      txt:'text/plain', zip:'application/zip', pdf:'application/pdf' })[ext] || '';
  }

  // =====================================================================
  //  CONVERSA DO WHATSAPP: lê o "Exportar conversa" (Android e iPhone)
  // =====================================================================
  // Android: 28/11/2026 14:02 - João Silva: texto
  // iPhone : [28/11/2026, 14:02:11] João Silva: texto
  const RE_AND = /^(\d{1,2}\/\d{1,2}\/\d{2,4}),? (\d{1,2}:\d{2})(?::\d{2})?\s?(?:[ap]\.?\s?m\.?)?\s[-–]\s([^:]{1,80}?): ([\s\S]*)$/i;
  const RE_IOS = /^\[(\d{1,2}\/\d{1,2}\/\d{2,4}),? (\d{1,2}:\d{2})(?::\d{2})?\s?(?:[ap]\.?\s?m\.?)?\]\s([^:]{1,80}?): ([\s\S]*)$/i;
  const RE_SIS = /^\[?(\d{1,2}\/\d{1,2}\/\d{2,4}),? (\d{1,2}:\d{2})(?::\d{2})?\s?(?:[ap]\.?\s?m\.?)?\]?\s?[-–]?\s?(.*)$/i;
  const RE_OCULTA = /^<?\s*(m[ií]dia oculta|media omitted|arquivo de m[ií]dia oculto|(imagem|[aá]udio|v[ií]deo|figurinha|documento) (omitid[oa]|ocultad[oa])|(image|audio|video|sticker|document) omitted)\s*>?$/i;
  function limpaInv(s){ return String(s || '').replace(/[‎‏‪-‮﻿]/g, ''); }
  function nomeAnexo(t){
    t = limpaInv(t).trim();
    const m = t.match(/^(.+?\.[A-Za-z0-9]{2,5})\s*\((?:arquivo anexado|file attached)\)/i)
           || t.match(/^<\s*(?:anexado|attached|anexo):\s*(.+?)\s*>/i);
    return m ? m[1].trim() : null;
  }
  function lerConversaTxt(txt){
    const itens = []; let ultimo = null, dia = null;
    for (const bruta of txt.split(/\r?\n/)){
      const l = limpaInv(bruta);
      const m = l.match(RE_AND) || l.match(RE_IOS);
      if (m){
        const data = m[1], hora = m[2], autor = m[3].trim(), corpo = m[4];
        if (data !== dia){ dia = data; itens.push({ tipo:'dia', data }); }
        const anexo = nomeAnexo(corpo);
        if (anexo) ultimo = { tipo:'midia', data, hora, autor, arquivo: anexo, cat: catDe(anexo), legenda:'' };
        else if (RE_OCULTA.test(corpo.trim())) ultimo = { tipo:'oculta', data, hora, autor };
        else ultimo = { tipo:'texto', data, hora, autor, texto: corpo };
        itens.push(ultimo); continue;
      }
      const s = l.match(RE_SIS);
      if (s && /^\[?\d/.test(l)){
        if (s[1] !== dia){ dia = s[1]; itens.push({ tipo:'dia', data: s[1] }); }
        if (s[3].trim()) itens.push({ tipo:'sistema', texto: s[3].trim() });
        ultimo = null; continue;
      }
      if (ultimo && l.trim()){
        if (ultimo.tipo === 'texto') ultimo.texto += '\n' + l;
        else if (ultimo.tipo === 'midia') ultimo.legenda += (ultimo.legenda ? '\n' : '') + l;
      }
    }
    return itens;
  }
  function nomeDaConversa(arq){
    return String(arq || '').replace(/\.(zip|txt)$/i, '')
      .replace(/^(conversa do whatsapp com|conversa com|whatsapp chat with|whatsapp chat -|whatsapp chat)\s*/i, '')
      .replace(/^_?chat$/i, '').trim();
  }

  const conv = { id: 0, itens: [], nome: '', pacoteNome: '', pacoteHash: '', participantes: [], datas: [] };
  const convMidias = new Map();   // nome do arquivo (minúsculo) -> File (só na memória deste aparelho)
  const urlsMidia = new Map();
  function urlDe(f){ if (!urlsMidia.has(f)) urlsMidia.set(f, URL.createObjectURL(f)); return urlsMidia.get(f); }
  const fileDe = x => convMidias.get(String(x.arquivo || '').toLowerCase());
  const convBtn = document.getElementById('convBtn');
  const convArea = document.getElementById('convArea');
  const convEntrada = document.getElementById('convEntrada');

  async function importarConversa(lista){
    const files = Array.from(lista || []);
    if (!files.length) return;
    if (location.hash !== '#conversa') location.hash = '#conversa';
    const lendo = document.getElementById('convLendo'); lendo.hidden = false;
    try {
      const soltos = []; let pacote = null;
      for (const f of files){
        if (/\.zip$/i.test(f.name) || /zip/i.test(f.type)){
          if (!window.JSZip) throw new Error('O leitor de arquivos .zip não carregou. Confira a internet e tente de novo.');
          pacote = pacote || f;
          const z = await JSZip.loadAsync(f);
          for (const nome of Object.keys(z.files)){
            const e = z.files[nome];
            if (e.dir || /(^|\/)(__MACOSX|\.)/.test(nome)) continue;
            const blob = await e.async('blob');
            const base = nome.split('/').pop();
            soltos.push(new File([blob], base, { type: tipoPorNome(base) }));
          }
        } else soltos.push(f);
      }
      const txts = soltos.filter(f => /\.txt$/i.test(f.name) || f.type === 'text/plain');
      const chat = txts.find(f => /(^_?chat\.txt$)|whatsapp|conversa/i.test(f.name)) || txts[0];
      if (!chat){
        const midia = soltos.filter(f => ['audio','video'].includes(catDe(f.name)) || /^(audio|video)\//.test(f.type));
        if (midia.length){
          adicionarArquivos(midia); location.hash = '#transcrever';
          alert('Recebi ' + midia.length + ' arquivo(s) de áudio ou vídeo. Eles já estão na lista para transcrever.');
          return;
        }
        throw new Error('Não encontrei o texto da conversa. No WhatsApp, use “Exportar conversa” e envie o arquivo inteiro.');
      }
      const itens = lerConversaTxt(await chat.text());
      if (!itens.some(x => x.tipo === 'texto' || x.tipo === 'midia' || x.tipo === 'oculta'))
        throw new Error('Não reconheci mensagens neste arquivo. Ele veio do “Exportar conversa” do WhatsApp?');

      novaConversa(false);
      soltos.forEach(f => { if (f !== chat) convMidias.set(f.name.toLowerCase(), f); });
      itens.forEach(x => { if (x.tipo === 'midia') x.status = convMidias.has(x.arquivo.toLowerCase()) ? 'pendente' : 'ausente'; });
      conv.id = Date.now();
      conv.itens = itens;
      conv.participantes = [...new Set(itens.filter(x => x.autor).map(x => x.autor))];
      conv.datas = itens.filter(x => x.tipo === 'dia').map(x => x.data);
      conv.nome = nomeDaConversa(pacote ? pacote.name : chat.name) || conv.participantes.join(' e ');
      conv.pacoteNome = (pacote || chat).name;
      conv.pacoteHash = await hashArquivo(pacote || chat);
      renderConversa();
      const id = conv.id;
      estimarDuracoes(id);
      for (const x of conv.itens){            // hash de cada mídia, em segundo plano
        if (conv.id !== id) return;
        if (x.tipo === 'midia' && fileDe(x) && !x.hash) x.hash = await hashArquivo(fileDe(x));
      }
    } catch(e){
      alert(e.message || 'Não consegui ler esta conversa.');
    } finally { lendo.hidden = true; }
  }

  const ROT = { audio:'áudio', video:'vídeo', imagem:'foto', outro:'arquivo' };
  function renderConversa(){
    convEntrada.hidden = true; convArea.hidden = false;
    const d = conv.datas, per = d.length ? (d[0] === d[d.length - 1] ? d[0] : d[0] + ' a ' + d[d.length - 1]) : '';
    document.getElementById('convTitulo').textContent = 'Conversa com ' + conv.nome + (per ? ' · ' + per : '');
    const dois = conv.participantes.length === 2;
    document.getElementById('convTl').innerHTML = conv.itens.map((x, i) => {
      if (x.tipo === 'dia') return '<div class="dia">' + escapar(x.data) + '</div>';
      if (x.tipo === 'sistema') return '<span class="sis">' + escapar(x.texto) + '</span>';
      const pi = Math.max(0, conv.participantes.indexOf(x.autor));
      let corpo = '';
      if (x.tipo === 'texto') corpo = '<div class="txt">' + escapar(x.texto) + '</div>';
      else if (x.tipo === 'oculta') corpo = '<div class="midia-st aviso">Mídia não incluída na exportação</div>';
      else {
        const f = fileDe(x);
        let m = '';
        if (f && x.cat === 'audio') m += '<audio controls preload="none" src="' + urlDe(f) + '"></audio>';
        else if (f && x.cat === 'video') m += '<video controls preload="metadata" src="' + urlDe(f) + '"></video>';
        else if (f && x.cat === 'imagem') m += '<img loading="lazy" alt="" src="' + urlDe(f) + '">';
        m += '<div class="pe"><div class="midia-st" id="mst' + i + '"></div><q id="mtx' + i + '" hidden></q></div>';
        corpo = '<div class="anexo">' + m + '</div>';
        if (x.legenda) corpo += '<div class="txt">' + escapar(x.legenda) + '</div>';
      }
      const ini = String(x.autor || '?').replace(/[^\p{L}\p{N} ]/gu, '').trim().split(/\s+/).slice(0, 2).map(s => s[0] || '').join('').toUpperCase() || '?';
      return '<div class="msg"><span class="av" style="background:' + CORES_LOC[pi % CORES_LOC.length] + '">' + escapar(ini) + '</span><div>'
        + '<div class="h"><b>' + escapar(x.autor) + '</b><time>' + escapar(x.hora)
        + (x.tipo === 'midia' ? ' · ' + ROT[x.cat] : '') + '</time></div>' + corpo + '</div></div>';
    }).join('');
    conv.itens.forEach((x, i) => { if (x.tipo === 'midia') pintarStatus(i); });

    const conta = c => conv.itens.filter(x => x.tipo === 'midia' && x.cat === c).length;
    document.getElementById('cMsgs').textContent = conv.itens.filter(x => x.tipo === 'texto').length;
    document.getElementById('cAud').textContent = conta('audio');
    document.getElementById('cVid').textContent = conta('video');
    document.getElementById('cImg').textContent = conta('imagem');

    const alertas = [];
    const ocultas = conv.itens.filter(x => x.tipo === 'oculta').length;
    const ausentes = conv.itens.filter(x => x.status === 'ausente').length;
    if (ocultas) alertas.push('Esta conversa foi exportada <b>sem mídia</b> (' + ocultas + ' mídia(s) ficaram de fora). Para transcrever os áudios, exporte de novo escolhendo <b>Incluir mídia</b>.');
    if (ausentes) alertas.push(ausentes + ' arquivo(s) citados na conversa não vieram junto. Se você escolheu o .txt sozinho, escolha também os áudios, ou envie o .zip inteiro.');
    document.getElementById('convAlertas').innerHTML = alertas.map(a => '<div class="alerta">' + a + '</div>').join('');

    const h = document.getElementById('convHash');
    h.hidden = !conv.pacoteHash;
    h.innerHTML = 'Arquivo: ' + escapar(conv.pacoteNome) + '<br>SHA-256: <span>' + escapar(conv.pacoteHash) + '</span>';
    document.getElementById('convPrevia').hidden = true; document.getElementById('convTl').hidden = false;
    document.getElementById('convPrevBtn').textContent = 'Ver prévia';
    atualizarBotaoConv();
  }
  function pintarStatus(i){
    const x = conv.itens[i], el = document.getElementById('mst' + i);
    if (!el) return;
    const nome = escapar(x.arquivo), transcrevivel = x.cat === 'audio' || x.cat === 'video';
    const st = {
      pendente: ['', transcrevivel ? nome + ' · aguardando transcrição' : nome],
      ausente: ['aviso', nome + ' · não veio na exportação'],
      fazendo: ['', '<span class="spin"></span> Transcrevendo…'],
      ok: ['ok', '✓ Transcrito' + (x.minutos ? ' · ' + x.minutos + ' min' : '')],
      erro: ['erro', 'Não deu certo: ' + escapar(x.erro || '') + '. Toque em Transcrever para tentar de novo.'],
    }[x.status] || ['', nome];
    el.className = 'midia-st ' + st[0]; el.innerHTML = st[1];
    const q = document.getElementById('mtx' + i);
    if (q){ q.hidden = !x.transcricao; q.textContent = x.transcricao || ''; }
  }
  const ehTranscrevivel = x => x.tipo === 'midia' && (x.cat === 'audio' || x.cat === 'video')
    && (x.status === 'pendente' || x.status === 'erro') && fileDe(x);
  function atualizarBotaoConv(){
    const n = conv.itens.filter(ehTranscrevivel).length;
    const feitos = conv.itens.filter(x => x.status === 'ok').length;
    convBtn.disabled = !n;
    if (!n && feitos) document.getElementById('convEstimativa').textContent = '';
    convBtn.textContent = n ? 'Transcrever ' + n + (n === 1 ? ' áudio ou vídeo' : ' áudios e vídeos')
      : (feitos ? '✓ Todos os áudios e vídeos transcritos' : 'Nenhum áudio ou vídeo para transcrever');
  }

  function duracaoDe(f){
    return new Promise(res => {
      const a = document.createElement('audio'); let feito = false;
      const fim = v => { if (!feito){ feito = true; res(v); } };
      a.preload = 'metadata';
      a.onloadedmetadata = () => fim(isFinite(a.duration) ? a.duration : null);
      a.onerror = () => fim(null);
      setTimeout(() => fim(null), 5000);
      a.src = urlDe(f);
    });
  }
  async function estimarDuracoes(id){
    const el = document.getElementById('convEstimativa');
    const its = conv.itens.filter(x => x.tipo === 'midia' && (x.cat === 'audio' || x.cat === 'video') && fileDe(x));
    if (!its.length){ el.textContent = ''; return; }
    el.textContent = 'Calculando a duração dos áudios…';
    let total = 0, min = 0;
    for (const x of its){
      const d = await duracaoDe(fileDe(x));
      if (conv.id !== id) return;
      if (d == null) min += 1; else { total += d; min += Math.max(1, Math.ceil(d / 60)); }
    }
    const mm = Math.floor(total / 60), ss = Math.round(total % 60);
    el.innerHTML = its.length + ' arquivo(s) com cerca de <b>' + mm + ' min ' + String(ss).padStart(2, '0') + ' s</b> no total. '
      + 'Deve usar perto de <b>' + min + ' min</b> do saldo (cada arquivo conta no mínimo 1 minuto; com “Melhorar”, o dobro).';
  }

  convBtn.addEventListener('click', async () => {
    const fila = conv.itens.map((x, i) => [x, i]).filter(([x]) => ehTranscrevivel(x));
    if (!fila.length) return;
    if (SERVENTIA_API && !emailEl()){
      alert('Digite seu e-mail no menu (ele identifica o seu saldo) e toque de novo em Transcrever.');
      document.getElementById('email').focus(); return;
    }
    const id = conv.id;
    const ts = document.getElementById('convTs').checked;
    const mel = document.getElementById('convMelhorar').checked;
    let semSaldo = false, saldoFinal = null;
    convBtn.disabled = true;
    for (let k = 0; k < fila.length; k++){
      if (conv.id !== id) return;
      const [x, i] = fila[k];
      convBtn.textContent = 'Transcrevendo ' + (k + 1) + ' de ' + fila.length + '…';
      x.status = 'fazendo'; pintarStatus(i);
      const st = document.getElementById('mst' + i);
      if (st) st.scrollIntoView({ block:'nearest', behavior:'smooth' });
      try {
        const f = fileDe(x);
        if (!x.hash) x.hash = await hashArquivo(f);
        if (!SERVENTIA_API){
          await new Promise(r => setTimeout(r, 700));
          x.transcricao = '(exemplo) Transcrição do arquivo ' + x.arquivo; x.minutos = 1; x.status = 'ok';
        } else {
          const fd = new FormData();
          fd.append('email', emailEl()); fd.append('arquivo', f);
          fd.append('timestamps', ts); fd.append('melhorar', mel);
          const r = await apiFetch('/api/transcrever', { method:'POST', body: fd });
          const d = await r.json().catch(() => ({}));
          if (r.status === 402){ x.status = 'pendente'; pintarStatus(i); semSaldo = true; break; }
          if (!r.ok || d.error) throw new Error(d.error || ('erro ' + r.status));
          x.transcricao = (d.transcricao || '').trim() || '(sem fala identificada)';
          x.minutos = d.minutos_usados; x.orderId = d.order_id; x.audioUuid = d.audio_melhorado_uuid || null;
          x.status = 'ok';
          if (typeof d.saldo === 'number') saldoFinal = d.saldo;
        }
      } catch(e){ x.status = 'erro'; x.erro = e.message; }
      pintarStatus(i);
    }
    if (saldoFinal != null) pintarSaldo(saldoFinal);
    atualizarBotaoConv();
    salvarConversaNoHistorico();
    if (!document.getElementById('convPrevia').hidden) mostrarPreviaConversa(true);
    if (semSaldo){
      alert('Seu saldo de minutos acabou. As transcrições feitas até aqui estão guardadas. Compre mais minutos e toque em Transcrever para continuar de onde parou.');
      mostrarPacotes();
    }
  });

  function convDados(){
    return { id: conv.id, nome: conv.nome, pacoteNome: conv.pacoteNome, pacoteHash: conv.pacoteHash,
      participantes: conv.participantes, datas: conv.datas,
      itens: conv.itens.map(x => Object.assign({}, x, x.status === 'fazendo' ? { status:'pendente' } : {})) };
  }
  function salvarConversaNoHistorico(){
    const c = convDados();
    const feitos = c.itens.filter(x => x.status === 'ok');
    if (!feitos.length) return;
    const reg = { nome: 'Conversa — ' + c.nome, data: hoje(), texto: textoConversa(c),
      minutos: feitos.reduce((s, x) => s + (x.minutos || 0), 0), orderId: null,
      referencia: document.getElementById('convRef').value.trim(), hash: c.pacoteHash, conversa: c, idConv: c.id };
    const idx = arquivos.findIndex(a => a.idConv === c.id);
    if (idx >= 0) arquivos.splice(idx, 1);
    arquivos.unshift(reg);
    salvarHistorico(); renderLista();
  }

  function linhaConversa(x){
    const cab = '[' + x.data + ' ' + x.hora + '] ' + x.autor + ': ';
    if (x.tipo === 'texto') return cab + x.texto;
    if (x.tipo === 'oculta') return cab + '[mídia não incluída na exportação]';
    let s = cab + '[' + ROT[x.cat].toUpperCase() + ': ' + x.arquivo + ']';
    if (x.legenda) s += ' ' + x.legenda;
    if (x.transcricao) s += '\n    Transcrição: ' + x.transcricao.replace(/\n/g, '\n    ');
    else if (x.cat === 'audio' || x.cat === 'video') s += x.status === 'ausente' ? ' (arquivo não veio na exportação)' : ' (não transcrito)';
    return s;
  }
  function textoConversa(c){
    return 'Conversa do WhatsApp: ' + c.nome + '\nArquivo: ' + c.pacoteNome + '\nSHA-256: ' + c.pacoteHash + '\n\n'
      + c.itens.filter(x => x.tipo !== 'dia').map(x => x.tipo === 'sistema' ? '(' + x.texto + ')' : linhaConversa(x)).join('\n');
  }

  // ---- Pré-minuta da Ata Notarial de conversa do WhatsApp ----
  function montarPreMinutaConversa(c){ return comServentia(montarPreMinutaConversaBase(c)); }
  function montarPreMinutaConversaBase(c){
    const d = c.datas || [];
    const per = !d.length ? '' : (d[0] === d[d.length - 1] ? 'no dia ' + d[0] : 'no período de ' + d[0] + ' a ' + d[d.length - 1]);
    const partes = (c.participantes || []).map(p => '<b>' + escapar(p) + '</b>').join(', ');
    const conta = f => c.itens.filter(f).length;
    const nTxt = conta(x => x.tipo === 'texto'), nAud = conta(x => x.cat === 'audio'),
          nVid = conta(x => x.cat === 'video'), nImg = conta(x => x.cat === 'imagem');
    const hashes = c.itens.filter(x => x.tipo === 'midia' && x.hash)
      .map(x => '<tr><td>' + escapar(x.arquivo) + '</td><td>' + escapar(x.hash) + '</td></tr>').join('');
    const corpo = c.itens.map(x => {
      if (x.tipo === 'dia') return '<p class="dia">' + escapar(x.data) + '</p>';
      if (x.tipo === 'sistema') return '';
      const cab = '<b>[' + escapar(x.hora) + '] ' + escapar(x.autor) + ':</b> ';
      if (x.tipo === 'texto') return '<p>' + cab + escapar(x.texto).replace(/\n/g, '<br>') + '</p>';
      if (x.tipo === 'oculta') return '<p>' + cab + '<i>[mídia não incluída na exportação]</i></p>';
      const rot = { audio:'mensagem de áudio', video:'vídeo', imagem:'imagem', outro:'arquivo' }[x.cat];
      let s = '<p>' + cab + '<i>' + rot + ' (arquivo ' + escapar(x.arquivo) + ')</i>';
      if (x.legenda) s += ', com a legenda: “' + escapar(x.legenda).replace(/\n/g, '<br>') + '”';
      if (x.cat === 'audio' || x.cat === 'video'){
        if (x.transcricao) s += ', cujo conteúdo sonoro é o seguinte: “' + escapar(x.transcricao).replace(/\n/g, '<br>') + '”';
        else s += x.status === 'ausente' ? ' <i>[arquivo não incluído na exportação]</i>' : ' <i>[transcrição pendente]</i>';
      } else if (x.cat === 'imagem') s += ', que assim descrevo: [descrever a imagem]';
      return s + '</p>';
    }).join('');

    return '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><style>'
      + '@page{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}'
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000;background:#fff;padding:12px}'
      + 'h1{font-size:12pt;text-align:center;font-weight:bold;margin:0 0 14pt 0}'
      + 'p{margin:0 0 10pt 0;text-align:justify;text-indent:1.25cm}'
      + '.c{text-align:center;text-indent:0;font-weight:bold;margin:14pt 0}'
      + '.trans{border:1px solid #999;padding:10pt 12pt;margin:0 0 12pt 0}'
      + '.trans p{text-indent:0;text-align:left;margin:0 0 6pt 0}'
      + '.trans p.dia{text-align:center;font-weight:bold;margin:8pt 0 4pt 0}'
      + '.hashbox{border:1px solid #999;padding:8pt 12pt;margin:0 0 12pt 0;font-family:"Courier New",monospace;font-size:10.5pt;word-break:break-all}'
      + 'table.h{border-collapse:collapse;width:100%;margin:0 0 12pt 0;font-family:"Courier New",monospace;font-size:9.5pt}'
      + 'table.h td{border:1px solid #999;padding:3pt 5pt;word-break:break-all;vertical-align:top}'
      + '.assin{text-align:center;text-indent:0;margin-top:36pt}'
      + '</style></head><body>'
      + '<h1>ATA NOTARIAL</h1>'
      + '<p>SAIBAM quantos esta ata notarial virem que, aos [____] dias do mês de [__________] do ano de [______] '
      + '([_____________]), nesta cidade de [Cidade], Estado de [Estado], no [Nome da Serventia / Ofício de Notas], '
      + 'perante mim, [Nome do Tabelião / Substituto], [Tabelião de Notas / Escrevente Substituto], compareceu como '
      + 'REQUERENTE: [nome completo], [nacionalidade], [estado civil], [profissão], portador(a) da Cédula de Identidade '
      + 'nº [________], inscrito(a) no CPF sob o nº [___.___.___-__], residente e domiciliado(a) em [endereço completo]; '
      + 'reconhecido(a) por mim como o(a) próprio(a), do que dou fé.</p>'
      + '<p>E, por ele(a) REQUERENTE, me foi solicitada a lavratura da presente ATA NOTARIAL, para o fim de fazer constar, '
      + 'de forma autêntica, o conteúdo de conversa mantida por meio do aplicativo de mensagens WhatsApp' + (per ? ', ' + per : '')
      + ', da qual constam como participantes ' + partes + ', conforme os nomes exibidos no aplicativo. A conversa me foi '
      + 'exibida no aparelho celular [marca e modelo], vinculado à linha telefônica nº [(__) _____-____], apresentado pelo(a) '
      + 'requerente, e foi exportada [em minha presença] por meio da função “Exportar conversa” do próprio aplicativo, com '
      + 'inclusão das mídias, gerando o arquivo <b>' + escapar(c.pacoteNome) + '</b>, que fica arquivado nesta serventia. '
      + 'Nos termos dos artigos 215 e 217 do Código Civil, do artigo 384 do Código de Processo Civil e do artigo 6º, '
      + 'inciso III, da Lei nº 8.935/1994, passo a reproduzir, com fidelidade, o seu conteúdo.</p>'
      + '<p>Para fins de identificação e de aferição da integridade do conteúdo apresentado, faço constar que sobre o '
      + 'arquivo exportado foi calculado o respectivo resumo criptográfico (função hash SHA-256), a seguir transcrito, o '
      + 'qual permite verificar, a qualquer tempo, se o arquivo examinado é idêntico ao que me foi apresentado:</p>'
      + '<div class="hashbox"><b>Arquivo:</b> ' + escapar(c.pacoteNome) + '<br><b>Hash SHA-256:</b> ' + escapar(c.pacoteHash || '[não calculado]') + '</div>'
      + (hashes ? '<p>Foram igualmente calculados os resumos criptográficos de cada arquivo de mídia contido na exportação:</p>'
        + '<table class="h"><tr><td><b>Arquivo</b></td><td><b>Hash SHA-256</b></td></tr>' + hashes + '</table>' : '')
      + '<p>A conversa contém ' + nTxt + ' mensagem(ns) de texto, ' + nAud + ' mensagem(ns) de áudio, ' + nVid + ' vídeo(s) e '
      + nImg + ' imagem(ns). Passo à sua reprodução, na ordem cronológica em que constam, reproduzindo as mensagens de '
      + 'texto tal como escritas, transcrevendo o conteúdo sonoro das mensagens de áudio e dos vídeos e descrevendo as imagens:</p>'
      + '<div class="trans">' + (corpo || '<p>[conteúdo da conversa]</p>') + '</div>'
      + '<p>NADA MAIS constava da referida conversa. A reprodução acima corresponde fielmente ao conteúdo exibido e '
      + 'exportado, ressalvando-se, quanto às mensagens de áudio e aos vídeos, eventuais trechos inaudíveis ou de difícil '
      + 'compreensão, que, quando existentes, foram assim assinalados.</p>'
      + '<p class="c">ADVERTÊNCIA AO APRESENTANTE</p>'
      + '<p>Fica o(a) apresentante ciente e advertido(a) de que:</p>'
      + '<p>a) a presente ata notarial limita-se a documentar, de forma fiel, o conteúdo da conversa exibida e exportada, '
      + 'não cabendo ao tabelião emitir juízo de valor sobre a veracidade, a licitude ou o mérito das mensagens;</p>'
      + '<p>b) a responsabilidade pela origem, pela obtenção e pela integridade da conversa e do aparelho apresentados é '
      + 'exclusiva do(a) apresentante;</p>'
      + '<p>c) o tabelião não atesta a identidade das pessoas que utilizam as contas, nem a titularidade das linhas '
      + 'telefônicas, constando os participantes conforme os nomes exibidos no aplicativo;</p>'
      + '<p>d) a exportação reflete as mensagens existentes no aparelho no momento em que foi realizada, não abrangendo '
      + 'mensagens apagadas, editadas, de visualização única ou não armazenadas no aparelho;</p>'
      + '<p>e) a transcrição das mensagens de áudio e dos vídeos reproduz o que foi possível compreender do conteúdo '
      + 'sonoro, podendo haver trechos inaudíveis, sobrepostos ou de difícil identificação;</p>'
      + '<p>f) a utilização da conversa deve observar a legislação vigente, notadamente a Lei Geral de Proteção de Dados '
      + '(Lei nº 13.709/2018) e as normas relativas à privacidade e à intimidade;</p>'
      + '<p>g) a presente ata não convalida eventual ilicitude na obtenção da prova, cuja apreciação compete '
      + 'exclusivamente ao Poder Judiciário;</p>'
      + '<p>h) o valor probatório da presente ata será apreciado pelo juízo competente, nos termos da legislação '
      + 'processual em vigor;</p>'
      + '<p>i) esta ata não substitui perícia técnica de autenticidade, quando esta se fizer necessária;</p>'
      + '<p>j) o(a) apresentante declara estar ciente de todas as advertências acima e assume inteira responsabilidade '
      + 'pelas informações e pelo material apresentados.</p>'
      + '<p>Assim o disse, do que dou fé. Lida esta ata ao(à) apresentante, foi por ele(a) achada conforme, aceita e '
      + 'assinada. Eu, [Nome do Tabelião / Substituto], a lavrei, subscrevo e assino em público e raso.</p>'
      + '<p class="c">SELO DE FISCALIZAÇÃO Nº [_______________]</p>'
      + '<p class="assin">_____________________________________________<br>Apresentante / Requerente</p>'
      + '<p class="assin" style="margin-top:24pt">_____________________________________________<br>[Nome do Tabelião / Escrevente Substituto]</p>'
      + '</body></html>';
  }
  function baixarPreMinutaConversa(c){
    const nome = 'pre-minuta-conversa-' + (c.nome || 'whatsapp').replace(/[^\w\- ]+/g, '').trim().replace(/\s+/g, '-') + '.doc';
    baixarBlob(new Blob(['﻿', montarPreMinutaConversa(c)], { type:'application/msword' }), nome);
  }
  function mostrarPreviaConversa(forcar){
    const fr = document.getElementById('convPrevia'), b = document.getElementById('convPrevBtn');
    const tl = document.getElementById('convTl');
    if (!fr.hidden && !forcar){ fr.hidden = true; tl.hidden = false; b.textContent = 'Ver prévia'; return; }
    fr.srcdoc = montarPreMinutaConversa(convDados()); fr.hidden = false; tl.hidden = true; b.textContent = 'Ver conversa';
    if (!forcar) fr.scrollIntoView({ behavior:'smooth', block:'start' });
  }
  function novaConversa(limparTela){
    conv.id = 0; conv.itens = [];
    urlsMidia.forEach(u => URL.revokeObjectURL(u)); urlsMidia.clear(); convMidias.clear();
    if (limparTela !== false){ convArea.hidden = true; convEntrada.hidden = false; document.getElementById('convTl').innerHTML = ''; }
  }
  document.getElementById('convMinuta').onclick = () => baixarPreMinutaConversa(convDados());
  document.getElementById('convPrevBtn').onclick = () => mostrarPreviaConversa(false);
  document.getElementById('convWord').onclick = () => baixarWord('conversa-' + conv.nome, textoConversa(convDados()));
  document.getElementById('convTxt').onclick = () => baixarTxt('conversa-' + conv.nome, textoConversa(convDados()));
  document.getElementById('convNova').onclick = () => novaConversa(true);

  const dropConv = document.getElementById('dropConversa');
  const inputConv = document.getElementById('arqConversa');
  dropConv.addEventListener('click', () => inputConv.click());
  dropConv.addEventListener('dragover', e => { e.preventDefault(); dropConv.classList.add('over'); });
  dropConv.addEventListener('dragleave', () => dropConv.classList.remove('over'));
  dropConv.addEventListener('drop', e => { e.preventDefault(); dropConv.classList.remove('over'); importarConversa(e.dataTransfer.files); });
  inputConv.addEventListener('change', () => { const f = Array.from(inputConv.files); inputConv.value = ''; importarConversa(f); });

  // =====================================================================
  //  PÁGINA OU VÍDEO POR LINK — foto da página, texto, código, hash e ata
  // =====================================================================
  const L = id => document.getElementById(id);
  let lk = null;            // captura aberta
  let lkVideoFile = null;   // arquivo do vídeo (baixado da página ou enviado)
  let lkVideoUrl = null;
  const LK_ARQ = { img:'captura-pagina.jpg', html:'codigo-fonte.html', txt:'texto-da-pagina.txt',
    transc:'transcricao-do-video.txt', reg:'registro-e-hashes.txt', ata:'pre-minuta-ata.doc' };

  function quandoBR(iso){
    try {
      const d = new Date(iso); if (isNaN(d)) return iso || '';
      return d.toLocaleString('pt-BR', { timeZone:'America/Sao_Paulo', day:'2-digit', month:'2-digit', year:'numeric',
        hour:'2-digit', minute:'2-digit', second:'2-digit' }).replace(',', ' às');
    } catch(e){ return iso || ''; }
  }
  function hostDe(u){ try { return new URL(u).hostname.replace(/^www\./, ''); } catch(e){ return u || ''; } }
  function tamanhoTxt(b){ if (!b) return ''; return b >= 1048576 ? (b / 1048576).toFixed(1).replace('.', ',') + ' MB' : Math.max(1, Math.round(b / 1024)) + ' KB'; }
  function b64Blob(b64, tipo){
    const bin = atob(b64), u = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    return new Blob([u], { type: tipo });
  }
  function lkNome(c){
    let dia = String(c.capturado_em || '').slice(0, 10);
    try { dia = new Date(c.capturado_em).toLocaleDateString('sv-SE', { timeZone:'America/Sao_Paulo' }); } catch(e){}
    return (hostDe(c.url_final) + '-' + dia).replace(/[^\w.-]+/g, '-');
  }
  // cópia leve (sem a foto e o código) para guardar no histórico deste aparelho
  function lkLeve(c){
    const x = Object.assign({}, c, { html_base64: '', imagem: c.imagem ? Object.assign({}, c.imagem, { base64: '' }) : null });
    x.video = Object.assign({}, c.video || {});
    x.texto = String(c.texto || '').slice(0, 40000);
    return x;
  }

  // ---- 1) Capturar ----
  async function capturarLinkAgora(){
    const url = L('linkUrl').value.trim();
    if (!/^https?:\/\/[^\s/]+\.[^\s]+/i.test(url)){ alert('Cole o endereço completo da página, começando com https://'); L('linkUrl').focus(); return; }
    if (!emailEl()){ alert('Digite seu e-mail no menu (ele identifica o seu saldo) e toque de novo em Capturar página.'); L('email').focus(); return; }
    const b = L('linkBtn'); b.disabled = true;
    const msgs = ['Abrindo a página…', 'Esperando a página carregar…', 'Tirando a foto da página inteira…', 'Calculando o hash…'];
    let k = 0; b.textContent = msgs[0];
    const t = setInterval(() => { k = Math.min(k + 1, msgs.length - 1); b.textContent = msgs[k]; }, 5000);
    try {
      const r = await apiFetch('/api/capturar-link', { method:'POST', headers:{ 'Content-Type':'application/json' },
        body: JSON.stringify({ email: emailEl(), url }) });
      const d = await r.json().catch(() => ({}));
      if (r.status === 402){ alert(d.error || 'Sem saldo de minutos.'); mostrarPacotes(); return; }
      if (!r.ok || d.error) throw new Error(d.error || ('erro ' + r.status));
      if (typeof d.saldo === 'number') pintarSaldo(d.saldo);
      linkAbrir(d);
    } catch(e){ alert('Não foi possível capturar a página.\n\n' + e.message); }
    finally { clearInterval(t); b.disabled = false; b.textContent = 'Capturar página'; }
  }

  function linkAbrir(d){
    lk = d; lk.id = Date.now(); lk.referencia = L('linkRef').value.trim(); lk.video = lk.video || {};
    lk.comTexto = L('linkComTexto').checked;
    if (lkVideoUrl){ URL.revokeObjectURL(lkVideoUrl); lkVideoUrl = null; }
    lkVideoFile = null;
    L('linkEntrada').hidden = true; L('linkArea').hidden = false;
    L('linkTitulo').textContent = d.titulo || hostDe(d.url_final);
    L('linkHost').textContent = hostDe(d.url_final) + (d.plataforma ? ' (' + d.plataforma + ')' : '');
    L('linkQuando').textContent = quandoBR(d.capturado_em);

    const img = L('linkImg');
    if (d.imagem && d.imagem.base64){
      img.src = 'data:' + (d.imagem.tipo || 'image/jpeg') + ';base64,' + d.imagem.base64; L('linkImgBox').hidden = false;
      L('linkImgLeg').textContent = 'Página inteira, ' + d.imagem.largura + ' × ' + d.imagem.altura + ' pixels'
        + (d.imagem.cortada ? '. A página é muito longa: a foto vai até ' + d.imagem.altura + ' pixels de altura.' : '.');
    } else { img.removeAttribute('src'); L('linkImgBox').hidden = true; L('linkImgLeg').textContent = ''; }

    const avisos = [];
    if (!d.imagem) avisos.push('<b>Sem foto da página.</b> O navegador de captura não respondeu' + (d.aviso_navegador ? ' (' + escapar(d.aviso_navegador) + ')' : '') + '. O código e o texto da página foram guardados.');
    if (d.status_http && d.status_http >= 400) avisos.push('<b>O site respondeu com erro (HTTP ' + d.status_http + ').</b> Confira na foto se a página apareceu de verdade.');
    if (/\b(log ?in|entrar|fa[çc]a login|sign in|cadastre-se)\b/i.test(d.titulo || '') || (/\b(log ?in|entrar|sign in)\b/i.test((d.texto || '').slice(0, 400)) && (d.texto || '').length < 1500))
      avisos.push('<b>A página parece pedir login.</b> Conteúdo fechado não aparece para o sistema. Use a ata de prints ou grave a tela no aparelho do requerente.');
    L('linkAvisoNav').innerHTML = avisos.join('<br>'); L('linkAvisoNav').hidden = !avisos.length;

    L('linkTexto').textContent = d.texto || '(a página não tem texto visível)';
    pintarRegistroLink(); pintarHashesLink(); pintarVideoLink(); pintarDados();
    abrirAbaLink('captura');
    salvarLinkNoHistorico();
    window.scrollTo(0, 0);
  }

  function pintarRegistroLink(){
    const c = lk, cab = c.cabecalhos || {}, linhas = [];
    const add = (k, v) => { if (v) linhas.push('<dt>' + k + '</dt><dd>' + escapar(String(v)) + '</dd>'); };
    add('Link informado', c.url_informada);
    if (c.url_final && c.url_final !== c.url_informada) add('Endereço final', c.url_final);
    add('Data e hora', quandoBR(c.capturado_em) + ' (relógio do servidor)');
    add('Resposta', c.status_http ? 'HTTP ' + c.status_http : '');
    add('Data do site', cab.date ? quandoBR(cab.date) : '');
    add('Publicado em', c.publicado_em ? quandoBR(c.publicado_em) : '');
    add('Autor ou site', c.autor);
    add('Servidor', cab.server);
    L('linkReg').innerHTML = linhas.join('');
  }

  // Lista das peças da captura (nome do arquivo, tamanho, hash) — vai para a tela, o .zip e a ata
  function pecasLink(c){
    const p = [];
    if (c.imagem && c.imagem.sha256) p.push({ rot:'Foto da página inteira', arq: LK_ARQ.img, bytes: c.imagem.bytes, hash: c.imagem.sha256 });
    if (c.html_sha256) p.push({ rot:'Código-fonte recebido do site', arq: LK_ARQ.html, bytes: c.html_bytes, hash: c.html_sha256 });
    if (c.texto_sha256) p.push({ rot:'Texto exibido na página', arq: LK_ARQ.txt, bytes: new Blob([c.texto || '']).size, hash: c.texto_sha256 });
    const v = c.video || {};
    if (v.hash) p.push({ rot:'Vídeo', arq: v.arquivo, bytes: v.bytes, hash: v.hash });
    return p;
  }
  function pintarHashesLink(){
    L('linkHashes').innerHTML = pecasLink(lk).map(x =>
      '<div class="lk-hash"><b>' + escapar(x.rot) + '</b>' + escapar(x.hash) + '</div>').join('') || '<div class="lk-hash">—</div>';
  }

  // ---- 2) Vídeo ----
  function pintarVideoLink(){
    const v = lk.video || {}, btn = L('linkVBtn');
    let txt;
    if (v.transcricao) txt = '<span class="lk-ok">Vídeo transcrito</span>' + (v.minutos ? ' · ' + v.minutos + ' min usados' : '')
      + (v.origem === 'link' ? '<br>Transcrito direto pelo link.' : '');
    else if (lkVideoFile) txt = '<b>Arquivo pronto:</b> ' + escapar(lkVideoFile.name) + ' (' + tamanhoTxt(lkVideoFile.size) + ').';
    else if (v.transcrever_por_link) txt = '<b>Vídeo encontrado</b> (' + escapar(lk.plataforma || 'link') + '). A transcrição é feita direto pelo link.';
    else if (v.urls && v.urls.length) txt = '<b>Vídeo encontrado na página.</b> O sistema baixa o arquivo, calcula o hash e transcreve.';
    else if (v.tem) txt = '<b>A página tem vídeo, mas o site não libera o arquivo.</b> Baixe o vídeo no aparelho (ou grave a tela) e envie o arquivo aqui.';
    else txt = 'Nenhum vídeo encontrado nesta página.';
    L('linkVResumo').innerHTML = txt;
    btn.hidden = !!v.transcricao || !(lkVideoFile || v.transcrever_por_link || (v.urls && v.urls.length));
    btn.textContent = lkVideoFile ? 'Transcrever o vídeo' : v.transcrever_por_link ? 'Transcrever o vídeo pelo link' : 'Baixar e transcrever o vídeo';
    L('linkVArq').textContent = lkVideoFile ? 'Trocar o arquivo do vídeo' : (v.tem ? 'Enviar o arquivo do vídeo' : 'Tem um vídeo? Enviar o arquivo');

    const pl = L('linkVideoPlayer');
    if (lkVideoUrl){ if (pl.src !== lkVideoUrl) pl.src = lkVideoUrl; pl.hidden = false; } else { pl.removeAttribute('src'); pl.hidden = true; }
    L('linkVStatus').innerHTML = v.hash ? 'Arquivo <b>' + escapar(v.arquivo) + '</b> · ' + tamanhoTxt(v.bytes) + '<br><span class="bloco-hash">SHA-256 ' + escapar(v.hash) + '</span>'
      : (v.transcricao ? 'Transcrição feita a partir do link ' + escapar(lk.url_informada) + '.' : txt);
    const tr = L('linkTransc');
    if (v.transcricao){
      tr.hidden = false;
      const html = linhasHtml(v.transcricao, false);
      tr.innerHTML = html || '<p>' + escapar(v.transcricao) + '</p>';
      if (lkVideoUrl) ligarLinhas(tr, pl);
    } else { tr.hidden = true; tr.innerHTML = ''; }
  }

  async function definirVideoLink(file, origem, fonte){
    const v = lk.video;
    lkVideoFile = file;
    if (lkVideoUrl) URL.revokeObjectURL(lkVideoUrl);
    lkVideoUrl = URL.createObjectURL(file);
    v.arquivo = file.name; v.bytes = file.size; v.origem = origem; v.fonte = fonte || '';
    v.transcricao = null; v.minutos = null;
    v.hash = await hashArquivo(file);
    pintarVideoLink(); pintarHashesLink(); linkAtualizarPrevia(); salvarLinkNoHistorico();
  }

  async function transcreverVideoLink(){
    const v = lk.video, btn = L('linkVBtn');
    if (!emailEl()){ alert('Digite seu e-mail no menu e toque de novo.'); L('email').focus(); return; }
    btn.disabled = true;
    let baixando = false;
    try {
      if (!lkVideoFile && !v.transcrever_por_link && v.urls && v.urls.length){
        baixando = true; btn.textContent = 'Baixando o vídeo…';
        const r = await apiFetch('/api/baixar-video', { method:'POST', headers:{ 'Content-Type':'application/json' },
          body: JSON.stringify({ email: emailEl(), url: v.urls[0], pagina: lk.url_final }) });
        if (!r.ok){ const d = await r.json().catch(() => ({})); throw new Error(d.error || ('erro ' + r.status)); }
        const blob = await r.blob();
        const ext = /webm/.test(blob.type) ? 'webm' : /quicktime/.test(blob.type) ? 'mov' : /audio\/mpeg/.test(blob.type) ? 'mp3' : 'mp4';
        await definirVideoLink(new File([blob], 'video-' + lkNome(lk) + '.' + ext, { type: blob.type || 'video/mp4' }), 'baixado', v.urls[0]);
        baixando = false;
      }
      btn.disabled = true; btn.hidden = false; btn.textContent = 'Transcrevendo o vídeo…';
      let r;
      if (lkVideoFile){
        const fd = new FormData();
        fd.append('email', emailEl()); fd.append('arquivo', lkVideoFile); fd.append('timestamps', L('linkVTs').checked);
        r = await apiFetch('/api/transcrever', { method:'POST', body: fd });
      } else {
        r = await apiFetch('/api/transcrever', { method:'POST', headers:{ 'Content-Type':'application/json' },
          body: JSON.stringify({ email: emailEl(), url: lk.url_informada, timestamps: L('linkVTs').checked }) });
      }
      const d = await r.json().catch(() => ({}));
      if (r.status === 402){ alert(d.error || 'Sem saldo de minutos.'); mostrarPacotes(); return; }
      if (!r.ok || d.error) throw new Error(d.error || ('erro ' + r.status));
      v.transcricao = (d.transcricao || '').trim() || '(sem fala identificada)';
      v.minutos = d.minutos_usados; v.orderId = d.order_id;
      if (!lkVideoFile) v.origem = 'link';
      if (typeof d.saldo === 'number') pintarSaldo(d.saldo);
      salvarLinkNoHistorico(); pintarHashesLink(); linkAtualizarPrevia(); abrirAbaLink('video');
    } catch(e){
      alert((baixando ? 'Não foi possível baixar o vídeo.' : 'Não foi possível transcrever o vídeo.') + '\n\n' + e.message
        + (baixando ? '\n\nBaixe o vídeo no aparelho (ou grave a tela) e use "Enviar o arquivo do vídeo".' : ''));
    } finally { btn.disabled = false; pintarVideoLink(); }
  }

  // ---- 3) Abas, prévia, downloads ----
  function abrirAbaLink(q){
    document.querySelectorAll('[data-lk]').forEach(b => b.classList.toggle('ativo', b.dataset.lk === q));
    L('lkCaptura').hidden = q !== 'captura'; L('lkTexto').hidden = q !== 'texto';
    L('lkVideo').hidden = q !== 'video'; L('linkPrevia').hidden = q !== 'previa';
    if (q === 'previa') linkAtualizarPrevia();
  }
  function linkAtualizarPrevia(){
    if (!lk) return;
    lk.comTexto = L('linkComTexto').checked;
    const fr = L('linkPrevia');
    if (!fr.hidden) fr.srcdoc = montarPreMinutaLink(lk, true);
  }

  function textoLink(c){
    const v = c.video || {};
    return 'Página capturada: ' + (c.titulo || '') + '\nLink informado: ' + c.url_informada
      + (c.url_final !== c.url_informada ? '\nEndereço final: ' + c.url_final : '')
      + '\nData e hora da captura: ' + quandoBR(c.capturado_em) + ' (horário de Brasília)'
      + '\nResposta do servidor: HTTP ' + (c.status_http || '—') + '\n\n'
      + 'TEXTO DA PÁGINA\n' + (c.texto || '') + '\n'
      + (v.transcricao ? '\nTRANSCRIÇÃO DO VÍDEO\n' + v.transcricao + '\n' : '');
  }
  function registroLink(c){
    const cab = c.cabecalhos || {};
    const linhas = [
      'REGISTRO DE CAPTURA DE PÁGINA DA INTERNET — Serventia Voz', '',
      'Link informado ........: ' + c.url_informada,
      'Endereço final ........: ' + c.url_final,
      'Data e hora da captura : ' + quandoBR(c.capturado_em) + ' (horário de Brasília) = ' + c.capturado_em + ' (UTC), relógio do servidor',
      'Resposta do servidor ..: HTTP ' + (c.status_http || '—'),
      'Data enviada pelo site : ' + (cab.date || '—'),
      'Título da página ......: ' + (c.titulo || '—'),
    ];
    if (c.publicado_em) linhas.push('Publicado em ..........: ' + c.publicado_em);
    if (c.autor) linhas.push('Autor / site ..........: ' + c.autor);
    if (c.video && c.video.fonte) linhas.push('Origem do vídeo .......: ' + c.video.fonte);
    linhas.push('', 'ARQUIVOS E RESUMOS CRIPTOGRÁFICOS (SHA-256)');
    pecasLink(c).forEach(x => linhas.push('', x.rot + ': ' + x.arq + (x.bytes ? ' (' + x.bytes + ' bytes)' : ''), '  SHA-256: ' + x.hash));
    linhas.push('', 'Para conferir um arquivo no Windows (PowerShell):  Get-FileHash "nome-do-arquivo" -Algorithm SHA256', '');
    return linhas.join('\r\n');
  }

  function baixarPreMinutaLink(c){
    baixarBlob(new Blob(['﻿', montarPreMinutaLink(c, false)], { type:'application/msword' }), 'pre-minuta-pagina-' + lkNome(c) + '.doc');
  }
  async function baixarPacoteLink(){
    if (!window.JSZip){ alert('O gerador de .zip não carregou. Confira a internet e tente de novo.'); return; }
    const b = L('linkZip'); const rot = b.textContent; b.disabled = true; b.textContent = 'Montando o pacote…';
    try {
      const z = new JSZip(), c = lk;
      if (c.imagem && c.imagem.base64) z.file(LK_ARQ.img, b64Blob(c.imagem.base64, 'image/jpeg'));
      if (c.html_base64) z.file(LK_ARQ.html, b64Blob(c.html_base64, 'text/html'));
      if (c.texto) z.file(LK_ARQ.txt, new Blob([c.texto], { type:'text/plain' }));
      if (lkVideoFile) z.file(lkVideoFile.name, lkVideoFile);
      if (c.video && c.video.transcricao) z.file(LK_ARQ.transc, new Blob([c.video.transcricao], { type:'text/plain' }));
      z.file(LK_ARQ.reg, registroLink(c));
      z.file(LK_ARQ.ata, new Blob(['﻿', montarPreMinutaLink(c, false)], { type:'application/msword' }));
      baixarBlob(await z.generateAsync({ type:'blob' }), 'ata-pagina-' + lkNome(c) + '.zip');
    } catch(e){ alert('Não foi possível montar o pacote: ' + e.message); }
    finally { b.disabled = false; b.textContent = rot; }
  }

  function salvarLinkNoHistorico(){
    if (!lk) return;
    const c = lkLeve(lk);
    const reg = { nome: 'Página — ' + (lk.titulo || hostDe(lk.url_final)), data: hoje(), texto: textoLink(c),
      minutos: (lk.minutos_usados || 1) + (lk.video.minutos || 0), orderId: null, referencia: lk.referencia,
      hash: c.imagem ? c.imagem.sha256 : c.html_sha256, link: c, idLink: lk.id };
    const idx = arquivos.findIndex(a => a.idLink === lk.id);
    if (idx >= 0) arquivos.splice(idx, 1);
    arquivos.unshift(reg);
    salvarHistorico(); renderLista();
  }

  function novaCapturaLink(){
    lk = null; lkVideoFile = null; if (lkVideoUrl){ URL.revokeObjectURL(lkVideoUrl); lkVideoUrl = null; }
    L('linkArea').hidden = true; L('linkEntrada').hidden = false;
    L('linkUrl').value = ''; L('linkRef').value = ''; L('linkImg').removeAttribute('src'); L('linkPrevia').srcdoc = '';
    L('linkUrl').focus();
  }

  // ---- 4) Pré-minuta da Ata Notarial de página da internet ----
  function montarPreMinutaLink(c, comFoto){ return comServentia(montarPreMinutaLinkBase(c, comFoto)); }
  function montarPreMinutaLinkBase(c, comFoto){
    const v = c.video || {}, e = escapar;
    const pecas = pecasLink(c);
    const redir = c.url_final && c.url_final !== c.url_informada;
    const quando = quandoBR(c.capturado_em).split(' às ');
    const tabela = pecas.map(x => '<tr><td>' + e(x.rot) + '<br><i>' + e(x.arq || '') + '</i></td><td>' + e(x.hash) + '</td></tr>').join('');
    const anexos = [];
    if (c.imagem && c.imagem.sha256) anexos.push('a imagem integral da página, tal como exibida na tela (arquivo <b>' + LK_ARQ.img + '</b>)');
    if (c.html_sha256) anexos.push('o código-fonte da página, tal como recebido do servidor (arquivo <b>' + LK_ARQ.html + '</b>)');
    if (c.texto_sha256) anexos.push('o texto exibido na página (arquivo <b>' + LK_ARQ.txt + '</b>)');
    if (v.hash) anexos.push('o arquivo de vídeo <b>' + e(v.arquivo) + '</b>');
    let qual = '';
    if (c.titulo) qual += ', intitulada “<b>' + e(c.titulo) + '</b>”';
    if (c.plataforma) qual += ', hospedada na plataforma ' + e(c.plataforma);
    const dadosPub = [];
    if (c.autor) dadosPub.push('a autoria ou origem indicada como “' + e(c.autor) + '”');
    if (c.publicado_em) dadosPub.push('a data de publicação de ' + e(quandoBR(c.publicado_em)));
    const texto = (c.texto || '').trim();

    let videoP = '';
    if (v.transcricao){
      const origem = v.origem === 'link'
        ? 'cujo conteúdo sonoro foi transcrito diretamente a partir do endereço acima'
        : v.origem === 'enviado'
          ? 'cujo arquivo, de nome <b>' + e(v.arquivo) + '</b>, me foi apresentado pelo(a) requerente como sendo o vídeo exibido na página'
          : 'cujo arquivo, de nome <b>' + e(v.arquivo) + '</b>, foi obtido a partir da própria página' + (v.fonte ? ' (endereço do arquivo: ' + e(v.fonte) + ')' : '');
      videoP = '<p>A página continha vídeo, ' + origem + '. O conteúdo sonoro do vídeo é o seguinte:</p>'
        + '<div class="trans">' + e(v.transcricao).split('\n').map(l => '<p>' + l + '</p>').join('') + '</div>';
    } else if (v.tem){
      videoP = '<p>A página continha vídeo, cujo conteúdo assim descrevo: [descrever o vídeo e, se for o caso, transcrever o seu conteúdo sonoro].</p>';
    }

    return '<html xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><style>'
      + '@page{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}'
      + 'body{font-family:"Times New Roman",serif;font-size:12pt;line-height:1.5;color:#000;background:#fff;padding:12px}'
      + 'h1{font-size:12pt;text-align:center;font-weight:bold;margin:0 0 14pt 0}'
      + 'p{margin:0 0 10pt 0;text-align:justify;text-indent:1.25cm}'
      + '.c{text-align:center;text-indent:0;font-weight:bold;margin:14pt 0}'
      + '.trans{border:1px solid #999;padding:10pt 12pt;margin:0 0 12pt 0}'
      + '.trans p{text-indent:0;text-align:left;margin:0 0 6pt 0}'
      + '.url{font-family:"Courier New",monospace;font-size:10.5pt;word-break:break-all}'
      + 'table.h{border-collapse:collapse;width:100%;margin:0 0 12pt 0;font-size:10pt}'
      + 'table.h td{border:1px solid #999;padding:3pt 5pt;word-break:break-all;vertical-align:top}'
      + 'table.h td+td{font-family:"Courier New",monospace;font-size:9.5pt}'
      + '.foto{border:1px solid #999;margin:6pt 0 12pt}.foto img{width:100%;display:block}'
      + '.assin{text-align:center;text-indent:0;margin-top:36pt}'
      + '</style></head><body>'
      + '<h1>ATA NOTARIAL</h1>'
      + '<p>SAIBAM quantos esta ata notarial virem que, aos [____] dias do mês de [__________] do ano de [______] '
      + '([_____________]), nesta cidade de [Cidade], Estado de [Estado], no [Nome da Serventia / Ofício de Notas], '
      + 'perante mim, [Nome do Tabelião / Substituto], [Tabelião de Notas / Escrevente Substituto], compareceu como '
      + 'REQUERENTE: [nome completo], [nacionalidade], [estado civil], [profissão], portador(a) da Cédula de Identidade '
      + 'nº [________], inscrito(a) no CPF sob o nº [___.___.___-__], residente e domiciliado(a) em [endereço completo]; '
      + 'reconhecido(a) por mim como o(a) próprio(a), do que dou fé.</p>'
      + '<p>E, por ele(a) REQUERENTE, me foi solicitada a lavratura da presente ATA NOTARIAL, para o fim de constatar e fazer '
      + 'constar, de forma autêntica, o conteúdo disponível na internet no endereço eletrônico <span class="url">' + e(c.url_informada) + '</span>. '
      + 'Atendendo ao pedido, no dia ' + e(quando[0] || '') + ', às ' + e(quando[1] || '') + ' (horário de Brasília), acessei o referido '
      + 'endereço por meio de navegador de internet, com o auxílio de ferramenta de captura, '
      + (redir ? 'tendo sido direcionado(a) ao endereço <span class="url">' + e(c.url_final) + '</span>, ' : '')
      + (c.status_http ? 'obtendo do servidor a resposta de código HTTP ' + e(String(c.status_http)) + ', ' : '')
      + 'e constatei a existência de página' + qual + '.'
      + (dadosPub.length ? ' A página informava ' + dadosPub.join(' e ') + '.' : '')
      + ' Nos termos dos artigos 215 e 217 do Código Civil, do artigo 384 e seu parágrafo único do Código de Processo Civil '
      + 'e do artigo 7º, inciso III, da Lei nº 8.935/1994, passo a relatar, com fidelidade, o que constatei.</p>'
      + (anexos.length ? '<p>Da página foram extraídos ' + (anexos.length > 1 ? anexos.slice(0, -1).join('; ') + '; e ' + anexos[anexos.length - 1] : anexos[0]) + ', os quais ficam arquivados nesta serventia, '
        + 'integrando a presente ata' + (c.imagem && c.imagem.sha256 ? ', figurando a imagem da página como Anexo I' : '') + '.</p>' : '')
      + (comFoto && c.imagem && c.imagem.base64 ? '<p class="c">ANEXO I — IMAGEM DA PÁGINA</p><div class="foto"><img src="data:image/jpeg;base64,' + c.imagem.base64 + '"></div>' : '')
      + (c.comTexto !== false && texto
        ? '<p>O texto exibido na página, reproduzido na ordem em que aparece, é o seguinte:</p><div class="trans">'
          + e(texto).split(/\n+/).map(l => '<p>' + l + '</p>').join('') + '</div>'
        : '<p>A página exibia o seguinte conteúdo, que assim descrevo: [descrever o conteúdo relevante da página].</p>')
      + videoP
      + '<p>Para fins de identificação e de aferição da integridade do material obtido, faço constar que sobre cada arquivo '
      + 'foi calculado o respectivo resumo criptográfico (função hash SHA-256), a seguir transcrito, o qual permite verificar, '
      + 'a qualquer tempo, se o arquivo examinado é idêntico ao obtido no momento da constatação:</p>'
      + '<table class="h"><tr><td><b>Arquivo</b></td><td><b>Hash SHA-256</b></td></tr>' + tabela + '</table>'
      + '<p>NADA MAIS constava da referida página no momento do acesso. O relato acima corresponde fielmente ao que foi '
      + 'exibido, ressalvando-se, quanto ao vídeo, eventuais trechos inaudíveis ou de difícil compreensão, que, quando '
      + 'existentes, foram assim assinalados.</p>'
      + '<p class="c">ADVERTÊNCIA AO APRESENTANTE</p>'
      + '<p>Fica o(a) apresentante ciente e advertido(a) de que:</p>'
      + '<p>a) a presente ata notarial limita-se a documentar o conteúdo exibido no endereço eletrônico no dia e na hora do '
      + 'acesso, podendo esse conteúdo ser alterado ou removido a qualquer tempo por seus responsáveis;</p>'
      + '<p>b) o tabelião não atesta a autoria do conteúdo, a identidade dos titulares de perfis ou contas, nem a veracidade, '
      + 'a licitude ou o mérito do que foi publicado;</p>'
      + '<p>c) conteúdos de acesso restrito, que dependam de login, que tenham sido apagados ou que variem conforme o usuário, '
      + 'o aparelho ou a localização podem não ter sido exibidos no acesso realizado;</p>'
      + '<p>d) a transcrição do conteúdo sonoro reproduz o que foi possível compreender, podendo haver trechos inaudíveis, '
      + 'sobrepostos ou de difícil identificação;</p>'
      + '<p>e) a utilização do conteúdo deve observar a legislação vigente, notadamente a Lei Geral de Proteção de Dados '
      + '(Lei nº 13.709/2018) e as normas relativas à privacidade, à intimidade e aos direitos autorais;</p>'
      + '<p>f) a presente ata não convalida eventual ilicitude, cuja apreciação compete exclusivamente ao Poder Judiciário, '
      + 'nem substitui perícia técnica, quando esta se fizer necessária;</p>'
      + '<p>g) o valor probatório da presente ata será apreciado pelo juízo competente, nos termos da legislação processual em vigor;</p>'
      + '<p>h) o(a) apresentante declara estar ciente de todas as advertências acima e assume inteira responsabilidade '
      + 'pelas informações prestadas.</p>'
      + '<p>Assim o disse, do que dou fé. Lida esta ata ao(à) apresentante, foi por ele(a) achada conforme, aceita e '
      + 'assinada. Eu, [Nome do Tabelião / Substituto], a lavrei, subscrevo e assino em público e raso.</p>'
      + '<p class="c">SELO DE FISCALIZAÇÃO Nº [_______________]</p>'
      + '<p class="assin">_____________________________________________<br>Apresentante / Requerente</p>'
      + '<p class="assin" style="margin-top:24pt">_____________________________________________<br>[Nome do Tabelião / Escrevente Substituto]</p>'
      + '</body></html>';
  }

  // ---- ligações ----
  L('linkBtn').addEventListener('click', capturarLinkAgora);
  L('linkUrl').addEventListener('keydown', e => { if (e.key === 'Enter') capturarLinkAgora(); });
  document.querySelectorAll('[data-lk]').forEach(b => b.addEventListener('click', () => abrirAbaLink(b.dataset.lk)));
  L('linkVBtn').addEventListener('click', transcreverVideoLink);
  L('linkVArq').addEventListener('click', () => L('linkVInput').click());
  L('linkVInput').addEventListener('change', async () => {
    const f = L('linkVInput').files[0]; L('linkVInput').value = '';
    if (f && lk){ await definirVideoLink(f, 'enviado'); abrirAbaLink('video'); }
  });
  L('linkComTexto').addEventListener('change', () => { if (lk){ lk.comTexto = L('linkComTexto').checked; linkAtualizarPrevia(); salvarLinkNoHistorico(); } });
  L('linkMinuta').addEventListener('click', () => lk && baixarPreMinutaLink(lk));
  L('linkZip').addEventListener('click', () => lk && baixarPacoteLink());
  L('linkBxImg').addEventListener('click', () => lk && lk.imagem && lk.imagem.base64 && baixarBlob(b64Blob(lk.imagem.base64, 'image/jpeg'), 'captura-' + lkNome(lk) + '.jpg'));
  L('linkBxTxt').addEventListener('click', () => lk && baixarBlob(new Blob([lk.texto || ''], { type:'text/plain;charset=utf-8' }), 'texto-' + lkNome(lk) + '.txt'));
  L('linkBxHtml').addEventListener('click', () => lk && lk.html_base64 && baixarBlob(b64Blob(lk.html_base64, 'text/html'), 'codigo-' + lkNome(lk) + '.html'));
  L('linkNova').addEventListener('click', novaCapturaLink);

  // ---- Receber arquivos COMPARTILHADOS pelo celular (WhatsApp → Serventia Voz) ----
  (async function(){
    if (!new URLSearchParams(location.search).get('compartilhado')) return;
    history.replaceState({}, '', location.pathname + location.hash);
    try {
      const cache = await caches.open('compartilhado');
      const files = [];
      const lista = await cache.match('/__compartilhado/lista');
      const n = lista ? ((await lista.json()).n || 0) : 0;
      for (let i = 0; i < n; i++){
        const r = await cache.match('/__compartilhado/' + i);
        if (!r) continue;
        const blob = await r.blob();
        const nome = decodeURIComponent(r.headers.get('X-Nome') || ('arquivo-' + (i + 1)));
        files.push(new File([blob], nome, { type: blob.type || tipoPorNome(nome) }));
        await cache.delete('/__compartilhado/' + i);
      }
      await cache.delete('/__compartilhado/lista');
      const antigo = await cache.match('/__ultimo_audio');   // versão anterior do aplicativo
      if (antigo){
        const nome = decodeURIComponent(antigo.headers.get('X-Nome') || 'audio_whatsapp.ogg');
        const blob = await antigo.blob();
        files.push(new File([blob], nome, { type: blob.type || 'audio/ogg' }));
        await cache.delete('/__ultimo_audio');
      }
      if (!files.length) return;
      const ehConversa = files.some(f => /\.(zip|txt)$/i.test(f.name) || /zip|text\/plain/i.test(f.type));
      if (ehConversa){ importarConversa(files); return; }
      const midia = files.filter(f => ['audio','video'].includes(catDe(f.name)) || /^(audio|video)\//.test(f.type));
      if (!midia.length) return;
      location.hash = '#transcrever';
      adicionarArquivos(midia);
      if (emailEl() && midia.length === 1) btn.click();   // já transcreve se o e-mail estiver salvo
    } catch(e){}
  })();
</script>
</body>
</html>"""

HTML = (HTML.replace("__LOGO__", LOGO_POSITIVO).replace("__AVATAR_ROXO__", AVATAR_ROXO)
        .replace("__AVATAR_ROSA__", AVATAR_ROSA).replace("__AVATAR__", AVATAR_BRANCO))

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
