"""
Casa Onze — identidades visuais alternativas (rodízio com a identidade original).

Estilos:
  revista -> foto sangrada, legenda pequena, ar de revista de viagem
  postal  -> cartão-postal: foto com moldura, carimbo e anotação à mão
  poster  -> pôster gráfico: blocos de cor, letra condensada, foto em arco

Cada estilo tem slides "casa" (com foto) e "regiao" (sem foto de terceiros).
Uso a partir do render.py: python templates/render.py <pauta.json>, com
"estilo": "revista" | "postal" | "poster" no pauta.json. Sem o campo, vale o
estilo original.
"""
import base64
import html
from pathlib import Path

TPL = Path(__file__).resolve().parent
ROOT = TPL.parent


def e(t):
    return html.escape(str(t or "")).replace("\n", "<br>")


def b64(rel):
    return base64.b64encode((ROOT / rel).read_bytes()).decode()


def fontes():
    out = []
    for fam, f, style in [("Fraunces", "Fraunces.ttf", "normal"), ("Fraunces", "Fraunces-Italic.ttf", "italic"),
                          ("Manrope", "Manrope.ttf", "normal"), ("Caveat", "Caveat.ttf", "normal"),
                          ("Anton", "Anton.ttf", "normal"), ("DMSerif", "DMSerifDisplay.ttf", "normal"),
                          ("DMSerif", "DMSerifDisplay-Italic.ttf", "italic")]:
        data = base64.b64encode((TPL / "fonts" / f).read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:100 900;"
                   f"src:url(data:font/ttf;base64,{data}) format('truetype');}}")
    return "\n".join(out)


BASE = """*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px}
.s{position:relative;width:1080px;height:1350px;overflow:hidden}"""

# ---------------------------------------------------------------- revista
REVISTA = """
.s{background:#FBF8F2;color:#1E1C18;font-family:'Manrope',sans-serif}
.foto{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.veu{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28) 0,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 58%,rgba(0,0,0,.62) 100%)}
.mast{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;
  font-size:24px;letter-spacing:.32em;text-transform:uppercase;font-weight:600;color:#fff}
.leg{position:absolute;left:72px;right:72px;bottom:84px;color:#fff}
.leg .kick{font-size:24px;letter-spacing:.28em;text-transform:uppercase;font-weight:700;margin-bottom:22px;opacity:.9}
.leg h1{font-family:'DMSerif',serif;font-weight:400;font-size:104px;line-height:1;letter-spacing:-.01em}
.leg h1 em{font-style:italic}
.leg p{margin-top:26px;font-size:34px;line-height:1.4;max-width:820px;opacity:.95}
.papel .mast{color:#1E1C18}
.papel .wrap{position:absolute;left:72px;right:72px;top:170px;bottom:96px;display:flex;flex-direction:column}
.papel .rule{height:2px;background:#1E1C18;margin:0 0 40px}
.papel .kick{font-size:26px;letter-spacing:.3em;text-transform:uppercase;font-weight:700;color:#8C5A3C}
.papel h1{font-family:'DMSerif',serif;font-weight:400;font-size:148px;line-height:.95;margin:36px 0 40px}
.papel h1 em{font-style:italic;color:#8C5A3C}
.papel .cols{display:grid;grid-template-columns:1fr 1fr;column-gap:56px;row-gap:34px;margin-top:auto;
  border-top:2px solid #1E1C18;padding-top:36px}
.papel dt{font-size:22px;letter-spacing:.24em;text-transform:uppercase;font-weight:800;color:#8C5A3C;margin-bottom:8px}
.papel dd{font-family:'DMSerif',serif;font-size:52px;line-height:1.15}
.papel .lead{font-family:'DMSerif',serif;font-style:italic;font-size:46px;line-height:1.3;color:#3a352d}
"""


def revista_casa(s):
    return (f'<div class="s"><img class="foto" src="data:image/jpeg;base64,{b64(s["foto"])}"><div class="veu"></div>'
            f'<div class="mast"><span>Casa Onze</span><span>Itaipava</span></div>'
            f'<div class="leg"><div class="kick">{e(s.get("chapeu"))}</div><h1>{s["titulo"]}</h1>'
            f'<p>{e(s.get("texto"))}</p></div></div>')


def revista_regiao(s):
    if s.get("linhas"):
        cols = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in s["linhas"])
        corpo = f'<h1 style="font-size:112px">{s["titulo"]}</h1><dl class="cols" style="margin-top:40px;row-gap:56px">{cols}</dl>'
    else:
        corpo = (f'<div class="kick">{e(s.get("chapeu"))}</div><h1>{s["titulo"]}</h1>'
                 f'<div class="lead">{e(s.get("texto"))}</div>')
    return (f'<div class="s papel"><div class="mast"><span>Casa Onze · Guia da serra</span><span>Itaipava</span></div>'
            f'<div class="wrap"><div class="rule"></div>{corpo}</div></div>')


# ---------------------------------------------------------------- postal
POSTAL = """
.s{background:#C9733F;color:#2B1D14;font-family:'Manrope',sans-serif}
.s::after{content:'';position:absolute;inset:0;opacity:.12;
  background:repeating-linear-gradient(45deg,#000 0 2px,transparent 2px 9px)}
.card{position:absolute;left:70px;right:70px;top:90px;bottom:90px;background:#F6EFE3;
  box-shadow:0 30px 60px rgba(0,0,0,.28);transform:rotate(-1.6deg);padding:34px;z-index:1}
.card img{width:100%;height:760px;object-fit:cover;display:block}
.carimbo{position:absolute;right:56px;top:690px;width:200px;height:200px;border-radius:50%;
  border:5px dashed #A2462A;color:#A2462A;display:flex;align-items:center;justify-content:center;text-align:center;
  font-size:22px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;transform:rotate(12deg);background:rgba(246,239,227,.85);line-height:1.3}
.mao{font-family:'Caveat',cursive;font-size:84px;line-height:1.02;color:#2B1D14;margin-top:34px;max-width:700px}
.mao2{font-family:'Caveat',cursive;font-size:46px;color:#6b4a35;margin-top:14px;line-height:1.15;max-width:760px}
.pe{position:absolute;left:34px;right:34px;bottom:30px;display:flex;justify-content:space-between;font-size:20px;
  letter-spacing:.3em;text-transform:uppercase;font-weight:700;color:#8a6a55}
.verso{display:grid;grid-template-columns:1.25fr 1fr;height:100%;column-gap:40px}
.verso .esq{border-right:3px solid #d9c8b1;padding-right:40px;padding-bottom:80px;display:flex;flex-direction:column}
.verso .mao{font-size:98px;margin-top:10px}
.verso .dir{display:flex;flex-direction:column;padding-top:240px}
.verso .linha{border-bottom:3px solid #d9c8b1;font-family:'Caveat',cursive;font-size:48px;padding:14px 0 6px;color:#2B1D14}
.verso .rot{font-size:20px;letter-spacing:.24em;text-transform:uppercase;font-weight:800;color:#A2462A;margin-top:26px}
.selo{width:170px;height:200px;border:4px solid #A2462A;align-self:flex-end;display:flex;align-items:center;justify-content:center;
  font-family:'DMSerif',serif;font-size:96px;color:#A2462A;position:absolute;top:34px;right:34px;background:#F6EFE3}
"""


def postal_casa(s):
    return (f'<div class="s"><div class="card"><img src="data:image/jpeg;base64,{b64(s["foto"])}">'
            f'<div class="mao">{e(s["titulo"])}</div><div class="mao2">{e(s.get("texto"))}</div>'
            f'<div class="pe"><span>Lembrança da Casa Onze</span><span>Itaipava, RJ</span></div></div>'
            f'<div class="carimbo" style="z-index:2">Casa Onze<br>Itaipava<br>RJ</div></div>')


def postal_regiao(s):
    linhas = s.get("linhas") or []
    dir_ = "".join(f'<div class="rot">{e(a)}</div><div class="linha">{e(b)}</div>' for a, b in linhas)
    return (f'<div class="s"><div class="card"><div class="selo">11</div><div class="verso">'
            f'<div class="esq"><div class="rot" style="font-size:22px;letter-spacing:.24em;text-transform:uppercase;font-weight:800;color:#A2462A">{e(s.get("chapeu") or "Recado da serra")}</div>'
            f'<div class="mao">{e(s["titulo"])}</div><div class="mao2" style="margin-top:auto">{e(s.get("texto"))}</div></div>'
            f'<div class="dir">{dir_}</div></div>'
            f'<div class="pe"><span>Cartão-postal da Casa Onze</span><span>Itaipava, RJ</span></div></div></div>')


# ---------------------------------------------------------------- poster
POSTER = """
.s{background:#E9DDC8;color:#1F2A22;font-family:'Manrope',sans-serif}
.topo{position:absolute;top:0;left:0;right:0;height:120px;background:#2F4A36;color:#E9DDC8;display:flex;align-items:center;
  justify-content:space-between;padding:0 64px;font-family:'Anton',sans-serif;font-size:44px;letter-spacing:.06em}
.arco{position:absolute;left:64px;right:64px;top:170px;height:700px;border-radius:470px 470px 0 0;overflow:hidden}
.arco img{width:100%;height:100%;object-fit:cover}
.titulo{position:absolute;left:64px;right:64px;top:900px;font-family:'Anton',sans-serif;font-size:132px;line-height:.92;
  text-transform:uppercase;color:#2F4A36}
.sub{position:absolute;left:64px;right:64px;bottom:70px;font-size:34px;line-height:1.35;font-weight:600;color:#1F2A22}
.sol{position:absolute;right:40px;top:150px;width:170px;height:170px;border-radius:50%;background:#E3A73F;color:#2F4A36;
  display:flex;align-items:center;justify-content:center;font-family:'Anton',sans-serif;font-size:76px}
.reg{background:#C65A3A;color:#F5E9D6}
.reg .topo{background:#1F2A22}
.reg .grande{position:absolute;left:64px;right:64px;top:190px;font-family:'Anton',sans-serif;font-size:210px;line-height:.86;
  text-transform:uppercase;color:#F5E9D6}
.reg .faixa{position:absolute;left:0;right:0;top:760px;height:110px;background:#E3A73F;color:#1F2A22;display:flex;align-items:center;
  padding:0 64px;font-family:'Anton',sans-serif;font-size:58px;letter-spacing:.03em;text-transform:uppercase}
.reg .grade{position:absolute;left:64px;right:64px;top:940px;display:grid;grid-template-columns:1fr 1fr;row-gap:50px;column-gap:40px}
.reg dt{font-family:'Anton',sans-serif;font-size:40px;letter-spacing:.06em;color:#1F2A22;text-transform:uppercase}
.reg dd{font-size:44px;line-height:1.25;font-weight:600;color:#F5E9D6}
"""


def poster_casa(s):
    return (f'<div class="s"><div class="topo"><span>CASA ONZE</span><span>ITAIPAVA · RJ</span></div>'
            f'<div class="arco"><img src="data:image/jpeg;base64,{b64(s["foto"])}"></div><div class="sol">11</div>'
            f'<div class="titulo">{e(s["titulo"])}</div><div class="sub">{e(s.get("texto"))}</div></div>')


def poster_regiao(s):
    grade = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in (s.get("linhas") or []))
    return (f'<div class="s reg"><div class="topo"><span>GUIA DA SERRA</span><span>CASA ONZE</span></div>'
            f'<div class="grande">{e(s["titulo"])}</div><div class="faixa">{e(s.get("chapeu"))}</div>'
            f'<dl class="grade">{grade}</dl></div>')


ESTILOS = {
    "revista": (REVISTA, revista_casa, revista_regiao),
    "postal": (POSTAL, postal_casa, postal_regiao),
    "poster": (POSTER, poster_casa, poster_regiao),
}


def pagina(estilo, slide):
    css, casa, regiao = ESTILOS[estilo]
    corpo = casa(slide) if slide.get("foto") else regiao(slide)
    return (f"<html><head><meta charset='utf-8'><style>{fontes()}{BASE}{css}</style></head>"
            f"<body>{corpo}</body></html>")


def render_slides(estilo, slides, out_dir):
    from playwright.sync_api import sync_playwright
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, s in enumerate(slides, 1):
            pg.set_content(pagina(estilo, s))
            pg.evaluate("document.fonts.ready")
            dest = out_dir / f"{i:02d}.jpg"
            pg.screenshot(path=str(dest), type="jpeg", quality=92)
            paths.append(dest)
        b.close()
    return paths
